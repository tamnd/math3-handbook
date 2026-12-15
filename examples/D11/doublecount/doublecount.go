// Package doublecount holds the programs of D11, Chapter 6: the incidence matrix of a set system, read by rows
// and by columns, and the count of the pairs of points that lie together in a set. A set system is a list of
// sets of points 0, 1, ..., n-1. The text quotes the part between the line "// region pairs" and the line
// "// endregion".
package doublecount

// Matrix is the incidence matrix of the sets on the points 0, ..., n-1: row r has a 1 in column p when the
// point p lies in the set r.
func Matrix(n int, sets [][]int) [][]int {
	m := make([][]int, len(sets))
	for r, s := range sets {
		m[r] = make([]int, n)
		for _, p := range s {
			m[r][p] = 1
		}
	}
	return m
}

// Sums returns the row sums and the column sums of a 0-1 matrix with n columns.
func Sums(m [][]int, n int) (rows, cols []int) {
	rows = make([]int, len(m))
	cols = make([]int, n)
	for r, row := range m {
		for p, x := range row {
			rows[r] += x
			cols[p] += x
		}
	}
	return rows, cols
}

// Pairs counts the triples (p, q, r) with p < q and both points in the set r, in two ways: by the sets, as the
// sum of C(|S|, 2), and by the pairs of points, as the number of sets that hold both. It also returns the least
// and the largest number of sets that hold a pair.
func Pairs(n int, sets [][]int) (bySets, byPairs, least, most int) {
	m := Matrix(n, sets)
	// region pairs
	for _, s := range sets {
		k := len(s)
		bySets += k * (k - 1) / 2
	}
	least, most = len(sets), 0
	for p := 0; p < n; p++ {
		for q := p + 1; q < n; q++ {
			both := 0
			for r := range sets {
				both += m[r][p] * m[r][q]
			}
			byPairs += both
			least, most = min(least, both), max(most, both)
		}
	}
	// endregion
	return bySets, byPairs, least, most
}

// Agreement returns, for a table of ratings with a row for each judge and a column for each contestant, the
// largest number of contestants on which two judges agree.
func Agreement(t [][]bool) int {
	k := 0
	for i := range t {
		for j := i + 1; j < len(t); j++ {
			same := 0
			for c := range t[i] {
				if t[i][c] == t[j][c] {
					same++
				}
			}
			k = max(k, same)
		}
	}
	return k
}
