package submodular

import "slices"

// region corner

// Corner gives each element of the order its extra value: the greedy vector of f.
func Corner(f Function, order []int) []int {
	in, x := make([]bool, f.N), make([]int, f.N)
	before := f.Value(in)
	for _, e := range order {
		in[e] = true
		after := f.Value(in)
		x[e], before = after-before, after
	}
	return x
}

// endregion corner

// Falling returns the elements with the largest weight first. Elements with equal weights keep their order.
func Falling(w []int) []int {
	order := make([]int, len(w))
	for e := range order {
		order[e] = e
	}
	slices.SortStableFunc(order, func(a, b int) int { return w[b] - w[a] })
	return order
}

// Extension is the value of the Lovász extension of f at w. The value of f at the empty set must be 0.
func Extension(f Function, w []int) int {
	return dot(w, Corner(f, Falling(w)))
}

func dot(w, x []int) (sum int) {
	for e := range w {
		sum += w[e] * x[e]
	}
	return sum
}

// InBase says if x is in the base polytope of f, by a test of all sets.
func InBase(f Function, x []int) bool {
	all := subset(f.N, 1<<f.N-1)
	for k, value := range Table(f) {
		if sum(x, subset(f.N, k)) > value {
			return false
		}
	}
	return sum(x, all) == f.Value(all)
}

func sum(x []int, in []bool) (total int) {
	for e, yes := range in {
		if yes {
			total += x[e]
		}
	}
	return total
}

// Orders visits all orders of 0, ..., n-1. The slice changes after each visit.
func Orders(n int, visit func(order []int)) {
	order := make([]int, n)
	for e := range order {
		order[e] = e
	}
	var fix func(i int)
	fix = func(i int) {
		if i == n {
			visit(order)
			return
		}
		for j := i; j < n; j++ {
			order[i], order[j] = order[j], order[i]
			fix(i + 1)
			order[i], order[j] = order[j], order[i]
		}
	}
	fix(0)
}
