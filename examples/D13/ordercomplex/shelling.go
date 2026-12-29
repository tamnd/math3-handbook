package ordercomplex

import "math/bits"

// Pure reports whether all facets of c have the same size.
func Pure(c Complex) bool {
	fs := Facets(c)
	for _, f := range fs {
		if bits.OnesCount64(f) != bits.OnesCount64(fs[0]) {
			return false
		}
	}
	return true
}

// region shelling
// IsShelling reports whether the order fs of the facets of a pure complex is a shelling: for all i < j there is an
// l < j such that F_l and F_j share all but one vertex of F_j, and F_l meets F_j in a superset of F_i meets F_j.
func IsShelling(fs []uint64) bool {
	for j := range fs {
		for i := range j {
			ok := false
			for l := range j {
				m := fs[l] & fs[j]
				if bits.OnesCount64(m) == bits.OnesCount64(fs[j])-1 && fs[i]&fs[j]&^m == 0 {
					ok = true
					break
				}
			}
			if !ok {
				return false
			}
		}
	}
	return true
}

// Restriction returns the vertices v of F_j such that F_j without v lies in an earlier facet.
func Restriction(fs []uint64, j int) uint64 {
	var r uint64
	for v := range 64 {
		if fs[j]>>uint(v)&1 == 0 {
			continue
		}
		g := fs[j] &^ (1 << uint(v))
		for l := range j {
			if g&^fs[l] == 0 {
				r |= 1 << uint(v)
				break
			}
		}
	}
	return r
}

// Closing counts the facets F_j whose restriction is all of F_j. For the complex whose only face is the empty
// set, its one facet is closing.
func Closing(fs []uint64) int {
	n := 0
	for j := range fs {
		if Restriction(fs, j) == fs[j] {
			n++
		}
	}
	return n
}

// endregion

// FindShelling searches for a shelling of the pure complex c by trying the facets in all orders, with the test of
// IsShelling at each step. It returns the shelling and true, or nil and false.
func FindShelling(c Complex) ([]uint64, bool) {
	fs := Facets(c)
	used := make([]bool, len(fs))
	var order []uint64
	var walk func() bool
	walk = func() bool {
		if len(order) == len(fs) {
			return true
		}
		for k, f := range fs {
			if used[k] {
				continue
			}
			order = append(order, f)
			if IsShelling(order) {
				used[k] = true
				if walk() {
					return true
				}
				used[k] = false
			}
			order = order[:len(order)-1]
		}
		return false
	}
	if walk() {
		return order, true
	}
	return nil, false
}
