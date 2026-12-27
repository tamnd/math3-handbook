// Package permgroup computes with permutation groups, as in Chapter 1 of A15.
// A group is given by generators, permutations of the points 0, 1, ..., n-1.
// The package builds a stabilizer chain, finds the blocks of a transitive
// group, draws random elements, and recognizes the alternating and the
// symmetric group by a cycle of prime length.
package permgroup

import (
	"math/big"
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

// A level of a stabilizer chain belongs to the subgroup of the elements that
// fix all earlier base points. It has the generators of this subgroup and,
// for each point y of the orbit of the base point, an element that sends the
// base point to y.
type level struct {
	base  int
	gens  []perm.Perm
	orbit []int
	to    map[int]perm.Perm
}

// Group is a permutation group with a stabilizer chain.
type Group struct {
	N      int
	Gens   []perm.Perm
	levels []*level
}

// New returns the group of permutations of n points that gens generate. The
// base points of its chain are 0, 1, 2, ... in this order, and the chain ends
// when the stabilizer is trivial.
func New(n int, gens []perm.Perm) *Group {
	g := &Group{N: n, Gens: gens}
	for _, s := range gens {
		g.insert(0, s)
	}
	return g
}

// insert adds s, an element that fixes the base points before level i, to the
// subgroup of level i. Then it gives the Schreier generators of this level to
// the next one, as in alg:alt-schreier-sims.
func (g *Group) insert(i int, s perm.Perm) {
	if g.sift(i, s) {
		return
	}
	if i == len(g.levels) {
		g.levels = append(g.levels, &level{base: i, orbit: []int{i}, to: map[int]perm.Perm{i: perm.Identity(g.N)}})
	}
	l := g.levels[i]
	l.gens = append(l.gens, s)
	// close the orbit
	for k := 0; k < len(l.orbit); k++ {
		for _, a := range l.gens {
			y := l.orbit[k]
			if _, ok := l.to[a[y]]; !ok {
				l.to[a[y]] = perm.Mul(a, l.to[y])
				l.orbit = append(l.orbit, a[y])
			}
		}
	}
	// the Schreier generators belong to the next level
	for _, y := range l.orbit {
		for _, a := range l.gens {
			g.insert(i+1, perm.Mul(l.to[a[y]].Inv(), perm.Mul(a, l.to[y])))
		}
	}
}

// sift reports whether h, which fixes the base points before level i, lies in
// the subgroup of level i.
func (g *Group) sift(i int, h perm.Perm) bool {
	for ; i < len(g.levels); i++ {
		u, ok := g.levels[i].to[h[g.levels[i].base]]
		if !ok {
			return false
		}
		h = perm.Mul(u.Inv(), h)
	}
	return perm.Equal(h, perm.Identity(g.N))
}

// Contains reports whether h lies in the group.
func (g *Group) Contains(h perm.Perm) bool { return g.sift(0, h) }

// Orbits returns the lengths of the orbits along the chain.
func (g *Group) Orbits() []int {
	out := make([]int, len(g.levels))
	for i, l := range g.levels {
		out[i] = len(l.orbit)
	}
	return out
}

// Order returns the order of the group, the product of the orbit lengths.
func (g *Group) Order() *big.Int {
	n := big.NewInt(1)
	for _, k := range g.Orbits() {
		n.Mul(n, big.NewInt(int64(k)))
	}
	return n
}

// Random returns an element of the group. Each element has the same chance:
// it is a product of one representative from each level in exactly one way.
func (g *Group) Random(r *rand.Rand) perm.Perm {
	h := perm.Identity(g.N)
	for _, l := range g.levels {
		h = perm.Mul(h, l.to[l.orbit[r.IntN(len(l.orbit))]])
	}
	return h
}

// Orbit returns the orbit of the point x under the group that gens generate.
func Orbit(gens []perm.Perm, x int) []int {
	seen := map[int]bool{x: true}
	orbit := []int{x}
	for k := 0; k < len(orbit); k++ {
		for _, s := range gens {
			if y := s[orbit[k]]; !seen[y] {
				seen[y] = true
				orbit = append(orbit, y)
			}
		}
	}
	return orbit
}

// Stabilizer returns generators of the stabilizer of the point 0.
func (g *Group) Stabilizer() []perm.Perm {
	if len(g.levels) == 0 || g.levels[0].base != 0 {
		return nil
	}
	if len(g.levels) == 1 {
		return []perm.Perm{perm.Identity(g.N)}
	}
	return g.levels[1].gens
}
