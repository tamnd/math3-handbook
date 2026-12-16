// Package strings holds the string algorithms of D12, Chapter 10.
package strings

// Naive returns the shifts s at which p occurs in t, and the number of letter comparisons.
func Naive(t, p string) ([]int, int) {
	n, m := len(t), len(p)
	var occ []int
	cmp := 0
	// region naive
	for s := 0; s+m <= n; s++ { // try each shift
		j := 0
		for j < m {
			cmp++
			if t[s+j] != p[j] {
				break // the first mismatch ends this shift
			}
			j++
		}
		if j == m {
			occ = append(occ, s)
		}
	}
	// endregion naive
	return occ, cmp
}
