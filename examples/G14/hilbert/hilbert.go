// Package hilbert computes Hilbert polynomials of monomial ideals, their expansions in the form of Macaulay
// and their Gotzmann numbers.
package hilbert

// This file serves G14, Chapter 9, "Hilbert polynomials".

import (
	"slices"

	monomial "github.com/tamnd/math3-handbook/examples/A7/hilbert"
)

// Poly is a numerical polynomial. Its value at m is the sum of the numbers p[i]*C(m, i). The last p[i] is not 0,
// so the degree is len(p)-1, and the zero polynomial has length 0.
type Poly []int

// binomial returns m(m-1)...(m-k+1)/k! for k >= 0 and any integer m.
func binomial(m, k int) int {
	c := 1
	for i := range k {
		c = c * (m - i) / (i + 1)
	}
	return c
}

// At returns the value of p at m.
func (p Poly) At(m int) int {
	sum := 0
	for i, c := range p {
		sum += c * binomial(m, i)
	}
	return sum
}

// Interpolate returns the polynomial of degree less than len(values) with the given values at 0, 1, 2, ...
func Interpolate(values []int) Poly {
	row := slices.Clone(values)
	var p Poly
	for len(row) > 0 {
		p = append(p, row[0])
		for i := range len(row) - 1 {
			row[i] = row[i+1] - row[i]
		}
		row = row[:len(row)-1]
	}
	for len(p) > 0 && p[len(p)-1] == 0 {
		p = p[:len(p)-1]
	}
	return p
}

// Of returns the Hilbert polynomial of the ideal of the monomials in the variables x_0, ..., x_n. If N(t) is the
// numerator of the Hilbert series, then the polynomial is the sum of the numbers N_j*C(m-j+n, n).
func Of(n int, gens []monomial.Monomial) Poly {
	values := make([]int, n+1)
	for m := range values {
		for j, c := range monomial.Numerator(gens) {
			values[m] += c * binomial(m-j+n, n)
		}
	}
	return Interpolate(values)
}

// Start returns the least m0 >= 0 such that the Hilbert function of the ideal equals its polynomial for all m >= m0.
func Start(n int, gens []monomial.Monomial) int {
	p, m := Of(n, gens), len(monomial.Numerator(gens))
	for m > 0 && monomial.Function(n+1, gens, m-1) == p.At(m-1) {
		m--
	}
	return m
}

// region terms

// Terms returns the numbers b_1 >= b_2 >= ... >= b_r >= 0 for which p(m) is the sum of the r binomial coefficients
// C(m+b_j-j+1, b_j). The result is false if there are no such numbers.
func (p Poly) Terms() ([]int, bool) {
	var terms []int
	for len(p) > 0 {
		b := len(p) - 1
		if p[b] < 0 {
			return nil, false
		}
		terms = append(terms, b)
		values := make([]int, len(p))
		for m := range values {
			values[m] = p.At(m+1) - binomial(m+1+b, b)
		}
		p = Interpolate(values)
	}
	return terms, true
}

// endregion

// Gotzmann returns the number of terms of p, or -1 if p has no such form.
func (p Poly) Gotzmann() int {
	terms, ok := p.Terms()
	if !ok {
		return -1
	}
	return len(terms)
}
