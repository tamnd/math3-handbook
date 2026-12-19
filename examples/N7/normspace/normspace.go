// Package normspace computes with the norms of N7 Chapter 1: the p-norms of
// finite sequences, the quotient norm modulo a line, and the Faber-Schauder
// expansion of a continuous function on [0, 1] (alg:bsp-pnorm,
// alg:bsp-quotient and alg:bsp-faber).
//
// PNorm scales the sequence by its largest absolute value before it takes
// powers, so large p and p = +Inf cause no overflow. QuotientNorm finds the
// distance from x to the line through 0 and v, the norm of the class of x in
// the quotient by that line, by a golden-section search: the function
// t -> ||x - t v|| is convex, and each minimizer lies in [-T, T] with
// T = 2 ||x|| / ||v||.
//
// Faber returns the coefficients of a function f in the Faber-Schauder
// system up to a level n: a_0 = f(0), a_1 = f(1) - f(0), and for the hat of
// level j and place k the value of f at the peak minus the mean of the values
// at the two ends. FaberSum adds the series back up, and the sum of the
// levels below n is the broken line L_n f through the points m/2^n.
package normspace

import "math"

// PNorm returns (sum |x_k|^p)^(1/p) for 1 <= p < Inf, and max |x_k| for
// p = +Inf.
func PNorm(x []float64, p float64) float64 {
	// region pnorm
	m := 0.0
	for _, v := range x {
		m = math.Max(m, math.Abs(v))
	}
	if m == 0 || math.IsInf(p, 1) {
		return m
	}
	s := 0.0
	for _, v := range x {
		s += math.Pow(math.Abs(v)/m, p)
	}
	return m * math.Pow(s, 1/p)
	// endregion
}

// QuotientNorm returns inf_t ||x - t v||_p, the norm of the class of x in
// the quotient of R^d by the line through 0 and v. The vector v must not be 0.
func QuotientNorm(x, v []float64, p float64) float64 {
	g := func(t float64) float64 {
		y := make([]float64, len(x))
		for i := range x {
			y[i] = x[i] - t*v[i]
		}
		return PNorm(y, p)
	}
	// region quotient
	T := 2 * PNorm(x, p) / PNorm(v, p)
	a, b := -T, T
	r := (math.Sqrt(5) - 1) / 2
	for b-a > 1e-12*(1+T) {
		c, d := b-r*(b-a), a+r*(b-a)
		if g(c) <= g(d) {
			b = d
		} else {
			a = c
		}
	}
	return g((a + b) / 2)
	// endregion
}

// Faber returns a_0, a_1 and the hat coefficients c[j][k] of f for the
// levels j = 0, ..., n-1 and the places k = 0, ..., 2^j - 1.
func Faber(f func(float64) float64, n int) (a0, a1 float64, c [][]float64) {
	// region faber
	a0, a1 = f(0), f(1)-f(0)
	c = make([][]float64, n)
	for j := 0; j < n; j++ {
		w := math.Ldexp(1, -j) // the width of a hat of level j
		c[j] = make([]float64, 1<<j)
		for k := range c[j] {
			l := float64(k) * w
			c[j][k] = f(l+w/2) - (f(l)+f(l+w))/2
		}
	}
	return a0, a1, c
	// endregion
}

// Hat returns the hat of level j and place k at x: it is 0 outside
// [k/2^j, (k+1)/2^j], 1 at the midpoint, and linear between.
func Hat(j, k int, x float64) float64 {
	w := math.Ldexp(1, -j)
	u := (x - float64(k)*w) / w // the position in the support, from 0 to 1
	if u <= 0 || u >= 1 {
		return 0
	}
	return 1 - math.Abs(2*u-1)
}

// FaberSum returns a_0 + a_1 x + sum over j and k of c[j][k] times the hat
// of level j and place k at x.
func FaberSum(a0, a1 float64, c [][]float64, x float64) float64 {
	s := a0 + a1*x
	for j := range c {
		for k, v := range c[j] {
			s += v * Hat(j, k, x)
		}
	}
	return s
}

// Interpolant returns L_n f at x, the broken line through the points
// (m/2^n, f(m/2^n)) for m = 0, ..., 2^n, at a point x of [0, 1].
func Interpolant(f func(float64) float64, n int, x float64) float64 {
	N := float64(int(1) << n)
	m := math.Min(math.Floor(x*N), N-1)
	l, r := m/N, (m+1)/N
	return f(l) + (f(r)-f(l))*(x-l)*N
}

// SupError returns the largest of |L_n f(x) - f(x)| over the points
// x = i/s of [0, 1], an estimate of ||L_n f - f|| in the uniform norm.
func SupError(f func(float64) float64, n, s int) float64 {
	e := 0.0
	for i := 0; i <= s; i++ {
		x := float64(i) / float64(s)
		e = math.Max(e, math.Abs(Interpolant(f, n, x)-f(x)))
	}
	return e
}
