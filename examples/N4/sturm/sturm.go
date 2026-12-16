// Package sturm computes the eigenvalues and eigenfunctions of a regular
// Sturm-Liouville problem
//
//	-(p y')' + q y = lambda w y  on [a, b],
//	y(a) cos(alpha) - p(a) y'(a) sin(alpha) = 0,
//	y(b) cos(beta) - p(b) y'(b) sin(beta) = 0,
//
// by shooting on the Pruefer angle (N4 Chapter 8, alg:strm-pruefer-shoot). The
// angle theta with y = r sin(theta) and p y' = r cos(theta) starts at alpha,
// and lambda is the k-th eigenvalue exactly when theta(b) = beta + (k-1) pi.
package sturm

import (
	"errors"
	"math"

	"github.com/tamnd/math3-handbook/examples/N4/rk"
)

// Problem is a regular Sturm-Liouville problem. P and W must be positive on
// [A, B], Alpha must lie in [0, pi) and Beta in (0, pi].
type Problem struct {
	P, Q, W     func(t float64) float64
	A, B        float64
	Alpha, Beta float64
}

// ErrNoBracket reports that no interval around the eigenvalue was found.
var ErrNoBracket = errors.New("sturm: no bracket for the eigenvalue")

// Theta integrates the Pruefer equation
//
//	theta' = cos(theta)^2 / p + (lambda w - q) sin(theta)^2
//
// from theta(a) = alpha with n steps of the classical Runge-Kutta method and
// returns theta(b).
func (pr Problem) Theta(lambda float64, n int) float64 {
	field := func(t float64, x []float64) []float64 {
		c, s := math.Cos(x[0]), math.Sin(x[0])
		return []float64{c*c/pr.P(t) + (lambda*pr.W(t)-pr.Q(t))*s*s}
	}
	_, xs := rk.Solve(rk.RK4, field, pr.A, pr.B, []float64{pr.Alpha}, n)
	return xs[n][0]
}

// Eigenvalue returns the k-th eigenvalue, k >= 1, to the tolerance tol. It
// widens a starting interval until theta(b) lies below the target at the
// left end and above it at the right end, and then bisects.
func (pr Problem) Eigenvalue(k, n int, tol float64) (float64, error) {
	// region pruefer-shoot
	target := pr.Beta + float64(k-1)*math.Pi
	lo, hi := -1.0, 1.0
	for i := 0; pr.Theta(lo, n) >= target; i++ {
		if i == 60 {
			return 0, ErrNoBracket
		}
		lo *= 2
	}
	for i := 0; pr.Theta(hi, n) < target; i++ {
		if i == 60 {
			return 0, ErrNoBracket
		}
		hi *= 2
	}
	for hi-lo > tol*math.Max(1, math.Abs(hi)) {
		mid := (lo + hi) / 2
		if pr.Theta(mid, n) < target {
			lo = mid
		} else {
			hi = mid
		}
	}
	return (lo + hi) / 2, nil
	// endregion
}

// Eigenfunction solves the equation for the given lambda from y(a) =
// sin(alpha), p(a) y'(a) = cos(alpha) with n Runge-Kutta steps. It returns
// the times and the values of y.
func (pr Problem) Eigenfunction(lambda float64, n int) ([]float64, []float64) {
	field := func(t float64, x []float64) []float64 {
		return []float64{x[1] / pr.P(t), (pr.Q(t) - lambda*pr.W(t)) * x[0]}
	}
	ts, xs := rk.Solve(rk.RK4, field, pr.A, pr.B, []float64{math.Sin(pr.Alpha), math.Cos(pr.Alpha)}, n)
	ys := make([]float64, len(xs))
	for i, x := range xs {
		ys[i] = x[0]
	}
	return ts, ys
}

// Zeros counts the changes of sign in ys[1 : len(ys)-1], the zeros inside
// the interval.
func Zeros(ys []float64) int {
	z := 0
	for i := 2; i < len(ys)-1; i++ {
		if ys[i-1]*ys[i] < 0 {
			z++
		}
	}
	return z
}
