// Package series sums series of real numbers with a proved bound on the error,
// for N1, Chapter 4 (alg:series-sum). Each function stops when the bound that a
// theorem of the chapter gives is at most the tolerance, so the caller knows
// how far the partial sum can be from the sum.
package series

// AlternatingSum sums a(1) - a(2) + a(3) - ... for terms a(k) that decrease
// to 0. It stops at the first n with a(n+1) <= tol. By the alternating series
// test the sum L satisfies |L - s| <= bound, where s is the partial sum s_n and
// bound is a(n+1). It returns s, bound and n.
func AlternatingSum(a func(k int) float64, tol float64) (s, bound float64, n int) {
	// region alternating
	sign := 1.0
	for n = 1; ; n++ {
		s += sign * a(n)
		sign = -sign
		if bound = a(n + 1); bound <= tol {
			return s, bound, n
		}
	}
	// endregion
}

// RatioSum sums a(1) + a(2) + ... for positive terms with a(k+1) <= q*a(k)
// for every k >= m, where 0 < q < 1. It stops at the first n >= m with
// a(n+1)/(1-q) <= tol. The tail a(n+1) + a(n+2) + ... is at most
// a(n+1)(1 + q + q^2 + ...) = a(n+1)/(1-q), so the sum L satisfies
// 0 <= L - s <= bound. It returns s, bound and n.
func RatioSum(a func(k int) float64, q float64, m int, tol float64) (s, bound float64, n int) {
	// region ratio
	for n = 1; ; n++ {
		s += a(n)
		if n < m {
			continue
		}
		if bound = a(n+1) / (1 - q); bound <= tol {
			return s, bound, n
		}
	}
	// endregion
}
