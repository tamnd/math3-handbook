package greedy

import (
	"slices"

	"github.com/tamnd/math3-handbook/examples/D12/unionfind"
)

// MatroidGreedy returns a set of largest weight among the maximal independent sets,
// for the elements 0, ..., len(w)-1 with weights w and an independence test indep.
func MatroidGreedy(w []float64, indep func(set []int) bool) []int {
	order := make([]int, len(w))
	for i := range order {
		order[i] = i
	}
	slices.SortStableFunc(order, func(a, b int) int { // by decreasing weight
		switch {
		case w[a] > w[b]:
			return -1
		case w[a] < w[b]:
			return 1
		}
		return 0
	})
	// region matroid-greedy
	var chosen []int
	for _, x := range order { // the elements by decreasing weight
		if indep(append(slices.Clone(chosen), x)) { // keep x if the set stays independent
			chosen = append(chosen, x)
		}
	}
	// endregion matroid-greedy
	return chosen
}

// Forest reports whether the edges with the given indices form a forest on n vertices,
// the independence test of the graphic matroid.
func Forest(n int, e []unionfind.Edge) func(set []int) bool {
	return func(set []int) bool {
		f := unionfind.New(n, unionfind.Compress)
		for _, i := range set {
			if !f.Union(e[i].U, e[i].V) {
				return false
			}
		}
		return true
	}
}

// GreedyChange pays the amount a with the coins, largest first, and returns the number of coins,
// or -1 when the greedy rule gets stuck. The coins are in increasing order.
func GreedyChange(coins []int, a int) int {
	k := 0
	for i := len(coins) - 1; i >= 0; i-- {
		k += a / coins[i]
		a %= coins[i]
	}
	if a != 0 {
		return -1
	}
	return k
}

// FewestCoins returns the least number of coins that pay a, by the recurrence over all amounts.
func FewestCoins(coins []int, a int) int {
	best := make([]int, a+1)
	for x := 1; x <= a; x++ {
		best[x] = -1
		for _, c := range coins {
			if c <= x && best[x-c] >= 0 && (best[x] < 0 || best[x-c]+1 < best[x]) {
				best[x] = best[x-c] + 1
			}
		}
	}
	return best[a]
}
