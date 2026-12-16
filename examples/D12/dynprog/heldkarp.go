package dynprog

import "math/bits"

// HeldKarp returns the length of a shortest tour through the cities 0, ..., n-1, for
// the distances d, in O(2^n n^2) steps and O(2^n n) space.
func HeldKarp(d [][]int) int {
	n := len(d)
	if n == 1 {
		return 0
	}
	const inf = 1 << 60
	full := 1 << (n - 1) // the subsets of the cities 1, ..., n-1
	// region held-karp
	c := make([][]int, full) // c[S][j]: the shortest path from 0 through S that ends at j in S
	for s := range c {
		c[s] = make([]int, n)
		for j := range c[s] {
			c[s][j] = inf
		}
	}
	for j := 1; j < n; j++ {
		c[1<<(j-1)][j] = d[0][j]
	}
	for s := 1; s < full; s++ { // subsets in increasing order, so subsets come first
		if bits.OnesCount(uint(s)) < 2 {
			continue
		}
		for j := 1; j < n; j++ {
			if s&(1<<(j-1)) == 0 {
				continue
			}
			r := s &^ (1 << (j - 1)) // S without j
			for i := 1; i < n; i++ {
				if r&(1<<(i-1)) != 0 && c[r][i]+d[i][j] < c[s][j] {
					c[s][j] = c[r][i] + d[i][j]
				}
			}
		}
	}
	// endregion held-karp
	best := inf
	for j := 1; j < n; j++ {
		best = min(best, c[full-1][j]+d[j][0])
	}
	return best
}
