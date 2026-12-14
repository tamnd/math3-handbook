package bisection

import (
	"errors"
	"math"
)

// ErrNoSignChange reports that f(a) and f(b) have the same sign, so the
// intermediate value theorem gives no root in [a, b].
var ErrNoSignChange = errors.New("bisection: f(a) and f(b) have the same sign")

// ErrBadInput reports that a < b or tol > 0 fails.
var ErrBadInput = errors.New("bisection: need a < b and tol > 0")

// FindRoot runs bisection in float64 on a function f that is continuous on
// [a, b], with f(a) and f(b) of opposite signs. It halves the interval until
// it is no longer than tol, or until no float64 lies strictly between the
// two ends. It returns the last interval [lo, hi] and the number of halvings.
// The interval holds a root of f, so its midpoint lies within (hi-lo)/2 of
// that root. If a midpoint m gives f(m) = 0, it returns [m, m].
func FindRoot(f func(float64) float64, a, b, tol float64) (lo, hi float64, steps int, err error) {
	if !(a < b) || !(tol > 0) {
		return a, b, 0, ErrBadInput
	}
	fa, fb := f(a), f(b)
	if fa == 0 {
		return a, a, 0, nil
	}
	if fb == 0 {
		return b, b, 0, nil
	}
	if (fa < 0) == (fb < 0) {
		return a, b, 0, ErrNoSignChange
	}
	// region findroot
	lo, hi = a, b
	for hi-lo > tol {
		m := lo + (hi-lo)/2
		if m <= lo || m >= hi {
			break // lo and hi are neighbours in float64
		}
		fm := f(m)
		steps++
		if fm == 0 {
			return m, m, steps, nil
		}
		if (fm < 0) == (fa < 0) {
			lo = m // f(m) has the sign of f(a): keep the right half
		} else {
			hi = m // f(m) has the sign of f(b): keep the left half
		}
	}
	return lo, hi, steps, nil
	// endregion
}

// StepsFor returns the least n with (b-a)/2^n <= tol, the number of
// halvings that the error bound of FindRoot asks for.
func StepsFor(a, b, tol float64) int {
	n := int(math.Ceil(math.Log2((b - a) / tol)))
	if n < 0 {
		n = 0
	}
	for n > 0 && (b-a)/math.Ldexp(1, n-1) <= tol {
		n--
	}
	for (b-a)/math.Ldexp(1, n) > tol {
		n++
	}
	return n
}
