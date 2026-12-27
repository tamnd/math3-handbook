// Package syzygies finds relations between homogeneous vectors of polynomials
// by linear algebra over the rational numbers, and the numbers of fibers.
package syzygies

import (
	"math/big"
	"slices"
)

// Key is a monomial in up to three variables, in one component of a vector.
type Key struct {
	Row int
	Exp [3]int
}

// Vec is a vector of polynomials: the coefficients that are not 0.
type Vec map[Key]*big.Rat

// Degree is the degree of the monomial.
func (k Key) Degree() int { return k.Exp[0] + k.Exp[1] + k.Exp[2] }

func (k Key) compare(l Key) int {
	return slices.Compare([]int{k.Row, k.Exp[0], k.Exp[1], k.Exp[2]}, []int{l.Row, l.Exp[0], l.Exp[1], l.Exp[2]})
}

// add changes v to v + c w.
func (v Vec) add(c *big.Rat, w Vec) {
	for k, x := range w {
		s := new(big.Rat).Mul(c, x)
		if y, ok := v[k]; ok {
			s.Add(s, y)
		}
		if s.Sign() == 0 {
			delete(v, k)
		} else {
			v[k] = s
		}
	}
}

// Times is the product of v and the monomial with the exponents m.
func (v Vec) Times(m [3]int) Vec {
	w := Vec{}
	for k, x := range v {
		for i := range m {
			k.Exp[i] += m[i]
		}
		w[k] = x
	}
	return w
}

// Monomials lists the monomials of degree d in n variables.
func Monomials(n, d int) (list [][3]int) {
	if n == 1 && d >= 0 {
		return [][3]int{{d}}
	}
	for e := 0; e <= d; e++ {
		for _, m := range Monomials(n-1, d-e) {
			m[n-1] = e
			list = append(list, m)
		}
	}
	return list
}

// Space is a space of vectors with a basis in echelon form. With each basis
// vector it keeps the combination of the given vectors that produced it.
type Space struct {
	pivot      []Key
	basis, how []Vec
}

// Reduce subtracts multiples of the basis from v, and the same multiples of
// the combinations from c. Then v is 0 at all pivots.
func (s *Space) Reduce(v, c Vec) {
	for i, p := range s.pivot {
		if x, ok := v[p]; ok {
			m := new(big.Rat).Neg(x)
			v.add(m, s.basis[i])
			c.add(m, s.how[i])
		}
	}
}

// Add puts v into the space and tells whether v was new. If v was not new,
// then c is changed to a relation.
func (s *Space) Add(v, c Vec) bool {
	w := Vec{}
	w.add(big.NewRat(1, 1), v)
	s.Reduce(w, c)
	if len(w) == 0 {
		return false
	}
	var p Key
	first := true
	for k := range w {
		if first || k.compare(p) < 0 {
			p, first = k, false
		}
	}
	inv := new(big.Rat).Inv(w[p])
	b, h := Vec{}, Vec{}
	b.add(inv, w)
	h.add(inv, c)
	s.pivot, s.basis, s.how = append(s.pivot, p), append(s.basis, b), append(s.how, h)
	return true
}
