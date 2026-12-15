// Package fixedpoint runs the fixed point iteration x_{n+1} = g(x_n) of
// N1 Chapter 13 (alg:fixed-point), with the stopping rule that the
// contraction theorem proves.
package fixedpoint

import (
	"errors"
	"math"
)

// ErrBadInput reports that 0 <= L < 1 or tol > 0 fails.
var ErrBadInput = errors.New("fixedpoint: need 0 <= L < 1 and tol > 0")

// ErrNoConvergence reports that maxSteps steps did not meet the tolerance.
var ErrNoConvergence = errors.New("fixedpoint: the step limit was reached")

// Iterate runs x_{n+1} = g(x_n) from x0. The caller promises that g maps an
// interval that holds x0 into itself and is a contraction there with the
// constant L. The loop stops at the first n with L/(1-L)*|x_n - x_{n-1}| <= tol.
// The fixed point p of g then satisfies |x_n - p| <= bound, by the a posteriori
// bound of the contraction theorem. It returns x_n, bound and n.
func Iterate(g func(float64) float64, L, x0, tol float64, maxSteps int) (x, bound float64, n int, err error) {
	if !(0 <= L && L < 1) || !(tol > 0) {
		return x0, math.Inf(1), 0, ErrBadInput
	}
	// region iterate
	x = x0
	for n = 1; n <= maxSteps; n++ {
		next := g(x)
		bound = L / (1 - L) * math.Abs(next-x) // |next - p| <= bound
		x = next
		if bound <= tol {
			return x, bound, n, nil
		}
	}
	// endregion
	return x, bound, maxSteps, ErrNoConvergence
}

// StepsFor is the a priori bound of the contraction theorem: the least n with
// L^n/(1-L)*d <= tol, where d = |x_1 - x_0|. After n steps the error is at
// most tol, whatever the iterates turn out to be.
func StepsFor(L, d, tol float64) int {
	n := 0
	for math.Pow(L, float64(n))/(1-L)*d > tol {
		n++
	}
	return n
}
