// Package ztransform has the programs of Chapter 5 of C6: polynomials in 1/z and their roots, the recursion of a
// rational transfer function, the test of Schur and Cohn, the spectral factor of Fejér and Riesz, filters of
// Butterworth and Chebyshev by the bilinear transform, a notch, and filters in second-order sections.
// A list of coefficients c stands for c[0] + c[1]/z + ... + c[N]/zᴺ, which has the same roots as the polynomial
// c[0]zᴺ + c[1]zᴺ⁻¹ + ... + c[N].
package ztransform

import (
	"math"
	"math/cmplx"
)

// Eval returns c[0] + c[1]/z + ... + c[N]/zᴺ by the method of Horner.
func Eval(c []complex128, z complex128) complex128 {
	s := complex(0, 0)
	for k := len(c) - 1; k >= 0; k-- {
		s = s/z + c[k]
	}
	return s
}

// Complex returns the real coefficients c as complex numbers.
func Complex(c []float64) []complex128 {
	d := make([]complex128, len(c))
	for i, v := range c {
		d[i] = complex(v, 0)
	}
	return d
}

// Mul returns the coefficients of the product of two polynomials in 1/z, which is the convolution of p and q.
func Mul(p, q []float64) []float64 {
	r := make([]float64, len(p)+len(q)-1)
	for i, u := range p {
		for j, v := range q {
			r[i+j] += u * v
		}
	}
	return r
}

// FromRoots returns the coefficients of the monic polynomial with the given roots.
func FromRoots(roots []complex128) []complex128 {
	c := []complex128{1}
	for _, r := range roots {
		c = append(c, 0)
		for k := len(c) - 1; k > 0; k-- {
			c[k] -= r * c[k-1]
		}
	}
	return c
}

// Roots returns the roots of c[0]zᴺ + ... + c[N], with c[0] not 0, by the iteration of Weierstrass: each estimate
// moves by the value of the monic polynomial divided by the product of its distances to the other estimates.
func Roots(c []complex128) []complex128 {
	n := len(c) - 1
	z := make([]complex128, n)
	size := 0.0
	for k := 1; k <= n; k++ {
		size = math.Max(size, math.Pow(cmplx.Abs(c[k]/c[0]), 1/float64(k)))
	}
	for i := range z {
		z[i] = cmplx.Rect(size+1e-300, 2*math.Pi*float64(i)/float64(n)+0.4)
	}
	for step := 0; step < 2000; step++ {
		move := 0.0
		for i := range z {
			v, d := c[0], c[0]
			for k := 1; k <= n; k++ {
				v = v*z[i] + c[k]
			}
			for j := range z {
				if j != i {
					d *= z[i] - z[j]
				}
			}
			if d == 0 {
				d = 1e-300
			}
			z[i] -= v / d
			move = math.Max(move, cmplx.Abs(v/d))
		}
		if move <= 1e-15*size {
			break
		}
	}
	return z
}

// Radius returns the largest modulus of the numbers z.
func Radius(z []complex128) float64 {
	m := 0.0
	for _, v := range z {
		m = math.Max(m, cmplx.Abs(v))
	}
	return m
}

// Denominator returns 1, −a[0], −a[1], ..., the coefficients of A(z) for the recursion with the coefficients a.
func Denominator(a []float64) []float64 {
	c := make([]float64, len(a)+1)
	c[0] = 1
	for j, v := range a {
		c[j+1] = -v
	}
	return c
}

// Filter runs y[n] = Σ b[k]x[n−k] + Σ a[j−1]y[n−j] over x, with x and y equal to 0 before the time 0.
func Filter(b, a, x []float64) []float64 {
	y := make([]float64, len(x))
	for n := range x {
		for k := 0; k < len(b) && k <= n; k++ {
			y[n] += b[k] * x[n-k]
		}
		for j := 1; j <= len(a) && j <= n; j++ {
			y[n] += a[j-1] * y[n-j]
		}
	}
	return y
}

// Impulse returns the unit impulse on 0, ..., n − 1.
func Impulse(n int) []float64 {
	x := make([]float64, n)
	x[0] = 1
	return x
}

// Gain returns |H(e^{iω})| for the transfer function H = B/A of the recursion with the taps b and the coefficients a.
func Gain(b, a []float64, w float64) float64 {
	z := cmplx.Rect(1, w)
	return cmplx.Abs(Eval(Complex(b), z) / Eval(Complex(Denominator(a)), z))
}

// Notch returns the taps and the recursion coefficients of the notch filter with the zeros e^{±iω₀} and the poles
// re^{±iω₀}. Its first tap is 1.
func Notch(w0, r float64) (b, a []float64) {
	c := math.Cos(w0)
	return []float64{1, -2 * c, 1}, []float64{2 * r * c, -r * r}
}
