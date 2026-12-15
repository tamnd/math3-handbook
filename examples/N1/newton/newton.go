// Package newton runs Newton's method for a root of a function of one real
// variable, as in N1 Chapter 13 (alg:newton), with its stopping rule and the
// ways in which it fails.
package newton

import (
	"errors"
	"math"
)

// ErrFlat reports a step at a point where the derivative is 0, so the tangent
// line does not meet the axis.
var ErrFlat = errors.New("newton: the derivative is 0")

// ErrNoConvergence reports that maxSteps steps did not meet the tolerance, or
// that an iterate is no longer a finite number.
var ErrNoConvergence = errors.New("newton: no convergence within the step limit")

// Newton runs x_{n+1} = x_n - f(x_n)/df(x_n) from x0, where df is the
// derivative of f. It stops at the first n with |x_n - x_{n-1}| <= tol and
// returns x_n and n. Near a simple root the last step bounds the error of the
// iterate before it (Section 13.4), and the returned x_n is closer still.
func Newton(f, df func(float64) float64, x0, tol float64, maxSteps int) (x float64, n int, err error) {
	// region newton
	x = x0
	for n = 1; n <= maxSteps; n++ {
		d := df(x)
		if d == 0 {
			return x, n, ErrFlat
		}
		next := x - f(x)/d
		if math.IsNaN(next) || math.IsInf(next, 0) {
			return x, n, ErrNoConvergence
		}
		step := math.Abs(next - x)
		x = next
		if step <= tol {
			return x, n, nil
		}
	}
	// endregion
	return x, maxSteps, ErrNoConvergence
}

// Trace returns x0 and the next n Newton iterates, with no stopping rule. It
// stops early, with a shorter slice, at a point where the derivative is 0.
func Trace(f, df func(float64) float64, x0 float64, n int) []float64 {
	xs := []float64{x0}
	x := x0
	for k := 0; k < n; k++ {
		d := df(x)
		if d == 0 {
			break
		}
		x -= f(x) / d
		xs = append(xs, x)
	}
	return xs
}
