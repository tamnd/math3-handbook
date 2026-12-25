// Package exto computes Tor and Ext of finitely generated abelian groups,
// Baer sums of extensions of finite cyclic groups, and graded Betti numbers
// from Koszul homology.
package exto

import (
	"slices"

	"github.com/tamnd/math3-handbook/examples/A4/smith"
)

// Group is Z^Rank plus the sum of the cyclic groups Z/t for t in Torsion.
type Group struct {
	Rank    int
	Torsion []int64
}

// FromRelations returns the group Z^n / A Z^k of a matrix A with n rows.
func FromRelations(a [][]int64) Group {
	s := smith.StructureOf(a)
	g := Group{Rank: s.Free}
	for _, d := range s.Invariant {
		g.Torsion = append(g.Torsion, d.Int64())
	}
	return g
}

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// region abelian
// Functors returns A tensor B, Tor_1(A, B), Hom(A, B) and Ext^1(A, B).
func Functors(a, b Group) (tensor, tor, hom, ext Group) {
	var t []int64
	for _, m := range a.Torsion {
		for _, n := range b.Torsion {
			if d := gcd(m, n); d > 1 {
				t = append(t, d)
			}
		}
	}
	sa := slices.Repeat(a.Torsion, b.Rank)
	sb := slices.Repeat(b.Torsion, a.Rank)
	free := a.Rank * b.Rank
	return Group{free, slices.Concat(t, sa, sb)}, Group{0, t},
		Group{free, slices.Concat(t, sb)}, Group{0, slices.Concat(t, sa)}
}

// endregion

// Order returns the number of elements of a finite group, and 0 for an
// infinite one.
func (g Group) Order() int64 {
	if g.Rank > 0 {
		return 0
	}
	n := int64(1)
	for _, t := range g.Torsion {
		n *= t
	}
	return n
}
