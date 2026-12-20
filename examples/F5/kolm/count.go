package kolm

// Programs lists every binary string of length less than n, shortest
// first and in the order of their numbers: the strings with the numbers
// 0, 1, ..., 2^n − 2.
func Programs(n int) []string {
	if n <= 0 {
		return nil
	}
	out := make([]string, 0, 1<<n-1)
	for e := 0; e < 1<<n-1; e++ {
		out = append(out, Str(e))
	}
	return out
}

// CountRow is one line of the counting argument for a length n and a
// deficiency c: Short is the number of strings of length n that some
// D-program of length less than n − c prints, and Bound is 2^(n−c) − 1, the
// number of such programs. Count needs 0 ≤ c ≤ n.
type CountRow struct {
	N, C, Short, Bound int
}

// Count runs the counting argument by listing (alg:kolm-count): it runs D
// on every program of length less than n − c and counts the distinct
// outputs of length n.
func Count(n, c int) CountRow {
	// region count
	seen := map[string]bool{}
	for _, p := range Programs(n - c) {
		if x, ok := RunD(p); ok && len(x) == n {
			seen[x] = true
		}
	}
	return CountRow{N: n, C: c, Short: len(seen), Bound: 1<<(n-c) - 1}
	// endregion count
}

// Incompressible is the number of strings x of length n with C_D(x) ≥ n,
// found from DescribeD on all 2^n strings.
func Incompressible(n int) int {
	k := 0
	for e := 1<<n - 1; e < 1<<(n+1)-1; e++ {
		if CD(Str(e)) >= n {
			k++
		}
	}
	return k
}
