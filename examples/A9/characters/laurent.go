package characters

// This file serves A9, Chapter 12, "The Weyl character formula".

import (
	"github.com/tamnd/math3-handbook/examples/A9/algebras"
	"github.com/tamnd/math3-handbook/examples/A9/weyl"
)

// Weight is a weight in rank two, and Laurent is an element of the group ring: the coefficient of e^p is l[p].
type Weight [2]int

// Laurent is a Laurent polynomial in e^(omega_1) and e^(omega_2) with integer coefficients that are not 0.
type Laurent map[Weight]int

// add adds a e^p f to l and removes the coefficients 0.
func (l Laurent) add(a int, p Weight, f Laurent) {
	for q, b := range f {
		r := Weight{p[0] + q[0], p[1] + q[1]}
		if l[r] += a * b; l[r] == 0 {
			delete(l, r)
		}
	}
}

// Times returns the product of two Laurent polynomials.
func (l Laurent) Times(f Laurent) Laurent {
	product := Laurent{}
	for p, a := range l {
		product.add(a, p, f)
	}
	return product
}

// Alternating returns the sum of det(w) e^(wp) over the Weyl group, for a weight p with p[0] > 0 and p[1] > 0.
func Alternating(c algebras.Cartan, p Weight) Laurent {
	// region alternating
	sum := Laurent{p: 1}
	for list := []Weight{p}; len(list) > 0; list = list[1:] {
		for i := range c {
			q := weyl.Reflect(c, list[0][:], i)
			if image := (Weight{q[0], q[1]}); sum[image] == 0 {
				sum[image] = -sum[list[0]] // one more reflection
				list = append(list, image)
			}
		}
	}
	return sum
	// endregion
}

// Quotient returns the character of L(lambda) in rank two as the quotient of the two alternating sums.
func Quotient(c algebras.Cartan, lambda Weight) Laurent {
	s := newSystem(c)
	size := func(p Weight) int { // twice (p, rho)
		sum := 0
		for _, alpha := range s.positive {
			sum += s.form(p[:], alpha)
		}
		return sum
	}
	// region quotient
	rest := Alternating(c, Weight{lambda[0] + 1, lambda[1] + 1})
	denominator, quotient := Alternating(c, Weight{1, 1}), Laurent{}
	for len(rest) > 0 {
		var lead Weight
		first := true
		for p := range rest { // a term with the largest (p, rho)
			if first || size(p) > size(lead) {
				lead, first = p, false
			}
		}
		a, shift := rest[lead], Weight{lead[0] - 1, lead[1] - 1}
		quotient[shift] = a
		rest.add(-a, shift, denominator)
	}
	return quotient
	// endregion
}

// Decompose writes a character of rank two as a sum of characters of irreducible modules.
func Decompose(c algebras.Cartan, f Laurent) map[Weight]int {
	parts := map[Weight]int{}
	for p, a := range Alternating(c, Weight{1, 1}).Times(f) { // the coefficient of e^(lambda + rho) counts L(lambda)
		if p[0] > 0 && p[1] > 0 {
			parts[Weight{p[0] - 1, p[1] - 1}] = a
		}
	}
	return parts
}
