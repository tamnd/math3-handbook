// Package transfer computes with the transfer homomorphism of Chapter 4 of
// A15. For a permutation group G and a subgroup H of small index it finds
// representatives of the cosets of H, the value of the transfer from G to
// H/H', and the largest abelian p-quotient of G. The package also has the
// sieve of the orders of simple groups and Hölder's formula.
package transfer

import (
	"math/big"
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/A15/permgroup"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

// Transfer has the data for the transfer from a group G to H/H'.
type Transfer struct {
	H *permgroup.Group // the subgroup
	D *permgroup.Group // its derived subgroup H'
	T []perm.Perm      // representatives t_1, ..., t_n of the cosets t_i H
}

// New finds representatives of the cosets of H = <h> in G = <g>, both given
// by permutations of n points. H must be a subgroup of G.
func New(n int, g, h []perm.Perm) *Transfer {
	tr := &Transfer{H: permgroup.New(n, h), D: Derived(n, h), T: []perm.Perm{perm.Identity(n)}}
	for k := 0; k < len(tr.T); k++ {
		for _, s := range g {
			if x := perm.Mul(s, tr.T[k]); tr.Coset(x) < 0 {
				tr.T = append(tr.T, x)
			}
		}
	}
	return tr
}

// Coset returns the index i with x in t_i H, or -1 if there is none yet.
func (tr *Transfer) Coset(x perm.Perm) int {
	for i, t := range tr.T {
		if tr.H.Contains(perm.Mul(t.Inv(), x)) {
			return i
		}
	}
	return -1
}

// Value returns an element of H in the coset of H' that is the value of the
// transfer at g (alg:tnsf-transfer).
func (tr *Transfer) Value(g perm.Perm) perm.Perm {
	// region transfer
	v := perm.Identity(len(g))
	for _, t := range tr.T {
		x := perm.Mul(g, t)                   // g t_i
		u := tr.T[tr.Coset(x)]                // t_i'
		v = perm.Mul(v, perm.Mul(u.Inv(), x)) // times h_i
	}
	return v
	// endregion
}

// A Cycle of g on the cosets of H has a length and one of its cosets.
type Cycle struct {
	Length int
	Rep    perm.Perm
}

// Cycles returns the cycles of g on the cosets of H.
func (tr *Transfer) Cycles(g perm.Perm) []Cycle {
	seen := make([]bool, len(tr.T))
	var out []Cycle
	for i, t := range tr.T {
		c := Cycle{0, t}
		for j := i; !seen[j]; j = tr.Coset(perm.Mul(g, tr.T[j])) {
			seen[j] = true
			c.Length++
		}
		if c.Length > 0 {
			out = append(out, c)
		}
	}
	return out
}

// ByCycles computes the same value as Value by lem:tnsf-evaluation, as the
// product of the elements s^-1 g^r s over the cycles.
func (tr *Transfer) ByCycles(g perm.Perm) perm.Perm {
	v := perm.Identity(len(g))
	for _, c := range tr.Cycles(g) {
		v = perm.Mul(v, perm.Mul(c.Rep.Inv(), perm.Mul(g.Pow(c.Length), c.Rep)))
	}
	return v
}

// Same reports whether two elements of H lie in the same coset of H'.
func (tr *Transfer) Same(a, b perm.Perm) bool { return tr.D.Contains(perm.Mul(a.Inv(), b)) }

// Image returns the order of the image of the transfer of G = <g>.
func (tr *Transfer) Image(g []perm.Perm) int {
	n := tr.H.N
	gens := append([]perm.Perm{}, tr.D.Gens...)
	for _, s := range g {
		gens = append(gens, tr.Value(s))
	}
	q := new(big.Int).Div(permgroup.New(n, gens).Order(), tr.D.Order())
	return int(q.Int64())
}

// Derived returns the derived subgroup of the group that gens generate. It is
// the normal closure of the commutators of the generators.
func Derived(n int, gens []perm.Perm) *permgroup.Group {
	var d []perm.Perm
	for i, a := range gens {
		for _, b := range gens[:i] {
			d = append(d, perm.Mul(perm.Mul(a, b), perm.Mul(a.Inv(), b.Inv())))
		}
	}
	h := permgroup.New(n, d)
	for k := 0; k < len(d); k++ {
		for _, a := range gens {
			if c := perm.Mul(a, perm.Mul(d[k], a.Inv())); !h.Contains(c) {
				d = append(d, c)
				h = permgroup.New(n, d)
			}
		}
	}
	return h
}

// Sylow returns generators of a Sylow p-subgroup of G = <gens>. It starts from
// the trivial group and adds random p-elements that normalize the group found
// so far. There is always such an element outside the group until it is a
// Sylow subgroup.
func Sylow(n int, gens []perm.Perm, p int, r *rand.Rand) []perm.Perm {
	g := permgroup.New(n, gens)
	size, rest := 1, g.Order().Int64()
	for ; rest%int64(p) == 0; rest /= int64(p) {
		size *= p
	}
	s := []perm.Perm{perm.Identity(n)}
	h := permgroup.New(n, s)
	for h.Order().Int64() < int64(size) {
		x := g.Random(r)
		m := x.Order()
		for m%p == 0 {
			m /= p
		}
		if x = x.Pow(m); h.Contains(x) {
			continue
		}
		normal := true
		for _, a := range s {
			normal = normal && h.Contains(perm.Mul(x, perm.Mul(a, x.Inv())))
		}
		if normal {
			s = append(s, x)
			h = permgroup.New(n, s)
		}
	}
	return s
}

// AbelianQuotient returns the order of the largest abelian quotient of G that
// is a p-group. It is the order of the image of the transfer to P/P' for a
// Sylow p-subgroup P.
func AbelianQuotient(n int, gens []perm.Perm, p int, r *rand.Rand) int {
	return New(n, gens, Sylow(n, gens, p, r)).Image(gens)
}
