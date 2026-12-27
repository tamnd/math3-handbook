// Package fusion computes the fusion in a Sylow subgroup of a small
// permutation group, as in Chapter 5 of A15: the fused classes, the focal
// subgroup, the automizers of the subgroups, and the essential subgroups. It
// lists all elements of the group, so it is for groups of some thousand
// elements with a Sylow subgroup of order at most 64.
package fusion

import (
	"math/bits"
	"math/rand/v2"
	"slices"

	"github.com/tamnd/math3-handbook/examples/A15/transfer"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

// A Set is a set of elements of P: bit i belongs to the element P[i].
type Set uint64

// Len returns the number of elements.
func (s Set) Len() int { return bits.OnesCount64(uint64(s)) }

// Has reports whether the element i is in s.
func (s Set) Has(i int) bool { return s>>i&1 == 1 }

// In reports whether s is a subset of t.
func (s Set) In(t Set) bool { return s&^t == 0 }

// List returns the elements of s.
func (s Set) List() []int {
	var out []int
	for ; s != 0; s &= s - 1 {
		out = append(out, bits.TrailingZeros64(uint64(s)))
	}
	return out
}

// Fusion is a finite group G with a Sylow p-subgroup P.
type Fusion struct {
	Prime int
	G, P  []perm.Perm
	Mul   [][]int // the multiplication table of P
	Inv   []int   // the inverses in P
	Act   [][]int // Act[g][x] is the index of g x g^-1 in P, or -1
	at    map[string]int
}

// New lists the group G that gens generate and one Sylow p-subgroup P of it.
// The element 0 of G and of P is the identity.
func New(n int, gens []perm.Perm, p int, r *rand.Rand) *Fusion {
	return With(n, gens, transfer.Sylow(n, gens, p, r), p)
}

// With is New for a Sylow p-subgroup that the caller gives by generators.
func With(n int, gens, sylow []perm.Perm, p int) *Fusion {
	f := &Fusion{Prime: p, G: Elements(n, gens), P: Elements(n, sylow), at: map[string]int{}}
	if len(f.P) > 64 {
		panic("fusion: the Sylow subgroup is too large")
	}
	for i, x := range f.P {
		f.at[x.Key()] = i
	}
	f.Inv = make([]int, len(f.P))
	for i, x := range f.P {
		f.Inv[i] = f.Index(x.Inv())
		row := make([]int, len(f.P))
		for j, y := range f.P {
			row[j] = f.Index(perm.Mul(x, y))
		}
		f.Mul = append(f.Mul, row)
	}
	for _, g := range f.G {
		h := g.Inv()
		row := make([]int, len(f.P))
		for i, x := range f.P {
			row[i] = f.Index(perm.Mul(g, perm.Mul(x, h)))
		}
		f.Act = append(f.Act, row)
	}
	return f
}

// Elements lists the group that gens generate, the identity first.
func Elements(n int, gens []perm.Perm) []perm.Perm {
	all := []perm.Perm{perm.Identity(n)}
	seen := map[string]bool{all[0].Key(): true}
	for k := 0; k < len(all); k++ {
		for _, s := range gens {
			if x := perm.Mul(s, all[k]); !seen[x.Key()] {
				seen[x.Key()] = true
				all = append(all, x)
			}
		}
	}
	return all
}

// Index returns the number of x in P, or -1 if x is not in P.
func (f *Fusion) Index(x perm.Perm) int {
	if i, ok := f.at[x.Key()]; ok {
		return i
	}
	return -1
}

// Whole returns the set of all elements of P.
func (f *Fusion) Whole() Set { return Set(1<<(len(f.P)-1)<<1 - 1) }

// Span returns the subgroup of P that the elements of s generate.
func (f *Fusion) Span(s Set) Set {
	gens, all := s.List(), []int{0}
	out := Set(1)
	for k := 0; k < len(all); k++ {
		for _, g := range gens {
			if x := f.Mul[all[k]][g]; !out.Has(x) {
				out |= 1 << x
				all = append(all, x)
			}
		}
	}
	return out
}

// Classes returns the fused classes of P (steps 2 and 3 of alg:fusn-classes).
func (f *Fusion) Classes() []Set {
	// region classes
	var out []Set
	var done Set
	for x := range f.P {
		if done.Has(x) {
			continue
		}
		var c Set // the elements g x g^-1 that lie in P
		for _, a := range f.Act {
			if a[x] >= 0 {
				c |= 1 << a[x]
			}
		}
		out = append(out, c)
		done |= c
	}
	return out
	// endregion
}

// Focal returns the focal subgroup. The elements x^-1 y with x fixed in a
// class are enough: (x^-1 y)^-1 (x^-1 z) = y^-1 z.
func (f *Fusion) Focal() Set {
	var s Set
	for _, c := range f.Classes() {
		x := c.List()[0]
		for _, y := range c.List() {
			s |= 1 << f.Mul[f.Inv[x]][y]
		}
	}
	return f.Span(s)
}

// Subgroups returns all subgroups of P, by increasing order.
func (f *Fusion) Subgroups() []Set {
	seen := map[Set]bool{1: true}
	all := []Set{1}
	for k := 0; k < len(all); k++ {
		for x := range f.P {
			if h := f.Span(all[k] | 1<<x); !seen[h] {
				seen[h] = true
				all = append(all, h)
			}
		}
	}
	slices.SortFunc(all, func(a, b Set) int {
		if a.Len() != b.Len() {
			return a.Len() - b.Len()
		}
		return int(bits.TrailingZeros64(uint64(a&^b|1<<63))) - int(bits.TrailingZeros64(uint64(b&^a|1<<63)))
	})
	return all
}

// Image returns the set g q g^-1 and reports whether it lies in P.
func (f *Fusion) Image(g int, q Set) (Set, bool) {
	var s Set
	for ; q != 0; q &= q - 1 {
		y := f.Act[g][bits.TrailingZeros64(uint64(q))]
		if y < 0 {
			return 0, false
		}
		s |= 1 << y
	}
	return s, true
}

// Normalizer returns the numbers of the elements of N_G(Q).
func (f *Fusion) Normalizer(q Set) []int {
	var out []int
	for g := range f.G {
		if s, ok := f.Image(g, q); ok && s == q {
			out = append(out, g)
		}
	}
	return out
}

// Centralizes reports whether the element g of G commutes with all of Q.
func (f *Fusion) Centralizes(g int, q Set) bool {
	for _, x := range q.List() {
		if f.Act[g][x] != x {
			return false
		}
	}
	return true
}

// InP returns N_P(Q) and C_P(Q).
func (f *Fusion) InP(q Set) (norm, cent Set) {
	for x := range f.P {
		n, c := true, true
		for _, y := range q.List() {
			z := f.Mul[f.Mul[x][y]][f.Inv[x]]
			n, c = n && q.Has(z), c && z == y
		}
		if n {
			norm |= 1 << x
		}
		if c {
			cent |= 1 << x
		}
	}
	return norm, cent
}

// part returns the largest power of p that divides m.
func part(m, p int) int {
	q := 1
	for ; m%p == 0; m /= p {
		q *= p
	}
	return q
}

// FullyNormalized reports whether N_P(Q) is a Sylow subgroup of N_G(Q).
func (f *Fusion) FullyNormalized(q Set) bool {
	norm, _ := f.InP(q)
	return norm.Len() == part(len(f.Normalizer(q)), f.Prime)
}

// IsEssential decides whether Q is an essential subgroup (step 5 of
// alg:fusn-classes). By lem:fusn-embedded it looks for a proper subgroup.
func (f *Fusion) IsEssential(q Set) bool {
	// region essential
	s, c := f.InP(q)        // N_P(Q) and C_P(Q)
	norm := f.Normalizer(q) // N_G(Q)
	if !c.In(q) || s == q || s.Len() != part(len(norm), f.Prime) {
		return false
	}
	var gens []perm.Perm
	for _, h := range norm {
		meet := 0 // the order of S and h^-1 S h together
		for _, x := range s.List() {
			if y := f.Act[h][x]; y >= 0 && s.Has(y) {
				meet++
			}
		}
		if meet > q.Len() || f.Centralizes(h, q) {
			gens = append(gens, f.G[h])
		}
	}
	return generate(gens) < len(norm)
	// endregion
}

// generate returns the order of the group that gens generate. Generators that
// lie in the group found so far are left out.
func generate(gens []perm.Perm) int {
	n := len(gens[0])
	var few []perm.Perm
	seen := map[string]bool{perm.Identity(n).Key(): true}
	for _, g := range gens {
		if seen[g.Key()] {
			continue
		}
		few = append(few, g)
		clear(seen)
		for _, x := range Elements(n, few) {
			seen[x.Key()] = true
		}
	}
	return len(seen)
}

// Essential returns the essential subgroups of P.
func (f *Fusion) Essential() []Set {
	var out []Set
	for _, q := range f.Subgroups() {
		if f.IsEssential(q) {
			out = append(out, q)
		}
	}
	return out
}

// Outer returns the order of N_G(Q)/(Q C_G(Q)).
func (f *Fusion) Outer(q Set) int {
	norm := f.Normalizer(q)
	cent := 0
	for _, g := range norm {
		if f.Centralizes(g, q) {
			cent++
		}
	}
	_, c := f.InP(q)
	return len(norm) * (c & q).Len() / (cent * q.Len())
}
