// Package normalcdf computes the standard normal distribution function Phi
// with Simpson's rule, an example of P1 Chapter 6.
//
// Phi(x) is the integral of the standard normal density from minus infinity
// to x. It has no formula in elementary functions, so the program integrates
// the density from 0 to x with Simpson's rule and adds Phi(0) = 1/2. The
// error function of the standard library, math.Erf, gives the reference
// values: Phi(x) = (1 + erf(x / sqrt 2)) / 2.
package normalcdf

import (
	"math"
	"math/rand/v2"
)

// Density returns the standard normal density exp(-x^2/2) / sqrt(2 pi).
func Density(x float64) float64 {
	return math.Exp(-x*x/2) / math.Sqrt(2*math.Pi)
}

// Simpson returns Simpson's rule for the integral of f over [a, b] with n
// panels, where n is even and at least 2.
func Simpson(f func(float64) float64, a, b float64, n int) float64 {
	// region simpson
	h := (b - a) / float64(n)
	s := f(a) + f(b)
	for k := 1; k < n; k++ {
		if k%2 == 1 {
			s += 4 * f(a+float64(k)*h) // the odd nodes
		} else {
			s += 2 * f(a+float64(k)*h) // the even nodes inside
		}
	}
	// endregion
	return h * s / 3
}

// Phi returns the value at x of the standard normal distribution function,
// by Simpson's rule with n panels on [0, |x|].
func Phi(x float64, n int) float64 {
	// region phi
	if x < 0 {
		return 1 - Phi(-x, n) // the symmetry Phi(-x) = 1 - Phi(x)
	}
	return 0.5 + Simpson(Density, 0, x, n)
	// endregion
}

// PhiErf returns Phi(x) from the error function of the standard library.
// The form with math.Erfc keeps its accuracy for large negative x.
func PhiErf(x float64) float64 {
	return 0.5 * math.Erfc(-x/math.Sqrt2)
}

// Bound returns the bound of the error theorem for Simpson's rule on [0, |x|]
// with n panels: |x| h^4 M4 / 180 with h = |x| / n, where M4 = 3 / sqrt(2 pi)
// is the largest value of the fourth derivative of the density, at 0.
func Bound(x float64, n int) float64 {
	x = math.Abs(x)
	h := x / float64(n)
	return x * h * h * h * h * 3 / math.Sqrt(2*math.Pi) / 180
}

// ErrorTable returns the errors |Phi(x, n) - PhiErf(x)|, one row for each
// number of panels n in ns and one column for each x in xs.
func ErrorTable(xs []float64, ns []int) [][]float64 {
	t := make([][]float64, len(ns))
	for i, n := range ns {
		t[i] = make([]float64, len(xs))
		for j, x := range xs {
			t[i][j] = math.Abs(Phi(x, n) - PhiErf(x))
		}
	}
	return t
}

// Quantile returns the number x with PhiErf(x) = p, for 0 < p < 1, by
// bisection on [-40, 40]. It halves the interval 100 times, which is more
// than enough for the precision of a float64.
func Quantile(p float64) float64 {
	// region quantile
	lo, hi := -40.0, 40.0 // PhiErf(lo) < p < PhiErf(hi)
	for i := 0; i < 100; i++ {
		mid := (lo + hi) / 2
		if PhiErf(mid) < p {
			lo = mid
		} else {
			hi = mid
		}
	}
	return (lo + hi) / 2
	// endregion
}

// Normal returns a sample of the standard normal law by inversion: it applies
// Quantile to a uniform number in (0, 1).
func Normal(r *rand.Rand) float64 {
	u := r.Float64() // in [0, 1)
	for u == 0 {
		u = r.Float64()
	}
	return Quantile(u)
}
