// Package derham computes algebraic de Rham cohomology in characteristic 0: the reduction of poles on affine curves
// y^r = f(x), and the Hodge numbers of smooth surfaces in P^3. All numbers are exact.
package derham

import "math/big"

// This file serves G14, Chapter 10, "Algebraic de Rham cohomology and the Hodge-to-de Rham spectral sequence".

// region reduce

// Reduce writes the class of x^n dx/y^j on y^r = f(x) in the basis x^i dx/y^j with 0 <= i < deg f - 1.
// The entry f[i] is the coefficient of x^i, f has no multiple root, and 0 < j < r.
func Reduce(f []int64, r, j, n int) []*big.Rat {
	e := len(f) - 1
	v := make([]*big.Rat, max(n+1, e-1))
	for i := range v {
		v[i] = new(big.Rat)
	}
	v[n].SetInt64(1)
	for ; n >= e-1; n-- { // subtract c d(x^m y^(r-j)), so that the term x^n goes away
		m := n - e + 1
		// term is the coefficient of x^(m+i-1) dx/y^j in d(x^m y^(r-j)).
		term := func(i int) *big.Rat { return big.NewRat(int64(m*r+i*(r-j))*f[i], int64(r)) }
		c := new(big.Rat).Quo(v[n], term(e))
		for i := range f {
			if m+i > 0 {
				w := v[m+i-1]
				w.Sub(w, new(big.Rat).Mul(c, term(i)))
			}
		}
	}
	return v[:e-1]
}

// endregion

// Dimension is the dimension of H^1 of the curve y^r = f(x) for f of degree e without a multiple root: e - 1 classes for
// each j with 0 < j < r. The forms x^n dx are exact.
func Dimension(e, r int) int { return (e - 1) * (r - 1) }

// binomial is a(a-1)...(a-k+1)/k! as a polynomial in a, so a can be negative.
func binomial(a, k int) int {
	b := 1
	for i := range k {
		b = b * (a - i) / (i + 1)
	}
	return b
}

// Surface returns the Hodge numbers h^{0,2} and h^{1,1} of a smooth surface of degree s in P^3, from the Euler
// characteristics of the sheaves O_X(m).
func Surface(s int) (h02, h11 int) {
	chi := func(m int) int { return binomial(m+3, 3) - binomial(m-s+3, 3) }
	return chi(0) - 1, chi(0) + chi(-s) - 4*chi(-1)
}
