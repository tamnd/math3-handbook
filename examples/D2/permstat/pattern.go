package permstat

// Contains reports whether w contains the pattern p: whether some entries
// w_{i_1}, ..., w_{i_k} with i_1 < ... < i_k are in the same relative order
// as p_1, ..., p_k.
func Contains(w, p []int) bool {
	k := len(p)
	idx := make([]int, 0, k)
	var try func(start int) bool
	try = func(start int) bool {
		if len(idx) == k {
			return true
		}
		for i := start; i < len(w); i++ {
			ok := true // the new entry must compare with the chosen ones as in p
			for t, j := range idx {
				if (w[j] < w[i]) != (p[t] < p[len(idx)]) {
					ok = false
					break
				}
			}
			if ok {
				idx = append(idx, i)
				if try(i + 1) {
					return true
				}
				idx = idx[:len(idx)-1]
			}
		}
		return false
	}
	return try(0)
}

// StackSort passes w once through a stack and returns the output.
func StackSort(w []int) []int {
	var out, stack []int
	// region stacksort
	for _, x := range w {
		for len(stack) > 0 && stack[len(stack)-1] < x { // pop the smaller tops
			out = append(out, stack[len(stack)-1])
			stack = stack[:len(stack)-1]
		}
		stack = append(stack, x)
	}
	for len(stack) > 0 {
		out = append(out, stack[len(stack)-1])
		stack = stack[:len(stack)-1]
	}
	// endregion
	return out
}

// Sorted reports whether w is in increasing order.
func Sorted(w []int) bool {
	for i := 0; i+1 < len(w); i++ {
		if w[i] > w[i+1] {
			return false
		}
	}
	return true
}
