// Package nystrom solves integral equations of the second kind with quadrature
// rules, and Symm's equation with weights for the logarithm. It has the methods
// of volume N24, Sections 12.2 to 12.7 and 12.9.
//
// The norm of a vector or a matrix is the maximum norm, except in GMRES, which
// uses the Euclidean norm.
package nystrom

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/N24/fredholm"
	"github.com/tamnd/math3-handbook/examples/N24/layers"
)

// Trapezoid returns the trapezoid rule with n steps, so n + 1 nodes, on [a, b].
func Trapezoid(a, b float64, n int) fredholm.Rule {
	h := (b - a) / float64(n)
	var r fredholm.Rule
	for i := range n + 1 {
		w := h
		if i == 0 || i == n {
			w = h / 2
		}
		r.X, r.W = append(r.X, a+float64(i)*h), append(r.W, w)
	}
	return r
}

// Simpson returns Simpson's rule with n steps on [a, b], for an even n.
func Simpson(a, b float64, n int) fredholm.Rule {
	r := Trapezoid(a, b, n)
	h := (b - a) / float64(n)
	for i := range r.W {
		switch {
		case i == 0 || i == n:
			r.W[i] = h / 3
		case i%2 == 1:
			r.W[i] = 4 * h / 3
		default:
			r.W[i] = 2 * h / 3
		}
	}
	return r
}

// Matrix returns the matrix of I - K_n for the nodes and weights of r.
func Matrix(k fredholm.Kernel, r fredholm.Rule) [][]float64 {
	a := make([][]float64, len(r.X))
	for i, x := range r.X {
		a[i] = make([]float64, len(r.X))
		for j, y := range r.X {
			a[i][j] = -r.W[j] * k(x, y)
		}
		a[i][i]++
	}
	return a
}

// A Solution is the solution u_n of u - K_n u = g. The numbers U are its values
// at the nodes of the rule.
type Solution struct {
	K fredholm.Kernel
	R fredholm.Rule
	G func(x float64) float64
	U []float64
}

// Solve solves u - K_n u = g.
func Solve(k fredholm.Kernel, r fredholm.Rule, g func(x float64) float64) Solution {
	// region solve
	b := make([]float64, len(r.X))
	for i, x := range r.X {
		b[i] = g(x)
	}
	u := layers.Solve(Matrix(k, r), b)
	// endregion
	return Solution{k, r, g, u}
}

// At returns u_n(x) for each x of the interval, also between the nodes.
func (s Solution) At(x float64) float64 {
	// region at
	u := s.G(x)
	for j, y := range s.R.X {
		u += s.R.W[j] * s.K(x, y) * s.U[j]
	}
	return u
	// endregion
}

// Error returns the largest value of |u_n - u| at m + 1 equally spaced points
// of [a, b].
func (s Solution) Error(u func(x float64) float64, a, b float64, m int) float64 {
	top := 0.0
	for i := range m + 1 {
		x := a + (b-a)*float64(i)/float64(m)
		top = math.Max(top, math.Abs(s.At(x)-u(x)))
	}
	return top
}

// Defect returns the norm of (K_n - K)K_n as an operator on C[a, b]: the
// maximum over x of the sum of |w_j| |e(x, x_j)|, where e(x, s) is the error of
// the rule r for the integral of k(x, y) k(y, s) over y. The integral is
// computed with the rule fine, and x runs through the points xs.
func Defect(k fredholm.Kernel, r, fine fredholm.Rule, xs []float64) float64 {
	top := 0.0
	for _, x := range xs {
		sum := 0.0
		for j, s := range r.X {
			e := 0.0
			for i, y := range r.X {
				e += r.W[i] * k(x, y) * k(y, s)
			}
			for i, y := range fine.X {
				e -= fine.W[i] * k(x, y) * k(y, s)
			}
			sum += math.Abs(r.W[j] * e)
		}
		top = math.Max(top, sum)
	}
	return top
}

// Norm returns the largest sum of the absolute values in a row.
func Norm(a [][]float64) float64 {
	top := 0.0
	for _, row := range a {
		sum := 0.0
		for _, v := range row {
			sum += math.Abs(v)
		}
		top = math.Max(top, sum)
	}
	return top
}

// Inverse returns the inverse of a, by elimination with row pivots.
func Inverse(a [][]float64) [][]float64 {
	n := len(a)
	m := make([][]float64, n)
	for i := range m {
		m[i] = make([]float64, 2*n)
		copy(m[i], a[i])
		m[i][n+i] = 1
	}
	for c := range n {
		p := c
		for i := c + 1; i < n; i++ {
			if math.Abs(m[i][c]) > math.Abs(m[p][c]) {
				p = i
			}
		}
		m[c], m[p] = m[p], m[c]
		d := m[c][c]
		for j := c; j < 2*n; j++ {
			m[c][j] /= d
		}
		for i := range m {
			if f := m[i][c]; i != c && f != 0 {
				for j := c; j < 2*n; j++ {
					m[i][j] -= f * m[c][j]
				}
			}
		}
	}
	for i := range m {
		m[i] = m[i][n:]
	}
	return m
}

// Condition returns the condition number of a in the maximum norm.
func Condition(a [][]float64) float64 { return Norm(a) * Norm(Inverse(a)) }
