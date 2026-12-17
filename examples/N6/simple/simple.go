// Package simple computes the staircase approximations of a function and the
// sets of slow convergence of Egorov's theorem, as in N6 Chapter 4
// (alg:mfn-staircase and alg:mfn-egorov).
//
// A function on [0, 1] is sampled at the midpoints of M equal cells, and each
// cell carries the measure 1/M. So a set of cells stands for a set of reals,
// and its measure is the number of its cells over M.
package simple

import "math"

// Stair returns the value of the n-th staircase function at a point where
// the function has the value y >= 0: the largest multiple of 2^-n that is at
// most y, cut off at the height n.
func Stair(y float64, n int) float64 {
	// region stair
	if y >= float64(n) {
		return float64(n)
	}
	step := math.Ldexp(1, -n) // 2^-n
	return step * math.Floor(y/step)
	// endregion
}

// Midpoints returns the midpoints of the M equal cells of [0, 1].
func Midpoints(m int) []float64 {
	xs := make([]float64, m)
	for i := range xs {
		xs[i] = (float64(i) + 0.5) / float64(m)
	}
	return xs
}

// Staircase returns the values of the n-th staircase function of f at the
// points xs. The values of f must be nonnegative.
func Staircase(f func(float64) float64, xs []float64, n int) []float64 {
	out := make([]float64, len(xs))
	for i, x := range xs {
		out[i] = Stair(f(x), n)
	}
	return out
}

// CheckStaircase checks the two claims of thm:mfn-simple-approx at the
// points xs for the steps 1, ..., nmax: each staircase lies below the next
// one, and f - phi_n <= 2^-n at the points where f < n. It returns the first
// step and point where a claim fails, or (0, -1) when both hold.
func CheckStaircase(f func(float64) float64, xs []float64, nmax int) (int, int) {
	// region check
	prev := make([]float64, len(xs)) // phi_0 = 0
	for n := 1; n <= nmax; n++ {
		cur := Staircase(f, xs, n)
		for i, x := range xs {
			if cur[i] < prev[i] || cur[i] > f(x) {
				return n, i
			}
			if f(x) < float64(n) && f(x)-cur[i] > math.Ldexp(1, -n) {
				return n, i
			}
		}
		prev = cur
	}
	return 0, -1
	// endregion
}

// SlowSet returns the measure of the set of cells of [0, 1] at whose
// midpoint |f_k - f| >= eps for some k with N <= k <= K: the set where the
// sequence is still eps away from its limit after the index N.
func SlowSet(fk func(k int, x float64) float64, f func(float64) float64,
	m, n, kmax int, eps float64) float64 {
	// region slow
	bad := 0
	for _, x := range Midpoints(m) {
		for k := n; k <= kmax; k++ {
			if math.Abs(fk(k, x)-f(x)) >= eps {
				bad++
				break
			}
		}
	}
	return float64(bad) / float64(m)
	// endregion
}
