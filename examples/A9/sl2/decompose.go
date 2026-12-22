package sl2

// This file serves A9, Chapter 2, Sections 2.4 and 2.6: the summands of a module from its weights.

// Weights returns the multiplicity of each weight of a module whose matrix h is diagonal with integer entries.
func Weights(v Module) map[int]int {
	w := map[int]int{}
	for i := range v.H {
		w[int(v.H[i][i].Num().Int64())]++
	}
	return w
}

// Summands returns the number of summands V(m) for each m, from the multiplicity of each weight. It returns
// false when the multiplicities do not belong to a module of finite dimension.
func Summands(mult map[int]int) (map[int]int, bool) {
	left, top := map[int]int{}, 0
	for w, n := range mult {
		left[w] = n
		top = max(top, w, -w)
	}
	out := map[int]int{}
	// region decompose
	for m := top; m >= 0; m-- {
		n := left[m] // the number of summands V(m)
		if n < 0 {
			return nil, false
		}
		if n > 0 {
			out[m] = n
		}
		for w := m; w >= -m; w -= 2 {
			left[w] -= n // take off n strings
		}
	}
	// endregion
	for _, n := range left {
		if n != 0 {
			return nil, false
		}
	}
	return out, true
}

// Boxes returns, for s = 0, ..., ab, the number of partitions of s with at most a parts, each at most b.
func Boxes(a, b int) []int {
	counts := make([]int, a*b+1)
	var walk func(parts, bound, size int)
	walk = func(parts, bound, size int) {
		if parts == 0 {
			counts[size]++
			return
		}
		for p := 0; p <= bound; p++ {
			walk(parts-1, p, size+p)
		}
	}
	walk(a, b, 0)
	return counts
}
