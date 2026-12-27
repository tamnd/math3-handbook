package bruteforce

// Thing is a thing for the knapsack. The value and the weight are not negative.
type Thing struct {
	Value, Weight int
}

// ByValue returns a set of things of the largest total value whose weight is at most limit, as a list of positions,
// with a table over the values. The number of steps is of the order of n times the sum of the values.
func ByValue(things []Thing, limit int) []int {
	n := len(things)
	sum := 0
	for _, t := range things {
		sum += t.Value
	}
	// region value-table
	least := make([][]int, n+1) // least[i][p]: the least weight of value p from the first i things
	for i := range least {
		least[i] = make([]int, sum+1)
		for p := range least[i] {
			least[i][p] = None
		}
		least[i][0] = 0
	}
	for i, t := range things {
		for p := range least[i] {
			least[i+1][p] = least[i][p]
			if p >= t.Value {
				least[i+1][p] = min(least[i][p], least[i][p-t.Value]+t.Weight)
			}
		}
	}
	best := sum
	for least[n][best] > limit {
		best--
	}
	// endregion value-table
	var S []int
	for i := n - 1; i >= 0; i-- { // walk back through the table
		if least[i+1][best] != least[i][best] {
			S = append([]int{i}, S...)
			best -= things[i].Value
		}
	}
	return S
}

// Rounded returns the values floor(v / K) for K = eps * top / n, where eps = p/q and top is the largest value. The
// computation has integers only: v / K = v * n * q / (p * top).
func Rounded(things []Thing, p, q int) []Thing {
	top := 0
	for _, t := range things {
		top = max(top, t.Value)
	}
	out := append([]Thing(nil), things...)
	if top == 0 {
		return out
	}
	for i, t := range things {
		out[i].Value = t.Value * len(things) * q / (p * top)
	}
	return out
}

// Approximate returns a set of things whose value is at least (1 - p/q) times the largest value.
func Approximate(things []Thing, limit, p, q int) []int {
	var fit []Thing
	var position []int
	for i, t := range things {
		if t.Weight <= limit {
			fit, position = append(fit, t), append(position, i)
		}
	}
	S := ByValue(Rounded(fit, p, q), limit)
	for k, i := range S {
		S[k] = position[i]
	}
	return S
}

// Total returns the value and the weight of the things in S.
func Total(things []Thing, S []int) (value, weight int) {
	for _, i := range S {
		value += things[i].Value
		weight += things[i].Weight
	}
	return value, weight
}

// Greedy takes the things by falling value for each unit of weight as long as they fit, and compares this set with the
// first thing that does not fit. The weights are positive and at most limit.
func Greedy(things []Thing, limit int) []int {
	order := make([]int, 0, len(things))
	for i, t := range things {
		k := len(order)
		for k > 0 && things[order[k-1]].Value*t.Weight < t.Value*things[order[k-1]].Weight {
			k--
		}
		order = append(order[:k], append([]int{i}, order[k:]...)...)
	}
	load, value := 0, 0
	for k, i := range order {
		if load+things[i].Weight > limit {
			if things[i].Value > value {
				return []int{i}
			}
			return order[:k]
		}
		load += things[i].Weight
		value += things[i].Value
	}
	return order
}
