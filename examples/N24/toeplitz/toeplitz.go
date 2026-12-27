// Package toeplitz computes Toeplitz determinants, the constants of the two
// limit theorems of Szegő, and the eigenvalues of Toeplitz matrices. It has the
// programs of N24, Chapter 10.
//
// The symbol a is a function on the unit circle. Its Fourier coefficient a_k is
// the mean of a(z) z^(-k). The Toeplitz matrix of size n has the entry a_(j-k)
// in row j and column k, with 0 <= j, k < n. The Hankel matrix has the entry
// a_(j+k+1).
package toeplitz

import (
	"math"
	"math/cmplx"
	"sort"
)

// Coef gives the Fourier coefficient a_k of a symbol.
type Coef func(k int) complex128

// Symbol is a function on the unit circle.
type Symbol func(z complex128) complex128

// Matrix returns the Toeplitz matrix of size n.
func Matrix(a Coef, n int) [][]complex128 {
	return build(n, func(j, k int) complex128 { return a(j - k) })
}

// Hankel returns the first n rows and columns of the Hankel matrix.
func Hankel(a Coef, n int) [][]complex128 {
	return build(n, func(j, k int) complex128 { return a(j + k + 1) })
}

func build(n int, entry func(j, k int) complex128) [][]complex128 {
	m := make([][]complex128, n)
	for j := range m {
		m[j] = make([]complex128, n)
		for k := range m[j] {
			m[j][k] = entry(j, k)
		}
	}
	return m
}

// Det returns the Toeplitz determinant D_n of the symbol with the coefficients
// a. It uses elimination with row exchanges. D_0 is 1.
func Det(a Coef, n int) complex128 {
	// region det
	m, det := Matrix(a, n), complex(1, 0)
	for c := 0; c < n; c++ {
		p := c
		for j := c + 1; j < n; j++ {
			if cmplx.Abs(m[j][c]) > cmplx.Abs(m[p][c]) {
				p = j
			}
		}
		if m[p][c] == 0 {
			return 0
		}
		if p != c {
			m[p], m[c] = m[c], m[p]
			det = -det
		}
		det *= m[c][c]
		for j := c + 1; j < n; j++ {
			f := m[j][c] / m[c][c]
			for k := c; k < n; k++ {
				m[j][k] -= f * m[c][k]
			}
		}
	}
	return det
	// endregion
}

// Coefficients returns the Fourier coefficients of f. It replaces the mean over
// the circle by the mean over the given number of equally spaced points. For a
// trigonometric polynomial of degree less than points/2 this is exact for
// |k| < points/2.
func Coefficients(f Symbol, points int) Coef {
	v := make([]complex128, points)
	for p := range v {
		v[p] = f(root(p, points))
	}
	known := map[int]complex128{}
	return func(k int) complex128 {
		if c, ok := known[k]; ok {
			return c
		}
		var s complex128
		for p := range v {
			s += v[p] * root(-k*p, points)
		}
		s /= complex(float64(points), 0)
		known[k] = s
		return s
	}
}

// root returns exp(2 pi i p/n).
func root(p, n int) complex128 {
	p = ((p % n) + n) % n
	return cmplx.Rect(1, 2*math.Pi*float64(p)/float64(n))
}

// Constants returns the two constants of the limit theorems for a = exp(b): the
// geometric mean G = exp(b_0) and E = exp(sum of k b_k b_(-k)). The sum has the
// terms k = 1, ..., terms.
func Constants(b Coef, terms int) (g, e complex128) {
	// region constants
	sum := complex(0, 0)
	for k := 1; k <= terms; k++ {
		sum += complex(float64(k), 0) * b(k) * b(-k)
	}
	return cmplx.Exp(b(0)), cmplx.Exp(sum)
	// endregion
}

// GeometricMean returns exp(mean of log a) for a positive symbol a, with the
// mean over equally spaced points.
func GeometricMean(a func(t float64) float64, points int) float64 {
	s := 0.0
	for p := 0; p < points; p++ {
		s += math.Log(a(2 * math.Pi * (float64(p) + 0.5) / float64(points)))
	}
	return math.Exp(s / float64(points))
}

