// Package approx has the programs of Chapter 12 of D14: the approximation scheme for the knapsack
// problem, the vectors and the random planes for MAX-CUT, and a full search for small label cover games.
package approx

import "slices"

// region knapsack

// Best returns a set of items with the largest value among the sets of weight at most capacity.
// The entry least[i][p] is the least weight of a set of the first i items with the value p.
func Best(weights, values []int, capacity int) []int {
	sum := 0
	for _, v := range values {
		sum += v
	}
	least := [][]int{make([]int, sum+1)}
	for p := 1; p <= sum; p++ {
		least[0][p] = capacity + 1 // too heavy
	}
	for i, v := range values {
		row := slices.Clone(least[i])
		for p := v; p <= sum; p++ {
			row[p] = min(row[p], weights[i]+least[i][p-v])
		}
		least = append(least, row)
	}
	p := sum
	for least[len(values)][p] > capacity {
		p--
	}
	var chosen []int
	for i := len(values) - 1; i >= 0; i-- {
		if least[i+1][p] != least[i][p] {
			chosen = append(chosen, i)
			p -= values[i]
		}
	}
	return chosen
}

// endregion knapsack

// region scheme

// Scheme returns a set of items of weight at most capacity. Its value is at least 1 - a/b times the
// largest value. The value v of an item becomes the integer part of v/scale for scale = (a/b)*top/n.
func Scheme(weights, values []int, capacity, a, b int) []int {
	var items, light, small []int // the items that fit, with weights and rounded values
	top := 0
	for i, w := range weights {
		if w <= capacity {
			items, light = append(items, i), append(light, w)
			top = max(top, values[i])
		}
	}
	if top == 0 {
		return nil
	}
	for _, i := range items {
		small = append(small, values[i]*b*len(items)/(a*top))
	}
	chosen := Best(light, small, capacity)
	for j, k := range chosen {
		chosen[j] = items[k]
	}
	return chosen
}

// endregion scheme
