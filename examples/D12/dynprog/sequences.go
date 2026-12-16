package dynprog

// LIS returns the length of a longest increasing subsequence of a, in O(n^2) steps.
func LIS(a []int) int {
	best := 0
	// region lis
	l := make([]int, len(a)) // l[j] is the longest increasing subsequence that ends at a[j]
	for j := range a {
		l[j] = 1
		for i := 0; i < j; i++ {
			if a[i] < a[j] {
				l[j] = max(l[j], l[i]+1)
			}
		}
		best = max(best, l[j])
	}
	// endregion lis
	return best
}

// LCS returns a longest common subsequence of x and y.
func LCS(x, y string) string {
	m, n := len(x), len(y)
	// region lcs
	c := make([][]int, m+1) // c[i][j] is the length for the prefixes x[:i] and y[:j]
	for i := range c {
		c[i] = make([]int, n+1)
	}
	for i := 1; i <= m; i++ {
		for j := 1; j <= n; j++ {
			if x[i-1] == y[j-1] {
				c[i][j] = c[i-1][j-1] + 1
			} else {
				c[i][j] = max(c[i-1][j], c[i][j-1])
			}
		}
	}
	// endregion lcs
	out := make([]byte, c[m][n])
	for i, j, k := m, n, c[m][n]; k > 0; { // the path back from the corner
		switch {
		case x[i-1] == y[j-1]:
			k--
			out[k] = x[i-1]
			i, j = i-1, j-1
		case c[i-1][j] >= c[i][j-1]:
			i--
		default:
			j--
		}
	}
	return string(out)
}

// EditDistance returns the least number of insertions, deletions and substitutions
// of one letter that turn x into y.
func EditDistance(x, y string) int {
	m, n := len(x), len(y)
	// region edit-distance
	d := make([][]int, m+1) // d[i][j] is the distance of x[:i] and y[:j]
	for i := range d {
		d[i] = make([]int, n+1)
		d[i][0] = i
	}
	for j := 0; j <= n; j++ {
		d[0][j] = j
	}
	for i := 1; i <= m; i++ {
		for j := 1; j <= n; j++ {
			sub := 1
			if x[i-1] == y[j-1] {
				sub = 0
			}
			d[i][j] = min(d[i-1][j]+1, d[i][j-1]+1, d[i-1][j-1]+sub)
		}
	}
	// endregion edit-distance
	return d[m][n]
}

// EditDistanceTwoRows computes the edit distance with two rows of the table, in O(n) space.
func EditDistanceTwoRows(x, y string) int {
	n := len(y)
	prev, cur := make([]int, n+1), make([]int, n+1)
	for j := range prev {
		prev[j] = j
	}
	for i := 1; i <= len(x); i++ {
		cur[0] = i
		for j := 1; j <= n; j++ {
			sub := 1
			if x[i-1] == y[j-1] {
				sub = 0
			}
			cur[j] = min(prev[j]+1, cur[j-1]+1, prev[j-1]+sub)
		}
		prev, cur = cur, prev
	}
	return prev[n]
}
