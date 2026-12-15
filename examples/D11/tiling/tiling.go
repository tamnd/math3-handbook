// Package tiling holds the program of D11, Chapter 8: the number of domino tilings of an m by n board, counted
// column by column. The text quotes the region named count, in the function Count.
package tiling

// Count is the number of tilings of a board of m rows and n columns by dominoes.
//
// The board is filled one column at a time. A profile is a set of rows, stored as the bits of an integer: the
// cells of the next column that are already covered by horizontal dominoes that stick out of the column before.
// ways[p] is the number of ways to fill the columns so far that leave the profile p.
func Count(m, n int) int64 {
	if m <= 0 || n < 0 {
		return 0
	}
	// region count
	ways := make([]int64, 1<<m)
	ways[0] = 1
	for col := 0; col < n; col++ {
		next := make([]int64, 1<<m)
		for p, w := range ways {
			if w == 0 {
				continue
			}
			for _, q := range Fill(m, p) {
				next[q] += w // fill this column from p, leaving q
			}
		}
		ways = next
	}
	return ways[0]
	// endregion
}

// Fill lists the profiles q that a column of height m can leave when the profile p comes in. Each free cell of
// the column takes either a horizontal domino, which covers the same row of the next column and so puts the row
// into q, or a vertical domino together with the free cell below it.
func Fill(m, p int) []int {
	var out []int
	var rec func(row, q int)
	rec = func(row, q int) {
		switch {
		case row == m:
			out = append(out, q)
		case p>>row&1 == 1: // covered from the left
			rec(row+1, q)
		default:
			rec(row+1, q|1<<row) // a horizontal domino
			if row+1 < m && p>>(row+1)&1 == 0 {
				rec(row+2, q) // a vertical domino
			}
		}
	}
	rec(0, 0)
	return out
}
