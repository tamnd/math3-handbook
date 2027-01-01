// Package structured computes the examples of C23 Chapter 3 on structured populations.
//
// It builds Leslie and stage matrices, finds their growth factor, stable distribution and
// reproductive values, the number R0 of a split A = F + S, the sensitivities and
// elasticities of the growth factor, solves the renewal equation of births on a grid,
// follows the general relative entropy along an orbit, and treats growth in a random
// environment and the seed bank. The random parts take a generator of Go's math/rand/v2.
package structured

import (
	"math"
	"math/cmplx"
)

// Mat is a square matrix, stored by rows.
type Mat [][]float64

// Zero returns the n by n zero matrix.
func Zero(n int) Mat {
	a := make(Mat, n)
	for i := range a {
		a[i] = make([]float64, n)
	}
	return a
}

// Identity returns the n by n identity matrix.
func Identity(n int) Mat {
	a := Zero(n)
	for i := range n {
		a[i][i] = 1
	}
	return a
}

// Mul returns the product ab.
func Mul(a, b Mat) Mat {
	n := len(a)
	c := Zero(n)
	for i := range n {
		for k := range n {
			for j := range n {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

// Add returns a + t b.
func Add(a, b Mat, t float64) Mat {
	c := Zero(len(a))
	for i := range a {
		for j := range a {
			c[i][j] = a[i][j] + t*b[i][j]
		}
	}
	return c
}

// MulVec returns the vector a x.
func MulVec(a Mat, x []float64) []float64 {
	y := make([]float64, len(a))
	for i := range a {
		for j, xj := range x {
			y[i] += a[i][j] * xj
		}
	}
	return y
}

// VecMul returns the row vector x^T a.
func VecMul(x []float64, a Mat) []float64 {
	y := make([]float64, len(a))
	for i, xi := range x {
		for j := range a {
			y[j] += xi * a[i][j]
		}
	}
	return y
}

// Inverse returns the inverse of a by Gauss-Jordan elimination with partial pivots.
func Inverse(a Mat) Mat {
	n := len(a)
	m := Zero(n)
	inv := Identity(n)
	for i := range n {
		copy(m[i], a[i])
	}
	for c := range n {
		p := c
		for r := c + 1; r < n; r++ {
			if math.Abs(m[r][c]) > math.Abs(m[p][c]) {
				p = r
			}
		}
		m[c], m[p] = m[p], m[c]
		inv[c], inv[p] = inv[p], inv[c]
		d := m[c][c]
		for j := range n {
			m[c][j] /= d
			inv[c][j] /= d
		}
		for r := range n {
			if r != c && m[r][c] != 0 {
				f := m[r][c]
				for j := range n {
					m[r][j] -= f * m[c][j]
					inv[r][j] -= f * inv[c][j]
				}
			}
		}
	}
	return inv
}

// CharPoly returns the coefficients c of det(zI - a) = z^n + c[1] z^{n-1} + ... + c[n],
// with c[0] = 1, by the method of Faddeev and LeVerrier.
func CharPoly(a Mat) []float64 {
	n := len(a)
	c := make([]float64, n+1)
	c[0] = 1
	m := Zero(n)
	for k := 1; k <= n; k++ {
		m = Mul(a, m)
		for i := range n {
			m[i][i] += c[k-1]
		}
		am := Mul(a, m)
		tr := 0.0
		for i := range n {
			tr += am[i][i]
		}
		c[k] = -tr / float64(k)
	}
	return c
}

// Eigenvalues returns the n eigenvalues of a, as the roots of the characteristic
// polynomial found by the iteration of Durand and Kerner.
func Eigenvalues(a Mat) []complex128 {
	c := CharPoly(a)
	n := len(a)
	z := make([]complex128, n)
	scale := 1.0
	for _, ck := range c[1:] {
		scale = math.Max(scale, math.Abs(ck))
	}
	for i := range z {
		z[i] = cmplx.Pow(complex(0.4, 0.9), complex(float64(i), 0)) * complex(scale, 0)
	}
	p := func(x complex128) complex128 {
		s := complex(1, 0)
		for _, ck := range c[1:] {
			s = s*x + complex(ck, 0)
		}
		return s
	}
	for range 2000 {
		for i := range z {
			d := complex(1, 0)
			for j := range z {
				if j != i {
					d *= z[i] - z[j]
				}
			}
			if d != 0 {
				z[i] -= p(z[i]) / d
			}
		}
	}
	return z
}

// SpectralRadius returns the largest modulus of an eigenvalue of a.
func SpectralRadius(a Mat) float64 {
	r := 0.0
	for _, z := range Eigenvalues(a) {
		r = math.Max(r, cmplx.Abs(z))
	}
	return r
}
