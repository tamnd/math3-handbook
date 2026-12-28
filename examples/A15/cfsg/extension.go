// Package cfsg has the computations of Chapter 11 of A15: the conditions of
// the extension lemma, the five Mathieu groups by permutations, the count of
// pairs of involutions, the orders of all finite simple groups, and a search
// for the simple groups of a given order.
package cfsg

import (
	"errors"

	"github.com/tamnd/math3-handbook/examples/A15/permgroup"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

// Step is one use of lem:cfsg-extension. The group G has the generators Gens
// and fixes the point New. The permutation H sends New to the point x.
type Step struct {
	Name string // the name of the larger group
	Gens []perm.Perm
	G, H perm.Perm
	New  int
}

// All returns generators of the larger group.
func (s Step) All() []perm.Perm { return append(s.Gens[:len(s.Gens):len(s.Gens)], s.H) }

// moveToFront returns the group that gens generate after the points 0 and x
// have exchanged their names.
func moveToFront(gens []perm.Perm, x int) *permgroup.Group {
	n := len(gens[0])
	swap := perm.Identity(n)
	swap[0], swap[x] = x, 0
	var out []perm.Perm
	for _, s := range gens {
		out = append(out, perm.Mul(swap, perm.Mul(s, swap)))
	}
	return permgroup.New(n, out)
}

// FixedBy returns generators of the stabilizer of the point x.
func FixedBy(gens []perm.Perm, x int) (out []perm.Perm) {
	swap := perm.Identity(len(gens[0]))
	swap[0], swap[x] = x, 0
	for _, s := range moveToFront(gens, x).Stabilizer() {
		out = append(out, perm.Mul(swap, perm.Mul(s, swap)))
	}
	return out
}

// Check tests the conditions (a), (b) and (c) of lem:cfsg-extension.
func (s Step) Check() error {
	n, x := len(s.H), s.H[s.New]
	group := permgroup.New(n, s.Gens)
	small := FixedBy(s.Gens, x)
	stabilizer := permgroup.New(n, small)
	// region conditions
	if !group.Contains(perm.Mul(s.H, s.H)) {
		return errors.New("h^2 is not in G")
	}
	for _, a := range small { // generators of the stabilizer of x
		if !stabilizer.Contains(perm.Mul(s.H, perm.Mul(a, s.H.Inv()))) {
			return errors.New("h does not normalize the stabilizer of x")
		}
	}
	gh := perm.Mul(s.G, s.H)
	if s.G[x] == x || !group.Contains(s.G) || !group.Contains(perm.Mul(gh, perm.Mul(gh, gh))) {
		return errors.New("(gh)^3 is not in G")
	}
	// endregion
	return nil
}
