// Package smallgroups builds the 28 groups of order at most 15 as
// multiplication tables, computes their order profiles, and tests two
// small groups for isomorphism by backtracking over images of generators.
//
// A table t has the elements 0, ..., n-1, with 0 the identity, and t[a][b]
// the product ab.
package smallgroups

import (
	"fmt"
	"slices"

	"github.com/tamnd/math3-handbook/examples/A3/cayley"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
	"github.com/tamnd/math3-handbook/examples/A3/products"
	"github.com/tamnd/math3-handbook/examples/A3/subgroups"
)

// Named is a group with its name in the text.
type Named struct {
	Name  string
	Table [][]int
}

// Cyclic returns the table of Z/n.
func Cyclic(n int) [][]int { return products.Cyclic(n) }

// Direct returns the table of the direct product of two groups.
func Direct(a, b [][]int) [][]int { return products.Direct(a, b).Group().Table() }

// Twist returns the table of Z/n ⋊ Z/m, where the generator of Z/m acts on
// Z/n as multiplication by a. It needs a^m = 1 mod n.
func Twist(n, m, a int) [][]int {
	s := &products.Semidirect{N: products.Cyclic(n), H: products.Cyclic(m), Phi: products.Power(n, m, a)}
	if err := s.Check(); err != nil {
		panic(err)
	}
	return s.Group().Table()
}

// Dihedral returns the table of D_n, of order 2n.
func Dihedral(n int) [][]int { return Twist(n, 2, n-1) }

// Quaternion returns the table of Q_8.
func Quaternion() [][]int {
	gens := []subgroups.Q{{Sign: 1, Unit: 'i'}, {Sign: 1, Unit: 'j'}}
	return cayley.Closure(subgroups.Q{Sign: 1, Unit: '1'}, gens, subgroups.QMul, subgroups.Q.Key).Table()
}

// Alternating4 returns the table of A_4.
func Alternating4() [][]int {
	gens := []perm.Perm{perm.MustParse("(1 2)(3 4)", 4), perm.MustParse("(1 2 3)", 4)}
	return cayley.Closure(perm.Identity(4), gens, perm.Mul, perm.Perm.Key).Table()
}

// All returns the 28 groups of order at most 15, by order.
func All() []Named {
	c := Cyclic
	return []Named{
		{"Z/1", c(1)}, {"Z/2", c(2)}, {"Z/3", c(3)},
		{"Z/4", c(4)}, {"Z/2 x Z/2", Direct(c(2), c(2))},
		{"Z/5", c(5)},
		{"Z/6", c(6)}, {"D_3", Dihedral(3)},
		{"Z/7", c(7)},
		{"Z/8", c(8)}, {"Z/4 x Z/2", Direct(c(4), c(2))}, {"Z/2 x Z/2 x Z/2", Direct(Direct(c(2), c(2)), c(2))},
		{"D_4", Dihedral(4)}, {"Q_8", Quaternion()},
		{"Z/9", c(9)}, {"Z/3 x Z/3", Direct(c(3), c(3))},
		{"Z/10", c(10)}, {"D_5", Dihedral(5)},
		{"Z/11", c(11)},
		{"Z/12", c(12)}, {"Z/2 x Z/6", Direct(c(2), c(6))}, {"A_4", Alternating4()},
		{"D_6", Dihedral(6)}, {"Dic_3", Twist(3, 4, 2)},
		{"Z/13", c(13)},
		{"Z/14", c(14)}, {"D_7", Dihedral(7)},
		{"Z/15", c(15)},
	}
}

// ElementOrder returns the order of a in the group with table t.
func ElementOrder(t [][]int, a int) int {
	k, x := 1, a
	for x != 0 {
		x = t[x][a]
		k++
	}
	return k
}

// Profile returns the order profile of the group: Profile(t)[d] is the
// number of elements of order d, for each d that divides the order.
func Profile(t [][]int) map[int]int {
	// region profile
	prof := map[int]int{}
	for a := range t {
		prof[ElementOrder(t, a)]++
	}
	// endregion
	return prof
}

// ProfileString writes a profile as "1:1 2:3 4:4", by increasing order.
func ProfileString(prof map[int]int) string {
	var ds []int
	for d := range prof {
		ds = append(ds, d)
	}
	slices.Sort(ds)
	s := ""
	for i, d := range ds {
		if i > 0 {
			s += " "
		}
		s += fmt.Sprintf("%d:%d", d, prof[d])
	}
	return s
}

// Generators returns a short list of elements that generate the group:
// it adds, while the subgroup is proper, an element of largest order
// outside it.
func Generators(t [][]int) []int {
	var gens []int
	h := []int{0}
	for len(h) < len(t) {
		best := -1
		for a := range t {
			if !slices.Contains(h, a) && (best < 0 || ElementOrder(t, a) > ElementOrder(t, best)) {
				best = a
			}
		}
		gens = append(gens, best)
		h = subgroups.Generated(t, gens)
	}
	return gens
}

// extend tries to extend the images img of the generators gens to an
// isomorphism from the group with table s to the group with table t. It
// walks the group from the identity: the element x g, for a generator g,
// must go to f(x) f(g). It returns the map, or nil when two elements get
// the same image or one element gets two images.
func extend(s, t [][]int, gens, img []int) []int {
	f := make([]int, len(s))
	for i := range f {
		f[i] = -1
	}
	used := make([]bool, len(t))
	f[0], used[0] = 0, true
	queue := []int{0}
	// region extend
	for len(queue) > 0 {
		x := queue[0]
		queue = queue[1:]
		for i, g := range gens {
			y, fy := s[x][g], t[f[x]][img[i]]
			switch {
			case f[y] == fy:
			case f[y] >= 0 || used[fy]:
				return nil
			default:
				f[y], used[fy] = fy, true
				queue = append(queue, y)
			}
		}
	}
	// endregion
	return f
}

// Isomorphism returns an isomorphism from the group with table s to the
// group with table t, as a slice f with f[a] the image of a, or nil when
// the groups are not isomorphic.
func Isomorphism(s, t [][]int) []int {
	if len(s) != len(t) {
		return nil
	}
	gens := Generators(s)
	img := make([]int, len(gens))
	// region search
	var try func(i int) []int
	try = func(i int) []int {
		if i == len(gens) {
			return extend(s, t, gens, img)
		}
		for b := range t {
			if ElementOrder(t, b) == ElementOrder(s, gens[i]) {
				img[i] = b
				if f := try(i + 1); f != nil {
					return f
				}
			}
		}
		return nil
	}
	// endregion
	return try(0)
}

// Center returns the number of elements that commute with every element.
func Center(t [][]int) int { return products.Center(t) }

// Subgroups returns the number of subgroups.
func Subgroups(t [][]int) int { return len(subgroups.All(t)) }
