// Package oscillation measures where a function oscillates much, as in N3
// Chapter 13 (alg:leb-bad-intervals). The interval [a, b] is cut into n
// cells of equal length, and osc(i) is the oscillation sup - inf of the
// function on the cell i = 0, ..., n-1. A cell is bad for eps when
// osc(i) >= eps. By Lebesgue's criterion a bounded function is Riemann
// integrable exactly when the total length of the bad cells tends to 0 as
// n grows, for each eps > 0.
package oscillation

// BadLength returns the total length of the cells [a+ih, a+(i+1)h], with
// h = (b-a)/n, on which osc(i) >= eps.
func BadLength(osc func(i int) float64, a, b float64, n int, eps float64) float64 {
	// region bad
	h := (b - a) / float64(n)
	bad := 0.0
	for i := 0; i < n; i++ {
		if osc(i) >= eps {
			bad += h
		}
	}
	return bad
	// endregion
}

// Thomae returns the exact oscillation of Thomae's function on the cells of
// [0, 1] into n pieces. The function is 0 at the irrationals of a cell, so
// its oscillation on the cell [i/n, (i+1)/n] is its largest value there:
// 1/q for the smallest q such that the cell contains a fraction p/q.
func Thomae(n int) func(i int) float64 {
	return func(i int) float64 {
		for q := 1; ; q++ {
			p := (i*q + n - 1) / n // the smallest p with p/q >= i/n
			if p*n <= (i+1)*q {
				return 1 / float64(q)
			}
		}
	}
}

// FatCantor returns the exact oscillation of the indicator function of the
// fat Cantor set S on the cells of [0, 1] into n pieces, for n a power of
// 2. The set S is what remains of [0, 1] when the open middle interval of
// length 4^(-k) is removed from each of the 2^(k-1) intervals of stage
// k - 1, for k = 1, 2, .... The set contains no interval, so a cell that
// meets S also meets its complement, and the oscillation is 1 if the cell
// meets S and 0 otherwise.
func FatCantor(n int) func(i int) float64 {
	return func(i int) float64 {
		u, v := float64(i)/float64(n), float64(i+1)/float64(n)
		if meets(0, 1, 1, u, v) {
			return 1
		}
		return 0
	}
}

// meets reports whether [u, v] meets the part of S inside the interval
// [s, t] of stage k - 1. The ends of each stage interval lie in S.
func meets(s, t float64, k int, u, v float64) bool {
	if v < s || u > t {
		return false
	}
	if (u <= s && s <= v) || (u <= t && t <= v) {
		return true
	}
	// Now s < u <= v < t: look at the two intervals of stage k.
	g := 1.0
	for j := 0; j < k; j++ {
		g /= 4
	}
	m := (s + t) / 2
	l, r := m-g/2, m+g/2
	if u > l && v < r {
		return false // the cell lies in the removed gap
	}
	return meets(s, l, k+1, u, v) || meets(r, t, k+1, u, v)
}

// Sampled returns an estimate of the oscillation of f on the cells of [a, b]
// into n pieces: the largest minus the smallest of the values at s+1 equally
// spaced points of the cell. It is at most the true oscillation.
func Sampled(f func(float64) float64, a, b float64, n, s int) func(i int) float64 {
	h := (b - a) / float64(n)
	return func(i int) float64 {
		lo, hi := f(a+float64(i)*h), f(a+float64(i)*h)
		for j := 1; j <= s; j++ {
			y := f(a + (float64(i)+float64(j)/float64(s))*h)
			lo, hi = min(lo, y), max(hi, y)
		}
		return hi - lo
	}
}