// BestPolynomial returns the coefficients c_0, ..., c_(n-1), 1 of the polynomial
// p of degree n with leading coefficient 1 for which the mean of |p|^2 a is
// least, and this least mean. The symbol a must be real and not negative.
func BestPolynomial(a Coef, n int) (p []complex128, least float64) {
	// The mean of conj(z^j) p a is 0 for j < n: sum over k < n of
	// a_(j-k) c_k = -a_(j-n).
	m := Matrix(a, n)
	r := make([]complex128, n)
	for j := range r {
		r[j] = -a(j - n)
	}
	p = append(solve(m, r), 1)
	s := complex(0, 0)
	for k, c := range p {
		s += a(n-k) * c
	}
	return p, real(s)
}

// solve solves m x = r by elimination with row exchanges.
func solve(m [][]complex128, r []complex128) []complex128 {
	n := len(m)
	for c := 0; c < n; c++ {
		p := c
		for j := c + 1; j < n; j++ {
			if cmplx.Abs(m[j][c]) > cmplx.Abs(m[p][c]) {
				p = j
			}
		}
		m[p], m[c] = m[c], m[p]
		r[p], r[c] = r[c], r[p]
		for j := c + 1; j < n; j++ {
			f := m[j][c] / m[c][c]
			for k := c; k < n; k++ {
				m[j][k] -= f * m[c][k]
			}
			r[j] -= f * r[c]
		}
	}
	x := make([]complex128, n)
	for j := n - 1; j >= 0; j-- {
		s := r[j]
		for k := j + 1; k < n; k++ {
			s -= m[j][k] * x[k]
		}
		x[j] = s / m[j][j]
	}
	return x
}

// Eigenvalues returns the eigenvalues of the Toeplitz matrix of size n in
// rising order, by Jacobi's method. The coefficients must be real numbers with
// a_(-k) = a_k.
func Eigenvalues(a Coef, n int) []float64 {
	m := make([][]float64, n)
	for j := range m {
		m[j] = make([]float64, n)
		for k := range m[j] {
			m[j][k] = real(a(j - k))
		}
	}
	for sweep := 0; sweep < 60; sweep++ {
		off := 0.0
		for j := range m {
			for k := range m[:j] {
				off += m[j][k] * m[j][k]
			}
		}
		if off < 1e-26 {
			break
		}
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				rotate(m, p, q)
			}
		}
	}
	e := make([]float64, n)
	for j := range m {
		e[j] = m[j][j]
	}
	sort.Float64s(e)
	return e
}

// rotate makes the entry (p, q) of the symmetric matrix m equal to 0 by a
// rotation of the two coordinates p and q.
func rotate(m [][]float64, p, q int) {
	if m[p][q] == 0 {
		return
	}
	h := (m[q][q] - m[p][p]) / (2 * m[p][q])
	t := 1 / (math.Abs(h) + math.Sqrt(h*h+1))
	if h < 0 {
		t = -t
	}
	c := 1 / math.Sqrt(t*t+1)
	s := t * c
	for k := range m {
		x, y := m[k][p], m[k][q]
		m[k][p], m[k][q] = c*x-s*y, s*x+c*y
	}
	for k := range m {
		x, y := m[p][k], m[q][k]
		m[p][k], m[q][k] = c*x-s*y, s*x+c*y
	}
}

// Jump returns the coefficients of the symbol exp(i beta (t - pi)), 0 < t < 2 pi,
// which jumps at z = 1. The number beta must not be an integer.
func Jump(beta complex128) Coef {
	c := cmplx.Sin(math.Pi*beta) / math.Pi
	return func(k int) complex128 {
		return c / (beta - complex(float64(k), 0))
	}
}

// Power returns the slope of log |D_n| against log n between the sizes n and 2n.
func Power(a Coef, n int) float64 {
	// region power
	d, e := cmplx.Abs(Det(a, n)), cmplx.Abs(Det(a, 2*n))
	return math.Log(e/d) / math.Ln2
	// endregion
}

// Magnet returns the coefficients of the symbol of the plane Ising model for
// correlations along a diagonal, ((1 - k/z)/(1 - kz))^(1/2) with 0 <= k < 1.
func Magnet(k float64) Coef {
	c := complex(k, 0)
	return Coefficients(func(z complex128) complex128 {
		return cmplx.Exp((cmplx.Log(1-c/z) - cmplx.Log(1-c*z)) / 2)
	}, 1024)
}
