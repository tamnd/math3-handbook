package finitetopos

// A finite space has the points 0, ..., n-1, and its open sets are bit
// masks. A section of the constant sheaf of the natural numbers over an open
// set U is a function on U that is constant on each connected component of
// U. Addition is defined by recursion on the second argument, point by
// point: m + 0 = m and m + s(n) = s(m + n).

// Components returns the connected components of the open set U, as bit
// masks. Two points are linked when one lies in each open set that holds
// the other; the components are the classes of the relation that this
// generates.
func Components(n int, opens []int, U int) []int {
	least := make([]int, n) // least[x] is the smallest open set that holds x
	for x := range least {
		least[x] = 1<<n - 1
		for _, V := range opens {
			if V>>x&1 == 1 {
				least[x] &= V
			}
		}
	}
	var out []int
	done := 0
	for x := 0; x < n; x++ {
		if U>>x&1 == 0 || done>>x&1 == 1 {
			continue
		}
		comp := 1 << x
		for grown := true; grown; {
			grown = false
			for y := 0; y < n; y++ {
				if U>>y&1 == 0 || comp>>y&1 == 1 {
					continue
				}
				for z := 0; z < n; z++ {
					if comp>>z&1 == 1 && (least[y]>>z&1 == 1 || least[z]>>y&1 == 1) {
						comp |= 1 << y
						grown = true
						break
					}
				}
			}
		}
		out = append(out, comp)
		done |= comp
	}
	return out
}

// IsSection reports whether the function m, given at each point of U, is
// constant on each component of U.
func IsSection(n int, opens []int, U int, m []int) bool {
	for _, comp := range Components(n, opens, U) {
		first := -1
		for x := 0; x < n; x++ {
			if comp>>x&1 == 0 {
				continue
			}
			if first == -1 {
				first = m[x]
			} else if m[x] != first {
				return false
			}
		}
	}
	return true
}

// region add
// Add returns the section m + n of the constant sheaf, computed at each
// point by the recursion m + 0 = m and m + s(k) = s(m + k).
func Add(m, n []int) []int {
	out := make([]int, len(m))
	for x := range m {
		sum := m[x]
		for k := 0; k < n[x]; k++ {
			sum++ // the successor s
		}
		out[x] = sum
	}
	return out
}

// endregion add
