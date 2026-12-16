// Package roots solves one equation f(x) = 0, and a small system F(x) = 0,
// by the methods of Chapter 2 of C1: bisection, regula falsi and the Illinois
// method, fixed point iteration with Aitken's process and Steffensen's
// method, Newton's method, the secant method and Brent's method.
package roots

import "math"

// U is the unit roundoff of double precision, 2^-53.
const U = 0x1p-53

// Func is a real function of one real variable.
type Func func(float64) float64

// Bisect halves [a, b] until it is at most 2 tol long or the midpoint equals
// an end point. f(a) and f(b) must have opposite signs. It returns the
// midpoints; the last one is the answer.
func Bisect(f Func, a, b, tol float64) []float64 {
	// region bisect
	fa := f(a)
	var xs []float64
	for {
		m := a + (b-a)/2
		xs = append(xs, m)
		if b-a <= 2*tol || m == a || m == b {
			return xs
		}
		fm := f(m)
		if fm == 0 {
			return xs
		}
		if (fm < 0) == (fa < 0) {
			a, fa = m, fm
		} else {
			b = m
		}
	}
	// endregion
}

// RegulaFalsi runs regula falsi on [a, b], or the Illinois method when
// illinois is true, and stops when a step is at most tol or after maxit
// steps. It returns the new points.
func RegulaFalsi(f Func, a, b, tol float64, maxit int, illinois bool) []float64 {
	fa, fb := f(a), f(b)
	side := 0 // the end that was kept last: -1 for a, +1 for b
	var xs []float64
	for k := 0; k < maxit; k++ {
		// region regula-falsi
		x := b - fb*(b-a)/(fb-fa) // the zero of the chord
		fx := f(x)
		// endregion
		xs = append(xs, x)
		if fx == 0 || (k > 0 && math.Abs(x-xs[k-1]) <= tol) {
			return xs
		}
		// region illinois
		if (fx < 0) == (fa < 0) {
			a, fa = x, fx // b is kept
			if illinois && side == 1 {
				fb /= 2 // b was kept twice: halve its value
			}
			side = 1
		} else {
			b, fb = x, fx // a is kept
			if illinois && side == -1 {
				fa /= 2
			}
			side = -1
		}
		// endregion
	}
	return xs
}
