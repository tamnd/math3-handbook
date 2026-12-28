// Package onan finds the O'Nan-Scott type of a small primitive group and
// builds the actions of Chapter 10 of A15: groups of diagonal type, product
// actions and twisted wreath products.
package onan

import "github.com/tamnd/math3-handbook/examples/A15/fitting"

// A Type is one of the five types of the O'Nan-Scott theorem.
type Type int

// The types, in the order of the theorem.
const (
	Affine Type = iota + 1
	AlmostSimple
	Diagonal
	Product
	Twisted
)

func (t Type) String() string {
	return [...]string{"", "affine", "almost simple", "diagonal", "product", "twisted wreath"}[t]
}

// Fixer returns the elements of h that fix the point x.
func Fixer(g *fitting.Group, h fitting.Set, x int) fitting.Set {
	s := make(fitting.Set, len(h))
	for i, in := range h {
		s[i] = in && g.Elems[i][x] == x
	}
	return s
}

// region type

// Find returns the type of the primitive group g and the number k of simple
// factors of its socle (alg:onan-type). It does not test that g is primitive.
func Find(g *fitting.Group) (t Type, k int) {
	n := g.Socle()
	if n.In(g.Centralizer(n)) {
		return Affine, len(factors(n.Len()))
	}
	ts := g.Components() // the simple factors T_1, ..., T_k of the socle
	m := Fixer(g, n, 0)  // the stabilizer of a point in the socle
	// The elements of m with trivial first coordinate commute with T_1.
	kernel := fitting.Meet(m, g.Centralizer(ts[0]))
	switch image := m.Len() / kernel.Len(); {
	case len(ts) == 1:
		return AlmostSimple, 1
	case m.Len() == 1:
		return Twisted, len(ts)
	case image == ts[0].Len() && m.Len() == image:
		return Diagonal, len(ts)
	default:
		return Product, len(ts)
	}
}

// endregion

// factors returns the prime factors of n with their multiplicities.
func factors(n int) (ps []int) {
	for p := 2; n > 1; p++ {
		for ; n%p == 0; n /= p {
			ps = append(ps, p)
		}
	}
	return ps
}
