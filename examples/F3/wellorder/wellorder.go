// Package wellorder checks finite well-orders and compares two of them, for F3, Chapter 3.
//
// A relation lives on the set {0, 1, ..., N-1}. Check follows the definition of a well-order: it takes the least
// element of what is left, again and again. Compare follows the proof of the comparison theorem: it matches the two
// orders from the bottom until one of them runs out.
package wellorder

// A Relation on {0, 1, ..., N-1}: Less[x][y] says that x comes before y.
type Relation struct {
	N    int
	Less [][]bool
}

// New is the empty relation on {0, 1, ..., n-1}.
func New(n int) Relation {
	r := Relation{N: n, Less: make([][]bool, n)}
	for i := range r.Less {
		r.Less[i] = make([]bool, n)
	}
	return r
}

// FromList is the order in which the elements are listed: list[0] < list[1] < ... . The list must name each of
// 0, 1, ..., len(list)-1 once.
func FromList(list []int) Relation {
	r := New(len(list))
	for i := range list {
		for j := i + 1; j < len(list); j++ {
			r.Less[list[i]][list[j]] = true
		}
	}
	return r
}

// least is the element of rest that comes before every other element of rest, and false if there is none.
func (r Relation) least(rest []int) (int, bool) {
	for _, x := range rest {
		ok := !r.Less[x][x]
		for _, y := range rest {
			if y != x && (!r.Less[x][y] || r.Less[y][x]) {
				ok = false
				break
			}
		}
		if ok {
			return x, true
		}
	}
	return 0, false
}

// Check decides whether r is a well-order. If it is, it returns the elements in increasing order: the position of
// an element in the list is the order type of the initial segment below it.
func Check(r Relation) ([]int, bool) {
	// region check
	rest := make([]int, r.N)
	for i := range rest {
		rest[i] = i
	}
	var list []int
	for len(rest) > 0 {
		x, ok := r.least(rest)
		if !ok {
			return nil, false // this nonempty set has no least element
		}
		list = append(list, x)
		next := rest[:0]
		for _, y := range rest {
			if y != x {
				next = append(next, y)
			}
		}
		rest = next
	}
	// endregion
	return list, true
}

// Compare matches two well-orders from the bottom. It returns the matching f as a map from elements of a to
// elements of b, and the case: 0 if a and b are isomorphic, -1 if a is isomorphic to a proper initial segment of b,
// and +1 if b is isomorphic to a proper initial segment of a (then f is the inverse of that isomorphism). The
// second result is false if a or b is not a well-order.
func Compare(a, b Relation) (map[int]int, int, bool) {
	la, okA := Check(a)
	lb, okB := Check(b)
	if !okA || !okB {
		return nil, 0, false
	}
	// region compare
	f := map[int]int{}
	i := 0
	for i < len(la) && i < len(lb) {
		f[la[i]] = lb[i] // the least element not yet matched goes to the least element not yet used
		i++
	}
	switch {
	case i == len(la) && i == len(lb):
		return f, 0, true
	case i == len(la):
		return f, -1, true // a runs out first: f maps a onto the segment of b below lb[i]
	default:
		return f, +1, true // b runs out first
	}
	// endregion
}
