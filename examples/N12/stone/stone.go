// Package stone computes the unitary group e^{-itH} for H = -d^2/dx^2 + V on
// a periodic grid by split steps. It goes with Chapter 5 of volume N12,
// Spectral Theory.
//
// The kinetic part A = -d^2/dx^2 is the multiplier 4 pi^2 xi^2 of the
// transform u^(xi) = int u(x) e^{-2 pi i x xi} dx, so e^{-i tau A} multiplies
// the discrete transform by e^{-i tau 4 pi^2 xi^2}, and e^{-i tau V}
// multiplies the grid values by e^{-i tau V(x_j)}. The Lie step applies the
// two factors once each, and the Strang step puts half of the potential
// factor on each side. Both steps are unitary on the grid. The package also
// computes the time means of Wiener's theorem for a pure point measure.
package stone

import (
	"errors"
	"math"
	"math/cmplx"
)

// ErrSize reports a grid whose length is not a power of two, or slices of
// different lengths.
var ErrSize = errors.New("stone: wrong grid length")

// FFT replaces x by its discrete transform X_k = sum_j x_j e^{-2 pi i j k / n},
// or by sum_j x_j e^{+2 pi i j k / n} if inverse is true. The inverse is not
// divided by n. The length n must be a power of two.
func FFT(x []complex128, inverse bool) error {
	n := len(x)
	if n == 0 || n&(n-1) != 0 {
		return ErrSize
	}
	for i, j := 1, 0; i < n; i++ {
		bit := n >> 1
		for ; j&bit != 0; bit >>= 1 {
			j ^= bit
		}
		j ^= bit
		if i < j {
			x[i], x[j] = x[j], x[i]
		}
	}
	sign := -1.0
	if inverse {
		sign = 1.0
	}
	for size := 2; size <= n; size <<= 1 {
		w := cmplx.Exp(complex(0, sign*2*math.Pi/float64(size)))
		for start := 0; start < n; start += size {
			wk := complex(1, 0)
			for k := 0; k < size/2; k++ {
				a := x[start+k]
				b := wk * x[start+k+size/2]
				x[start+k] = a + b
				x[start+k+size/2] = a - b
				wk *= w
			}
		}
	}
	return nil
}

// Frequency returns the frequency xi_k of index k on a periodic grid of n
// points and length l: k/l for k < n/2 and (k - n)/l otherwise.
func Frequency(k, n int, l float64) float64 {
	if k < n/2 {
		return float64(k) / l
	}
	return float64(k-n) / l
}

// Points returns the grid x_j = -l/2 + j l / n, j = 0, ..., n - 1.
func Points(n int, l float64) []float64 {
	x := make([]float64, n)
	for j := range x {
		x[j] = -l/2 + float64(j)*l/float64(n)
	}
	return x
}

// Splitting selects the split step.
type Splitting int

const (
	// Lie is the step e^{-i tau A} e^{-i tau V}.
	Lie Splitting = iota
	// Strang is the step e^{-i tau V/2} e^{-i tau A} e^{-i tau V/2}.
	Strang
)

// Evolve returns an approximation of e^{-itH} u for H = -d^2/dx^2 + V on the
// periodic box of length l, where u and v hold the values of the initial
// function and of the potential at the grid points. It takes steps split
// steps of size tau = t / steps.
func Evolve(u []complex128, v []float64, l, t float64, steps int, s Splitting) ([]complex128, error) {
	n := len(u)
	if n == 0 || n&(n-1) != 0 || len(v) != n || steps < 1 {
		return nil, ErrSize
	}
	tau := t / float64(steps)
	kin := make([]complex128, n)
	for k := range kin {
		xi := Frequency(k, n, l)
		kin[k] = cmplx.Exp(complex(0, -tau*4*math.Pi*math.Pi*xi*xi))
	}
	h := tau
	if s == Strang {
		h = tau / 2
	}
	pot := make([]complex128, n)
	for j := range pot {
		pot[j] = cmplx.Exp(complex(0, -h*v[j]))
	}
	c := append([]complex128(nil), u...)
	scale := complex(1/float64(n), 0)
	for step := 0; step < steps; step++ {
		// region step
		for j := range c {
			c[j] *= pot[j] // e^{-i h V}, with h = tau (Lie) or tau/2 (Strang)
		}
		_ = FFT(c, false)
		for k := range c {
			c[k] *= kin[k] * scale // the multiplier e^{-i tau 4 pi^2 xi^2}
		}
		_ = FFT(c, true)
		if s == Strang {
			for j := range c {
				c[j] *= pot[j] // the second half of the potential step
			}
		}
		// endregion
	}
	return c, nil
}

// FreeGaussian returns the value at x of e^{-itH} u for H = -d^2/dx^2 on the
// line and u(x) = e^{-pi x^2}: (1 + 4 pi i t)^{-1/2} e^{-pi x^2/(1 + 4 pi i t)}.
func FreeGaussian(x, t float64) complex128 {
	a := complex(1, 4*math.Pi*t)
	return cmplx.Exp(complex(-math.Pi*x*x, 0)/a) / cmplx.Sqrt(a)
}

// Norm returns the discrete L^2 norm (h sum_j |u_j|^2)^{1/2} with h = l / n.
func Norm(u []complex128, l float64) float64 {
	s := 0.0
	for _, z := range u {
		s += real(z)*real(z) + imag(z)*imag(z)
	}
	return math.Sqrt(s * l / float64(len(u)))
}

// TimeMean returns (1/T) int_0^T |sum_j w_j e^{-i t lambda_j}|^2 dt, the time
// mean of Wiener's theorem for the pure point measure with the weights w_j at
// the points lambda_j.
func TimeMean(w, lambda []float64, T float64) (float64, error) {
	if len(w) != len(lambda) || T <= 0 {
		return 0, ErrSize
	}
	// region mean
	sum := 0.0
	for j := range w {
		for k := range w {
			y := T * (lambda[j] - lambda[k])
			sinc := 1.0
			if y != 0 {
				sinc = math.Sin(y) / y
			}
			sum += w[j] * w[k] * sinc
		}
	}
	// endregion
	return sum, nil
}
