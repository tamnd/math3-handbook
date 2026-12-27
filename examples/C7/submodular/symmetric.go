package submodular

// PairOrder is the order of Queyranne that starts with the given groups: the next group g has the smallest value of
// f(W + g) - f(g), where W is the union of the groups before it.
func PairOrder(f Function, groups [][]int) (order []int) {
	W, used := make([]bool, f.N), make([]bool, len(groups))
	for i := range groups {
		best, key := -1, 0
		for g, group := range groups {
			if used[g] {
				continue
			}
			with := append([]bool(nil), W...)
			for _, e := range group {
				with[e] = true
			}
			if k := f.Value(with) - f.Value(Set(f.N, group...)); best < 0 || k < key {
				best, key = g, k
			}
			if i == 0 {
				break
			}
		}
		used[best] = true
		order = append(order, best)
		for _, e := range groups[best] {
			W[e] = true
		}
	}
	return order
}

// SmallestProper finds a smallest value of a symmetric submodular f at a set that is not empty and not all of E.
func SmallestProper(f Function) (value int, best []int) {
	groups := make([][]int, f.N)
	for e := range groups {
		groups[e] = []int{e}
	}
	for len(groups) > 1 {
		order := PairOrder(f, groups)
		p, q := order[len(order)-2], order[len(order)-1]
		if v := f.Value(Set(f.N, groups[q]...)); best == nil || v < value {
			value, best = v, append([]int(nil), groups[q]...)
		}
		groups[p] = append(append([]int(nil), groups[p]...), groups[q]...)
		groups[q] = groups[len(groups)-1]
		groups = groups[:len(groups)-1]
	}
	return value, best
}
