// Package fredholm computes Fredholm determinants of continuous kernels on an
// interval. It has the programs of N24, Chapter 2.
//
// A quadrature rule with nodes x_i and weights w_i turns the equation
// u - lambda K u = g into a linear system. The determinant of its matrix
// I - lambda (k(x_i, x_j) w_j) tends to the Fredholm determinant D(lambda).
package fredholm

import (
	"math"
	"math/cmplx"
)

// Kernel is a function k(x, y).
type Kernel func(x, y float64) float64

// Rule is a quadrature rule: the integral of f is about the sum of W[i] f(X[i]).
type Rule struct{ X, W []float64 }

// Riemann returns the rule with the nodes a + ih, i = 1, ..., n, h = (b-a)/n,
// and all weights equal to h.
func Riemann(a, b float64, n int) Rule {
	r := Rule{make([]float64, n), make([]float64, n)}
	h := (b - a) / float64(n)
	for i := range r.X {
		r.X[i], r.W[i] = a+float64(i+1)*h, h
	}
	return r
}

// Gauss returns the Gauss-Legendre rule with n nodes on [a, b]. The nodes are
// the zeros of the Legendre polynomial P_n, found by Newton's method.
func Gauss(a, b float64, n int) Rule {
	r := Rule{make([]float64, n), make([]float64, n)}
	for i := range r.X {
		t := math.Cos(math.Pi * (float64(i) + 0.75) / (float64(n) + 0.5))
		var dp float64
		for step := 0; step < 50; step++ {
			p, q := 1.0, 0.0
			for j := 1; j <= n; j++ {
				p, q = (float64(2*j-1)*t*p-float64(j-1)*q)/float64(j), p
			}
			dp = float64(n) * (t*p - q) / (t*t - 1)
			d := p / dp
			t -= d
			if math.Abs(d) < 1e-15 {
				break
			}
		}
		r.X[n-1-i] = a + (b-a)*(1+t)/2
		r.W[n-1-i] = (b - a) / ((1 - t*t) * dp * dp)
	}
	return r
}

// Det returns the determinant of I - lambda (k(x_i, x_j) w_j) for the nodes and
// weights of r.
func Det(k Kernel, r Rule, lambda complex128) complex128 {
	// region matrix
	n := len(r.X)
	m := make([][]complex128, n)
	for i := range m {
		m[i] = make([]complex128, n)
		for j := range m[i] {
			m[i][j] = -lambda * complex(k(r.X[i], r.X[j])*r.W[j], 0)
		}
		m[i][i]++
	}
	return eliminate(m)
	// endregion
}

// DetReal is Det for a real number lambda.
func DetReal(k Kernel, r Rule, lambda float64) float64 {
	return real(Det(k, r, complex(lambda, 0)))
}

// eliminate returns the determinant of m by Gaussian elimination with row
// exchanges. It overwrites m.
func eliminate(m [][]complex128) complex128 {
	det := complex(1, 0)
	for c := range m {
		p := c
		for i := c + 1; i < len(m); i++ {
			if cmplx.Abs(m[i][c]) > cmplx.Abs(m[p][c]) {
				p = i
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
		for i := c + 1; i < len(m); i++ {
			f := m[i][c] / m[c][c]
			for j := c; j < len(m); j++ {
				m[i][j] -= f * m[c][j]
			}
		}
	}
	return det
}

// Coefficients returns the coefficients of lambda^0, ..., lambda^(count-1) in
// the determinant of the rule r. It takes the mean of D(lambda) lambda^(-n)
// over 64 points of the circle with the given radius.
func Coefficients(k Kernel, r Rule, radius float64, count int) []float64 {
	const points = 64
	c := make([]complex128, count)
	for p := 0; p < points; p++ {
		w := cmplx.Rect(radius, 2*math.Pi*float64(p)/points)
		d, power := Det(k, r, w), complex(1.0/points, 0)
		for n := range c {
			c[n] += d * power
			power /= w
		}
	}
	out := make([]float64, count)
	for n := range c {
		out[n] = real(c[n])
	}
	return out
}

// Zero returns a zero of the determinant between lo and hi by bisection. The
// determinant must have different signs at lo and hi.
func Zero(k Kernel, r Rule, lo, hi float64) float64 {
	s := DetReal(k, r, lo)
	for i := 0; i < 60; i++ {
		mid := (lo + hi) / 2
		if DetReal(k, r, mid)*s > 0 {
			lo = mid
		} else {
			hi = mid
		}
	}
	return (lo + hi) / 2
}

// Solve returns the values at the nodes of the solution of u - lambda K u = g
// for the rule r, by Cramer's rule: each unknown is a quotient of determinants.
func Solve(k Kernel, r Rule, lambda float64, g func(x float64) float64) []float64 {
	n := len(r.X)
	d := DetReal(k, r, lambda)
	u := make([]float64, n)
	for c := range u {
		m := make([][]complex128, n)
		for i := range m {
			m[i] = make([]complex128, n)
			for j := range m[i] {
				m[i][j] = complex(-lambda*k(r.X[i], r.X[j])*r.W[j], 0)
			}
			m[i][i]++
			m[i][c] = complex(g(r.X[i]), 0)
		}
		u[c] = real(eliminate(m)) / d
	}
	return u
}
