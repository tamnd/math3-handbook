package dynprog

// Item has a weight W >= 1 and a value V.
type Item struct{ W, V int }

// Knapsack returns the largest value of a set of items of total weight at most c,
// and the indices of one such set, in O(nc) steps.
func Knapsack(items []Item, c int) (int, []int) {
	n := len(items)
	// region knapsack
	k := make([][]int, n+1) // k[i][w] is the best value of the first i items within weight w
	for i := range k {
		k[i] = make([]int, c+1)
	}
	for i := 1; i <= n; i++ {
		it := items[i-1]
		for w := 0; w <= c; w++ {
			k[i][w] = k[i-1][w] // leave item i out
			if it.W <= w {
				k[i][w] = max(k[i][w], k[i-1][w-it.W]+it.V) // or take it
			}
		}
	}
	// endregion knapsack
	var chosen []int
	for i, w := n, c; i > 0; i-- {
		if k[i][w] != k[i-1][w] {
			chosen = append(chosen, i-1)
			w -= items[i-1].W
		}
	}
	return k[n][c], chosen
}

// SubsetSum reports whether some subset of a sums to t, for positive a, in O(nt) steps.
func SubsetSum(a []int, t int) bool {
	// region subset-sum
	reach := make([]bool, t+1) // reach[s] is true when some subset of the items so far sums to s
	reach[0] = true
	for _, x := range a {
		for s := t; s >= x; s-- { // downwards, so that each item is used once
			reach[s] = reach[s] || reach[s-x]
		}
	}
	// endregion subset-sum
	return reach[t]
}
