// Package asymptotics computes with asymptotic expansions: operations on
// truncated series, sums that stop before the smallest term, the formal
// solutions of D^2 w = q(x) w at infinity, and roots by iteration.
package asymptotics

import "math"

// A Series holds the coefficients a_0, a_1, ..., a_{n-1} of an expansion in
// powers of 1/x. The first omitted power is x^{-n}, with n = len(a).
type Series []float64

// Mul returns the expansion of the product. It has as many terms as the
// shorter factor, because the later coefficients are not known.
func Mul(a, b Series) Series {
	c := make(Series, min(len(a), len(b)))
	for n := range c {
		for k := 0; k <= n; k++ {
			c[n] += a[k] * b[n-k]
		}
	}
	return c
}

// Div returns the expansion of the quotient a/b. The coefficient b[0] must not
// be 0.
func Div(a, b Series) Series {
	d := make(Series, min(len(a), len(b)))
	for n := range d {
		s := a[n]
		for k := 1; k <= n; k++ {
			s -= b[k] * d[n-k]
		}
		d[n] = s / b[0]
	}
	return d
}

// SumBest adds term(0), term(1), ... and stops before the first term that is
// smaller than its successor. It returns the sum, the number of terms, and the
// size of the first omitted term.
//
// region best
func SumBest(term func(n int) float64) (sum float64, n int, omitted float64) {
	t := term(0)
	for t != 0 {
		next := term(n + 1)
		if math.Abs(next) > math.Abs(t) {
			break
		}
		sum += t
		t = next
		n++
	}
	return sum, n, math.Abs(t)
}

// endregion

// Euler returns the function n -> (-1)^n n! x^n.
func Euler(x float64) func(n int) float64 {
	return func(n int) float64 {
		t := 1.0
		for k := 1; k <= n; k++ {
			t *= -float64(k) * x
		}
		return t
	}
}

// S returns the integral of e^{-t}/(1+xt) over (0, ∞) for x >= 0, by the
// trapezoidal rule after the substitution t = exp(u - exp(-u)).
func S(x float64) float64 {
	const h = 1.0 / 64
	sum := 0.0
	for k := -4 * 64; k <= 5*64; k++ {
		u := float64(k) * h
		t := math.Exp(u - math.Exp(-u))
		sum += math.Exp(-t) / (1 + x*t) * t * (1 + math.Exp(-u))
	}
	return h * sum
}

// Formal returns the exponent rho and the coefficients a_0, ..., a_{n-1} of
// the formal solution e^{kappa x} x^rho (a_0 + a_1/x + ...) of D^2 w = q w, for
// q(x) ~ 1 + q[1]/x + q[2]/x^2 + ... and kappa = 1 or -1. Missing
// coefficients of q are 0, and q[0] is not used.
func Formal(q []float64, kappa float64, n int) (rho float64, a Series) {
	at := func(j int) float64 {
		if j < len(q) {
			return q[j]
		}
		return 0
	}
	rho = at(1) / (2 * kappa)
	a = make(Series, n)
	a[0] = 1
	for k := 1; k < n; k++ {
		r := rho - float64(k)
		s := (r + 1) * r * a[k-1]
		for j := 2; j <= k+1; j++ {
			s -= at(j) * a[k+1-j]
		}
		a[k] = s / (2 * kappa * float64(k))
	}
	return rho, a
}

// Fixed iterates y -> g(y) from y until two values differ by at most tol, or
// until max steps are done. It returns the last value and the number of steps.
//
// region fixed
func Fixed(g func(float64) float64, y, tol float64, max int) (float64, int) {
	for n := 1; n <= max; n++ {
		next := g(y)
		if math.Abs(next-y) <= tol {
			return next, n
		}
		y = next
	}
	return y, max
}

// TangentRoot returns the root of x tan x = 1 between kπ and kπ + π/2.
func TangentRoot(k int) (x float64, steps int) {
	p := float64(k) * math.Pi
	y, steps := Fixed(func(y float64) float64 { return math.Atan(1 / (p + y)) }, 0, 1e-14, 60)
	return p + y, steps
}

// Lambert returns the solution W of W e^W = y for y > e.
func Lambert(y float64) (w float64, steps int) {
	l := math.Log(y)
	return Fixed(func(w float64) float64 { return l - math.Log(w) }, l, 1e-14*l, 1000)
}

// endregion
