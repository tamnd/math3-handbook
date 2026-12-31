// Package groupoids has the programs of F11 Chapter 2. It builds finite groupoids in sets: the action groupoid of a
// group of permutations that acts on a finite set, with its components and its loop groups. It also searches all
// pairs of operations with units on a small set for the interchange law of the Eckmann-Hilton argument.
//
// A finite model shows examples. It proves no theorem of type theory.
package groupoids

import (
	"math/big"
	"sort"
)

// Perm is a permutation of {0, ..., n-1}: p[i] is the image of i.
type Perm []int

// Compose returns the permutation "first p, then q", which sends i to q[p[i]]. This is the order of the
// concatenation of paths, the opposite of the order of composition of functions.
func Compose(p, q Perm) Perm {
	r := make(Perm, len(p))
	for i := range p {
		r[i] = q[p[i]]
	}
	return r
}

// Inverse returns the inverse permutation of p.
func Inverse(p Perm) Perm {
	r := make(Perm, len(p))
	for i, v := range p {
		r[v] = i
	}
	return r
}

// Identity returns the identity permutation of {0, ..., n-1}.
func Identity(n int) Perm {
	r := make(Perm, n)
	for i := range r {
		r[i] = i
	}
	return r
}

// Equal reports whether p and q are the same permutation.
func Equal(p, q Perm) bool {
	if len(p) != len(q) {
		return false
	}
	for i := range p {
		if p[i] != q[i] {
			return false
		}
	}
	return true
}

// Symmetric returns the n! permutations of {0, ..., n-1} in lexicographic order. The identity comes first.
func Symmetric(n int) []Perm {
	var out []Perm
	var build func(prefix Perm, used []bool)
	build = func(prefix Perm, used []bool) {
		if len(prefix) == n {
			out = append(out, append(Perm(nil), prefix...))
			return
		}
		for v := 0; v < n; v++ {
			if !used[v] {
				used[v] = true
				build(append(prefix, v), used)
				used[v] = false
			}
		}
	}
	build(Perm{}, make([]bool, n))
	return out
}

// Action is a finite group of permutations that acts on the points 0, ..., Points-1 by Act. The action is a left
// action for Compose: Act(Compose(g, h), x) = Act(h, Act(g, x)).
type Action struct {
	Group  []Perm
	Points int
	Act    func(g Perm, x int) int
}

// region groupoid
// Arrows returns the arrows from x to y of the action groupoid: the elements g of the group with g·x = y.
func (a Action) Arrows(x, y int) []Perm {
	var out []Perm
	for _, g := range a.Group {
		if a.Act(g, x) == y {
			out = append(out, g)
		}
	}
	return out
}

// LoopGroup returns the loop group at x: the arrows from x to x, which form the stabilizer of x.
func (a Action) LoopGroup(x int) []Perm {
	return a.Arrows(x, x)
}

// endregion

// Components returns the components of the action groupoid: two points lie in one component when there is an arrow
// from one to the other. Each component is sorted, and the components are sorted by their least point.
func (a Action) Components() [][]int {
	seen := make([]bool, a.Points)
	var out [][]int
	for x := 0; x < a.Points; x++ {
		if seen[x] {
			continue
		}
		var comp []int
		for y := 0; y < a.Points; y++ {
			if len(a.Arrows(x, y)) > 0 {
				comp = append(comp, y)
				seen[y] = true
			}
		}
		out = append(out, comp)
	}
	return out
}

// MassSum returns the sum, over the components, of 1/|G_x| for one point x of each component.
func (a Action) MassSum() *big.Rat {
	s := new(big.Rat)
	for _, comp := range a.Components() {
		s.Add(s, big.NewRat(1, int64(len(a.LoopGroup(comp[0])))))
	}
	return s
}

// LoopOrders returns the size of each component and the order of its loop group, sorted by the size.
func (a Action) LoopOrders() [][2]int {
	var out [][2]int
	for _, comp := range a.Components() {
		out = append(out, [2]int{len(comp), len(a.LoopGroup(comp[0]))})
	}
	sort.Slice(out, func(i, j int) bool { return out[i][0] < out[j][0] })
	return out
}

// OnPoints returns the action of the symmetric group S_n on the n points by g·x = g[x].
func OnPoints(n int) Action {
	return Action{Group: Symmetric(n), Points: n, Act: func(g Perm, x int) int { return g[x] }}
}

