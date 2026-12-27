package integer

import (
	"math/big"
	"slices"
)

// SmallestCovers returns all sets of things whose weight is larger than the limit, while each proper subset fits.
func SmallestCovers(weight []int, limit int) (covers [][]int) {
	for s := uint(1); s < 1<<len(weight); s++ {
		C, total := members(s), 0
		for _, j := range C {
			total += weight[j]
		}
		if total <= limit {
			continue
		}
		smallest := true
		for _, j := range C {
			smallest = smallest && total-weight[j] <= limit
		}
		if smallest {
			covers = append(covers, C)
		}
	}
	return covers
}

// ViolatedCover looks for a cover C with x(C) > |C| − 1, that is, with a sum of 1 − x_j over C below 1. The point x has
// entries from 0 to 1. It returns a smallest cover, or nil if there is no violated cover inequality.
func ViolatedCover(weight []int, limit int, x []*big.Rat) []int {
	// region violated-cover
	least := make([]*big.Rat, limit+2) // least[w]: the smallest sum of 1 − x_j over a set of weight w or more
	set := make([][]int, limit+2)
	least[0] = new(big.Rat)
	for j, a := range weight {
		gap := new(big.Rat).Sub(big.NewRat(1, 1), x[j])
		for w := limit + 1; w > 0; w-- {
			from := max(0, w-a)
			if a == 0 || least[from] == nil {
				continue
			}
			if s := new(big.Rat).Add(least[from], gap); least[w] == nil || s.Cmp(least[w]) < 0 {
				least[w], set[w] = s, append(slices.Clone(set[from]), j)
			}
		}
	}
	if s := least[limit+1]; s == nil || s.Cmp(big.NewRat(1, 1)) >= 0 {
		return nil // each cover inequality holds
	}
	// endregion
	C, total := set[limit+1], 0
	for _, j := range C {
		total += weight[j]
	}
	for i := 0; i < len(C); { // drop things while the rest is a cover
		if total-weight[C[i]] > limit {
			total -= weight[C[i]]
			C = slices.Delete(C, i, i+1)
		} else {
			i++
		}
	}
	return C
}

// Lift returns the coefficients of an inequality with the right side |C| − 1 for the knapsack. They are 1 on the
// smallest cover C, and the other things get their coefficients one after the other, in the given order.
func Lift(weight []int, limit int, C, order []int) []int {
	alpha := make([]int, len(weight))
	for _, j := range C {
		alpha[j] = 1
	}
	// region lift
	for _, j := range order {
		if limit < weight[j] {
			alpha[j] = len(C) - 1 // the thing j never fits, and each coefficient is allowed
			continue
		}
		best := make([]int, limit-weight[j]+1) // best[w]: the largest left side with weight at most w
		for i, a := range weight {
			for w := len(best) - 1; w >= a && alpha[i] > 0; w-- {
				best[w] = max(best[w], best[w-a]+alpha[i])
			}
		}
		alpha[j] = len(C) - 1 - best[len(best)-1]
	}
	return alpha
	// endregion
}
