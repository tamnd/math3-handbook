// Package pathfollowing computes the examples of C17 Chapter 12, "Path-following interior point methods".
//
// It holds the short-step method for a self-concordant barrier of a bounded set (the logarithmic barrier of
// a polytope and the barrier of a disk), the primal-dual short-step method with the Nesterov-Todd direction for
// linear and semidefinite programs, the scaling point of two positive definite matrices, and exact rational
// certificates of the duality gap.
package pathfollowing

import (
	"errors"
	"math"
)

// Vec is a vector of real numbers.
type Vec []float64

// Mat is a dense matrix, stored by rows.
type Mat [][]float64

// Dot returns the inner product of x and y.
func Dot(x, y Vec) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

// Axpy returns x + a y.
func Axpy(x Vec, a float64, y Vec) Vec {
	z := make(Vec, len(x))
	for i := range x {
		z[i] = x[i] + a*y[i]
	}
	return z
}

// MulVec returns the product A x.
func MulVec(a Mat, x Vec) Vec {
	y := make(Vec, len(a))
	for i, row := range a {
		y[i] = Dot(row, x)
	}
	return y
}

// Zeros returns the n x n zero matrix.
func Zeros(n int) Mat {
	a := make(Mat, n)
	for i := range a {
		a[i] = make([]float64, n)
	}
	return a
}

// ErrNotPositive reports a matrix that is not positive definite.
var ErrNotPositive = errors.New("pathfollowing: matrix is not positive definite")

// Solve returns the solution of H x = r for a positive definite H, by the factorization of Cholesky.
func Solve(h Mat, r Vec) (Vec, error) {
	n := len(h)
	l := Zeros(n)
	for i := 0; i < n; i++ {
		for j := 0; j <= i; j++ {
			s := h[i][j]
			for k := 0; k < j; k++ {
				s -= l[i][k] * l[j][k]
			}
			if i == j {
				if s <= 0 {
					return nil, ErrNotPositive
				}
				l[i][i] = math.Sqrt(s)
			} else {
				l[i][j] = s / l[j][j]
			}
		}
	}
	y := make(Vec, n)
	for i := 0; i < n; i++ {
		s := r[i]
		for k := 0; k < i; k++ {
			s -= l[i][k] * y[k]
		}
		y[i] = s / l[i][i]
	}
	x := make(Vec, n)
	for i := n - 1; i >= 0; i-- {
		s := y[i]
		for k := i + 1; k < n; k++ {
			s -= l[k][i] * x[k]
		}
		x[i] = s / l[i][i]
	}
	return x, nil
}

// Barrier is a self-concordant barrier phi of a convex set Q with nonempty interior, with the parameter Nu.
type Barrier interface {
	Nu() float64
	Inside(x Vec) bool // whether x is an interior point of Q
	Grad(x Vec) Vec    // phi'(x)
	Hess(x Vec) Mat    // the second derivative phi2(x)
}

// Polytope is the logarithmic barrier phi(x) = -sum_i log(b_i - <a_i, x>) of {x : A x <= b}, with nu = m.
type Polytope struct {
	A Mat
	B Vec
}

// Slack returns b - A x.
func (p Polytope) Slack(x Vec) Vec { return Axpy(p.B, -1, MulVec(p.A, x)) }

// Nu returns the number of inequalities.
func (p Polytope) Nu() float64 { return float64(len(p.A)) }

// Inside reports whether every slack is positive.
func (p Polytope) Inside(x Vec) bool {
	for _, s := range p.Slack(x) {
		if s <= 0 {
			return false
		}
	}
	return true
}

// Grad returns sum_i a_i / s_i.
func (p Polytope) Grad(x Vec) Vec {
	g := make(Vec, len(x))
	for i, s := range p.Slack(x) {
		g = Axpy(g, 1/s, p.A[i])
	}
	return g
}

// Hess returns sum_i a_i a_i^T / s_i^2.
func (p Polytope) Hess(x Vec) Mat {
	h := Zeros(len(x))
	for i, s := range p.Slack(x) {
		for j := range x {
			for k := range x {
				h[j][k] += p.A[i][j] * p.A[i][k] / (s * s)
			}
		}
	}
	return h
}

// Disk is the barrier phi(x) = -log(1 - |x|^2) of the closed unit ball, with nu = 1.
type Disk struct{}

// Nu returns 1.
func (Disk) Nu() float64 { return 1 }

// Inside reports whether |x| < 1.
func (Disk) Inside(x Vec) bool { return Dot(x, x) < 1 }

// Grad returns 2 x / (1 - |x|^2).
func (Disk) Grad(x Vec) Vec {
	q := 1 - Dot(x, x)
	return Axpy(make(Vec, len(x)), 2/q, x)
}

// Hess returns 2 I / q + 4 x x^T / q^2 with q = 1 - |x|^2.
func (Disk) Hess(x Vec) Mat {
	q := 1 - Dot(x, x)
	h := Zeros(len(x))
	for j := range x {
		h[j][j] = 2 / q
		for k := range x {
			h[j][k] += 4 * x[j] * x[k] / (q * q)
		}
	}
	return h
}

// Newton returns the Newton step d of f_t(x) = t <c, x> + phi(x) at x and the decrement
// lambda_t(x) = <phi2(x) d, d>^{1/2}.
func Newton(phi Barrier, c Vec, t float64, x Vec) (Vec, float64, error) {
	g := Axpy(phi.Grad(x), t, c)
	h := phi.Hess(x)
	d, err := Solve(h, Axpy(make(Vec, len(g)), -1, g))
	if err != nil {
		return nil, 0, err
	}
	return d, math.Sqrt(math.Max(0, -Dot(g, d))), nil
}

// Centre returns the minimizer x(t) of f_t, found by damped Newton steps x + d/(1 + lambda) from the
// interior point x, until lambda_t < tol.
func Centre(phi Barrier, c Vec, t float64, x Vec, tol float64) (Vec, error) {
	prev := math.Inf(1)
	for range 500 {
		d, lam, err := Newton(phi, c, t, x)
		if err != nil {
			return nil, err
		}
		if lam < tol || (lam < 1e-6 && lam >= prev) {
			return x, nil
		}
		prev = lam
		if lam < 0.25 {
			x = Axpy(x, 1, d)
		} else {
			x = Axpy(x, 1/(1+lam), d)
		}
	}
	return nil, errors.New("pathfollowing: no convergence")
}

// The constants of thm:pfol-short-step.
const (
	Beta  = 1.0 / 9
	Gamma = 5.0 / 36
)

// Step records one short step: the new value of t, the decrement of f_t at the old point, and the decrement at
// the new point.
type Step struct {
	T, Before, After float64
	X                Vec
}

// ShortSteps makes k short steps from a point x with lambda_t(x) <= 1/9.
func ShortSteps(phi Barrier, c Vec, t float64, x Vec, k int) ([]Step, error) {
	var steps []Step
	// region short-step
	growth := 1 + Gamma/(Beta+math.Sqrt(phi.Nu()))
	for range k {
		t *= growth                            // the new target on the path
		d, before, err := Newton(phi, c, t, x) // before <= 1/4 by the theorem
		if err != nil {
			return nil, err
		}
		x = Axpy(x, 1, d) // one full Newton step
		_, after, err := Newton(phi, c, t, x)
		if err != nil {
			return nil, err
		}
		steps = append(steps, Step{T: t, Before: before, After: after, X: x})
	}
	// endregion
	return steps, nil
}