// Conjugation returns the action of S_n on itself by conjugation. The point i stands for the permutation
// Symmetric(n)[i], and g sends x to "first g^{-1}, then x, then g", which is g x g^{-1} as functions.
func Conjugation(n int) Action {
	elems := Symmetric(n)
	index := func(p Perm) int {
		for i, q := range elems {
			if Equal(p, q) {
				return i
			}
		}
		panic("not a permutation of the right size")
	}
	act := func(g Perm, x int) int {
		return index(Compose(Compose(Inverse(g), elems[x]), g))
	}
	return Action{Group: elems, Points: len(elems), Act: act}
}

// Laws reports whether the arrows of the action groupoid satisfy the groupoid laws on the nose: the identity is a
// unit on both sides, each arrow has its inverse as an arrow back, and the composition is associative.
func (a Action) Laws() bool {
	n := len(a.Group[0])
	e := Identity(n)
	for x := 0; x < a.Points; x++ {
		if a.Act(e, x) != x {
			return false
		}
		for _, g := range a.Group {
			y := a.Act(g, x)
			if a.Act(Inverse(g), y) != x || !Equal(Compose(g, Inverse(g)), e) {
				return false
			}
			for _, h := range a.Group {
				if a.Act(Compose(g, h), x) != a.Act(h, y) {
					return false
				}
				for _, k := range a.Group {
					if !Equal(Compose(Compose(g, h), k), Compose(g, Compose(h, k))) {
						return false
					}
				}
			}
		}
	}
	return true
}

// Op is a binary operation on {0, ..., n-1}, given by its table: op[a][b] is the product of a and b.
type Op [][]int

// Unit returns the two-sided unit of op, if it has one.
func (op Op) Unit() (int, bool) {
	for e := range op {
		ok := true
		for a := range op {
			if op[e][a] != a || op[a][e] != a {
				ok = false
				break
			}
		}
		if ok {
			return e, true
		}
	}
	return 0, false
}

// UnitalOps returns all operations on {0, ..., n-1} with a two-sided unit. For each choice of the unit e, the row
// and the column of e are fixed, and the other (n-1)^2 entries are free, so there are n * n^((n-1)^2) of them.
func UnitalOps(n int) []Op {
	var out []Op
	for e := 0; e < n; e++ {
		var free [][2]int
		for a := 0; a < n; a++ {
			for b := 0; b < n; b++ {
				if a != e && b != e {
					free = append(free, [2]int{a, b})
				}
			}
		}
		vals := make([]int, len(free))
		for {
			op := make(Op, n)
			for a := range op {
				op[a] = make([]int, n)
				for b := range op[a] {
					switch {
					case a == e:
						op[a][b] = b
					case b == e:
						op[a][b] = a
					}
				}
			}
			for i, ab := range free {
				op[ab[0]][ab[1]] = vals[i]
			}
			out = append(out, op)
			i := 0
			for i < len(vals) && vals[i] == n-1 {
				vals[i] = 0
				i++
			}
			if i == len(vals) {
				break
			}
			vals[i]++
		}
	}
	return out
}

// region interchange
// Interchange reports whether (a ∘ b) ∗ (c ∘ d) = (a ∗ c) ∘ (b ∗ d) for all a, b, c, d, with ∗ = star and
// ∘ = circ. The units of the two operations may differ.
func Interchange(star, circ Op) bool {
	n := len(star)
	for a := 0; a < n; a++ {
		for b := 0; b < n; b++ {
			for c := 0; c < n; c++ {
				for d := 0; d < n; d++ {
					if star[circ[a][b]][circ[c][d]] != circ[star[a][c]][star[b][d]] {
						return false
					}
				}
			}
		}
	}
	return true
}

// InterchangePairs returns all pairs (star, circ) of operations with units on {0, ..., n-1} that satisfy the
// interchange law.
func InterchangePairs(n int) [][2]Op {
	ops := UnitalOps(n)
	var out [][2]Op
	for _, star := range ops {
		for _, circ := range ops {
			if Interchange(star, circ) {
				out = append(out, [2]Op{star, circ})
			}
		}
	}
	return out
}

// endregion

// SameOp reports whether two operations have the same table.
func SameOp(p, q Op) bool {
	for a := range p {
		for b := range p {
			if p[a][b] != q[a][b] {
				return false
			}
		}
	}
	return true
}

// Commutative reports whether op[a][b] = op[b][a] for all a and b.
func (op Op) Commutative() bool {
	for a := range op {
		for b := range op {
			if op[a][b] != op[b][a] {
				return false
			}
		}
	}
	return true
}

// Associative reports whether op[op[a][b]][c] = op[a][op[b][c]] for all a, b and c.
func (op Op) Associative() bool {
	for a := range op {
		for b := range op {
			for c := range op {
				if op[op[a][b]][c] != op[a][op[b][c]] {
					return false
				}
			}
		}
	}
	return true
}
