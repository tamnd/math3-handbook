package arith

// Conv returns the Dirichlet product h = f * g on 1..n, with h(m) the sum of f(d) g(m/d) over the divisors d of m.
// The slices have length n+1 and index 0 is unused. The double loop costs about n log n steps.
func Conv(f, g []int64) []int64 {
	n := len(f) - 1
	h := make([]int64, n+1)
	// region conv
	for d := 1; d <= n; d++ {
		for e := 1; d*e <= n; e++ {
			h[d*e] += f[d] * g[e]
		}
	}
	// endregion
	return h
}

// Inverse returns the Dirichlet inverse of f on 1..n. It needs f(1) = 1 or f(1) = -1, so that the values stay
// integers; it solves (f * g)(m) = 0 for g(m), m = 2, ..., n, in turn.
func Inverse(f []int64) []int64 {
	n := len(f) - 1
	g := make([]int64, n+1)
	// region inverse
	g[1] = f[1]             // 1/f(1) for f(1) = 1 or -1
	s := make([]int64, n+1) // s[m] collects f(d) g(m/d) over d > 1
	for e := 1; e <= n; e++ {
		if e > 1 {
			g[e] = -s[e] * f[1]
		}
		for d := 2; d*e <= n; d++ {
			s[d*e] += f[d] * g[e]
		}
	}
	// endregion
	return g
}
