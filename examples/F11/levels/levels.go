// Package levels has the program of F11 Chapter 5. It stores a finite groupoid as a list of components, each with
// a number of objects and the Cayley table of its loop group, finds the level of the groupoid by the rule of Section
// 5.5, and forms the product of two groupoids. A finite model shows examples. It proves no theorem of type theory.
package levels

// Component is a connected component of a finite groupoid: Objects objects, all isomorphic, with the loop group at
// one of them given by its Cayley table. The elements of the group are 0 to len(Group)-1, and 0 is the unit.
type Component struct {
	Objects int
	Group   [][]int
}

// Groupoid is a finite groupoid, given by its components.
type Groupoid []Component

// region level
// Level returns the level of the groupoid: -2 if it has one component and
// all loop groups are trivial, -1 if it has no object, 0 if all loop groups
// are trivial and there are at least two components, and 1 otherwise.
func (g Groupoid) Level() int {
	if len(g) == 0 {
		return -1
	}
	for _, c := range g {
		if len(c.Group) > 1 {
			return 1
		}
	}
	if len(g) == 1 {
		return -2
	}
	return 0
}

// endregion

// Cyclic returns the Cayley table of the cyclic group of order n, with addition modulo n.
func Cyclic(n int) [][]int {
	t := make([][]int, n)
	for a := range n {
		t[a] = make([]int, n)
		for b := range n {
			t[a][b] = (a + b) % n
		}
	}
	return t
}

// ProductGroup returns the Cayley table of the product of two groups. The pair (a, b) is the element a*len(h)+b.
func ProductGroup(g, h [][]int) [][]int {
	m := len(h)
	t := make([][]int, len(g)*m)
	for a := range g {
		for b := range h {
			row := make([]int, len(g)*m)
			for c := range g {
				for d := range h {
					row[c*m+d] = g[a][c]*m + h[b][d]
				}
			}
			t[a*m+b] = row
		}
	}
	return t
}

// Product returns the product groupoid. Its components are the pairs of components, with the product of the
// numbers of objects and the product of the loop groups.
func Product(g, h Groupoid) Groupoid {
	p := Groupoid{}
	for _, c := range g {
		for _, d := range h {
			p = append(p, Component{c.Objects * d.Objects, ProductGroup(c.Group, d.Group)})
		}
	}
	return p
}

// IsGroup reports whether the table is a group with unit 0: closed, associative, with 0 as unit and with inverses.
func IsGroup(t [][]int) bool {
	n := len(t)
	if n == 0 {
		return false
	}
	for a := range n {
		if len(t[a]) != n || t[0][a] != a || t[a][0] != a {
			return false
		}
		inverse := false
		for b := range n {
			if t[a][b] < 0 || t[a][b] >= n {
				return false
			}
			if t[a][b] == 0 {
				inverse = true
			}
		}
		if !inverse {
			return false
		}
	}
	for a := range n {
		for b := range n {
			for c := range n {
				if t[t[a][b]][c] != t[a][t[b][c]] {
					return false
				}
			}
		}
	}
	return true
}
