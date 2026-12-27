package submodular

import "slices"

// region choose

// Choose takes k times an element with the largest extra value. It returns the elements and the value after each step.
func Choose(f Function, k int) (chosen, values []int) {
	in, value := make([]bool, f.N), 0
	for range min(k, f.N) {
		best, top := -1, 0
		for e := range f.N {
			if in[e] {
				continue
			}
			in[e] = true
			if v := f.Value(in); best < 0 || v > top {
				best, top = e, v
			}
			in[e] = false
		}
		in[best], value = true, top
		chosen, values = append(chosen, best), append(values, value)
	}
	return chosen, values
}

// endregion choose

// Largest finds by a complete search the largest value of f at a set with k elements, and the first such set.
func Largest(f Function, k int) (best []int, value int) {
	chosen := make([]int, 0, k)
	in := make([]bool, f.N)
	var extend func(from int)
	extend = func(from int) {
		if len(chosen) == k {
			if v := f.Value(in); best == nil || v > value {
				best, value = slices.Clone(chosen), v
			}
			return
		}
		for e := from; e < f.N; e++ {
			in[e], chosen = true, append(chosen, e)
			extend(e + 1)
			in[e], chosen = false, chosen[:len(chosen)-1]
		}
	}
	extend(0)
	return best, value
}

// ChooseWithCosts adds, as long as a cost fits into the budget, an element with the largest quotient of extra value and
// cost, and drops the elements that do not fit. It returns the better one of this set and the best single element.
func ChooseWithCosts(f Function, cost []int, budget int) (chosen []int, value int) {
	in, left, open := make([]bool, f.N), budget, []int{}
	single := -1
	top := 0
	for e, c := range cost {
		if c > budget {
			continue
		}
		open = append(open, e)
		if v := f.Value(Set(f.N, e)); single < 0 || v > top {
			single, top = e, v
		}
	}
	for len(open) > 0 {
		best, gain := 0, -1
		for i, e := range open {
			in[e] = true
			g := f.Value(in) - value
			in[e] = false
			if gain < 0 || g*cost[open[best]] > gain*cost[e] {
				best, gain = i, g
			}
		}
		e := open[best]
		open = slices.Delete(open, best, best+1)
		if cost[e] <= left {
			in[e], left, value = true, left-cost[e], value+gain
			chosen = append(chosen, e)
		}
	}
	if top > value {
		return []int{single}, top
	}
	return chosen, value
}
