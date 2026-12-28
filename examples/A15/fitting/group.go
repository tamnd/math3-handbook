// Package fitting computes the p-cores, the Fitting subgroup, the layer, the
// generalized Fitting subgroup, the socle and the solvable radical of a small
// permutation group, as in Chapter 7 of A15. It lists all elements of the
// group, so it is for groups of some thousand elements.
package fitting

import (
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/A15/transfer"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

// A Group is a permutation group with the list of its elements, the identity
// first. An element is given by its place in the list.
type Group struct {
	Elems []perm.Perm
	Gens  []int // the places of the generators
	base  []int // only the identity fixes these points
	at    map[int]int
	sylow map[int][]int // generators of one Sylow subgroup for each prime
}

// A Set is a set of elements: s[i] tells whether the element i is in s.
type Set []bool

// Len returns the number of elements.
func (s Set) Len() (n int) {
	for _, in := range s {
		if in {
			n++
		}
	}
	return n
}

// In reports whether s is a subset of t.
func (s Set) In(t Set) bool {
	for i, in := range s {
		if in && !t[i] {
			return false
		}
	}
	return true
}

// List returns the elements of s.
func (s Set) List() (l []int) {
	for i, in := range s {
		if in {
			l = append(l, i)
		}
	}
	return l
}

// Meet returns the intersection of s and t.
func Meet(s, t Set) Set {
	m := make(Set, len(s))
	for i := range s {
		m[i] = s[i] && t[i]
	}
	return m
}

// New lists the group of permutations of n points that gens generate.
func New(n int, gens []perm.Perm) *Group {
	one := perm.Identity(n)
	g := &Group{Elems: []perm.Perm{one}, at: map[int]int{}, sylow: map[int][]int{}}
	seen := map[string]bool{one.Key(): true}
	for k := 0; k < len(g.Elems); k++ {
		for _, s := range gens {
			if x := perm.Mul(s, g.Elems[k]); !seen[x.Key()] {
				seen[x.Key()] = true
				g.Elems = append(g.Elems, x)
			}
		}
	}
	// Each new point of the base is one that the elements still fixing the
	// earlier ones do not all fix.
	for fix := g.Elems[1:]; len(fix) > 0; {
		b := 0
		for fix[0][b] == b {
			b++
		}
		g.base = append(g.base, b)
		var left []perm.Perm
		for _, x := range fix {
			if x[b] == b {
				left = append(left, x)
			}
		}
		fix = left
	}
	for i, x := range g.Elems {
		g.at[g.code(x, one)] = i
	}
	for _, s := range gens {
		g.Gens = append(g.Gens, g.Index(s))
	}
	r := rand.New(rand.NewPCG(7, 7))
	for _, p := range primes(len(g.Elems)) {
		for _, x := range transfer.Sylow(n, gens, p, r) {
			g.sylow[p] = append(g.sylow[p], g.Index(x))
		}
	}
	return g
}

// code returns a number that belongs to the images of the base under xy,
// and so to xy.
func (g *Group) code(x, y perm.Perm) (c int) {
	for _, b := range g.base {
		c = c*len(x) + x[y[b]]
	}
	return c
}

func primes(n int) (ps []int) {
	for p := 2; n > 1; p++ {
		if n%p == 0 {
			ps = append(ps, p)
		}
		for n%p == 0 {
			n /= p
		}
	}
	return ps
}

// Index returns the place of x in the list, or -1 if x is not in the group.
func (g *Group) Index(x perm.Perm) int {
	if i, ok := g.at[g.code(x, g.Elems[0])]; ok && perm.Equal(x, g.Elems[i]) {
		return i
	}
	return -1
}

// Mul returns the product xy.
func (g *Group) Mul(x, y int) int { return g.at[g.code(g.Elems[x], g.Elems[y])] }

// Inv returns the inverse of x.
func (g *Group) Inv(x int) int { return g.Index(g.Elems[x].Inv()) }

// Conj returns the conjugate sxs^{-1}.
func (g *Group) Conj(s, x int) int { return g.Mul(g.Mul(s, x), g.Inv(s)) }

// Class returns the conjugates of x.
func (g *Group) Class(x int) []int {
	list, seen := []int{x}, map[int]bool{x: true}
	for k := 0; k < len(list); k++ {
		for _, s := range g.Gens {
			if y := g.Conj(s, list[k]); !seen[y] {
				seen[y] = true
				list = append(list, y)
			}
		}
	}
	return list
}

// All returns the set of all elements.
func (g *Group) All() Set {
	s := make(Set, len(g.Elems))
	for i := range s {
		s[i] = true
	}
	return s
}

// Span returns the subgroup that the elements xs generate, together with
// those of xs that it needed as generators.
func (g *Group) Span(xs ...int) (h Set, few []int) {
	h = make(Set, len(g.Elems))
	h[0] = true
	for _, x := range xs {
		if h[x] {
			continue
		}
		few = append(few, x)
		h = make(Set, len(g.Elems))
		h[0] = true
		for todo := []int{0}; len(todo) > 0; {
			y := todo[len(todo)-1]
			todo = todo[:len(todo)-1]
			for _, s := range few {
				if z := g.Mul(s, y); !h[z] {
					h[z] = true
					todo = append(todo, z)
				}
			}
		}
	}
	return h, few
}

// Join returns the subgroup that the subgroups hs generate together.
func (g *Group) Join(hs ...Set) Set {
	var xs []int
	for _, h := range hs {
		_, few := g.Span(h.List()...)
		xs = append(xs, few...)
	}
	h, _ := g.Span(xs...)
	return h
}

// Closure returns the smallest subgroup that contains xs and is normalized
// by the elements of by.
func (g *Group) Closure(by []int, xs ...int) Set {
	h, few := g.Span(xs...)
	for k := 0; k < len(few); k++ {
		for _, s := range by {
			if y := g.Conj(s, few[k]); !h[y] {
				few = append(few, y)
				h, _ = g.Span(few...)
			}
		}
	}
	return h
}

// Centralizer returns the subgroup of the elements that commute with s.
func (g *Group) Centralizer(s Set) Set {
	_, few := g.Span(s.List()...)
	c := make(Set, len(s))
	for x := range c {
		c[x] = true
		for _, y := range few {
			c[x] = c[x] && g.Mul(x, y) == g.Mul(y, x)
		}
	}
	return c
}

// Derived returns the derived subgroup of the subgroup h.
func (g *Group) Derived(h Set) Set {
	_, few := g.Span(h.List()...)
	var xs []int
	for i, x := range few {
		for _, y := range few[:i] {
			// The commutator xyx^{-1}y^{-1} is (xyx^{-1})y^{-1}.
			xs = append(xs, g.Mul(g.Conj(x, y), g.Inv(y)))
		}
	}
	return g.Closure(few, xs...)
}
