package easton

// Allowed reports whether 2^aleph_0, 2^aleph_1, ... can have the given indices: they do not decrease, and the
// cofinality of the value for aleph_n is greater than aleph_n.
func Allowed(list []Index) bool {
	for n, v := range list {
		if n > 0 && v.Less(list[n-1]) || v.Cof().Cmp(Ix(n)) <= 0 {
			return false
		}
	}
	return true
}

// Lists goes through all lists of length k with entries from 1 to m, and counts the allowed ones.
func Lists(k, m int) int {
	list := make([]Index, k)
	count := 0
	var fill func(i int)
	fill = func(i int) {
		if i == k {
			if Allowed(list) {
				count++
			}
			return
		}
		for v := 1; v <= m; v++ {
			list[i] = Ix(v)
			fill(i + 1)
		}
	}
	fill(0)
	return count
}

// Rows counts the same lists by addition. Entry v of row n is the number of the allowed lists of length n+1 that end
// with v.
func Rows(k, m int) [][]int {
	// region rows
	rows := make([][]int, k)
	for n := range rows {
		rows[n] = make([]int, m+1)
		sum := 0
		for v := 1; v <= m; v++ {
			if n == 0 {
				rows[n][v] = 1
				continue
			}
			sum += rows[n-1][v]
			if v > n {
				rows[n][v] = sum
			}
		}
	}
	// endregion
	return rows
}
