// Package separable computes with the formal derivative, as in Chapter 4 of
// A5. A polynomial has a multiple root exactly when it shares a root with
// its derivative, so the gcd of f and f' finds the multiple roots without
// finding the roots. Yun's algorithm repeats this gcd to write f as a
// product of powers of square-free factors, over Q and over F_p; over F_p
// it needs one more step, a p-th root, for factors whose derivative is 0.
// The package also searches for a primitive element alpha + c beta of
// Q(alpha, beta), by the degree of its minimal polynomial.
package separable

import (
	"fmt"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A2/poly"
	"github.com/tamnd/math3-handbook/examples/A4/fpoly"
	"github.com/tamnd/math3-handbook/examples/A5/numfield"
)

// Derivative returns the formal derivative of f over Q: the coefficient
// a_i of x^i becomes the coefficient i a_i of x^(i-1).
func Derivative(f poly.Poly) poly.Poly {
	n := f.Degree()
	if n < 1 {
		return poly.Poly{}
	}
	d := make([]*big.Rat, n)
	for i := range d {
		d[i] = new(big.Rat).Mul(big.NewRat(int64(i+1), 1), f.Coeff(i+1))
	}
	return poly.FromRats(d)
}

// DerivativeFp returns the formal derivative of f over F_p. The factor i
// is read modulo p, so the terms of degree a multiple of p drop out.
func DerivativeFp(f fpoly.Poly) fpoly.Poly {
	if f.Deg() < 1 {
		return fpoly.Zero(f.P)
	}
	d := make([]int, f.Deg())
	for i := range d {
		d[i] = (i + 1) % f.P * f.Coeff(i+1)
	}
	return fpoly.New(f.P, d...)
}

// Separable reports whether f over Q has no multiple root, that is whether
// gcd(f, f') = 1. The zero polynomial is not separable.
func Separable(f poly.Poly) bool {
	return !f.IsZero() && poly.GCD(f, Derivative(f)).Degree() == 0
}

// SeparableFp reports whether f over F_p has no multiple root.
func SeparableFp(f fpoly.Poly) bool {
	return !f.IsZero() && fpoly.GCD(f, DerivativeFp(f)).Deg() == 0
}

// SquareFree returns the square-free factorization of a nonzero f over Q,
// by Yun's algorithm (alg:sepn-squarefree). The result a has
// f = lead(f) a[0] a[1]^2 a[2]^3 ..., where the a[i] are monic, square-free
// and pairwise coprime; a[i] = 1 when f has no root of multiplicity i + 1.
// It panics when f is zero.
func SquareFree(f poly.Poly) []poly.Poly {
	if f.IsZero() {
		panic("separable: the zero polynomial has no factorization")
	}
	var out []poly.Poly
	if f.Degree() == 0 {
		return out
	}
	// region yun
	g := poly.GCD(f, Derivative(f)) // the multiple part of f
	b, _ := poly.DivMod(f, g)       // each root once
	c, _ := poly.DivMod(Derivative(f), g)
	d := poly.Sub(c, Derivative(b))
	for b.Degree() > 0 {
		a := poly.GCD(b, d) // the roots of multiplicity len(out) + 1
		out = append(out, a)
		b, _ = poly.DivMod(b, a)
		c, _ = poly.DivMod(d, a)
		d = poly.Sub(c, Derivative(b))
	}
	// endregion
	return out
}

// PthRoot returns h with h^p = f, for f over F_p in which every exponent
// is a multiple of p. Since a^p = a in F_p, the coefficient of x^(ip) in f
// is the coefficient of x^i in h. It panics when some other exponent occurs.
func PthRoot(f fpoly.Poly) fpoly.Poly {
	p := f.P
	for i := range f.C {
		if i%p != 0 && f.C[i] != 0 {
			panic(fmt.Sprintf("separable: %v is not a polynomial in x^%d", f, p))
		}
	}
	if f.IsZero() {
		return f
	}
	h := make([]int, f.Deg()/p+1)
	for i := range h {
		h[i] = f.Coeff(i * p)
	}
	return fpoly.New(p, h...)
}

// SquareFreeFp returns the square-free factorization of a nonzero f over
// F_p (alg:sepn-squarefree). The map sends a multiplicity i to the product
// of the monic irreducible factors of f that occur exactly i times, so f is
// lead(f) times the product of the values to the powers of their keys.
// It panics when f is zero.
func SquareFreeFp(f fpoly.Poly) map[int]fpoly.Poly {
	if f.IsZero() {
		panic("separable: the zero polynomial has no factorization")
	}
	out := map[int]fpoly.Poly{}
	f = f.Monic()
	p := f.P
	// region yunfp
	c := fpoly.GCD(f, DerivativeFp(f))
	w, _ := f.DivMod(c) // the factors of multiplicity prime to p, once each
	for i := 1; w.Deg() > 0; i++ {
		y := fpoly.GCD(w, c)
		if z, _ := w.DivMod(y); z.Deg() > 0 {
			out[i] = z // the factors of multiplicity exactly i
		}
		w = y
		c, _ = c.DivMod(y)
	}
	if c.Deg() > 0 { // now c' = 0, so c = h(x^p) = h(x)^p
		for k, g := range SquareFreeFp(PthRoot(c)) {
			out[k*p] = g
		}
	}
	// endregion
	return out
}

// SumMinPoly returns the minimal polynomial of alpha + c beta over Q, where
// alpha and beta are the generators of Q[x, y]/(f(x), g(y)) for monic f
// and g, and the degree of the algebra over Q.
func SumMinPoly(f, g poly.Poly, c int64) (poly.Poly, int, error) {
	a, err := numfield.New([]string{"a", "b"}, f, g)
	if err != nil {
		return nil, 0, err
	}
	gamma := a.Add(a.Gen(0), a.Scale(big.NewRat(c, 1), a.Gen(1)))
	return a.MinPoly(gamma), a.Dim(), nil
}

// PrimitiveSearch returns the least c in 1, ..., limit for which
// gamma = alpha + c beta generates Q(alpha, beta), with its minimal
// polynomial (alg:sepn-primitive-search). It assumes that
// Q[x, y]/(f(x), g(y)) is a field, which holds when g stays irreducible over
// Q(alpha), as when deg f and deg g are coprime. Then gamma generates the
// field exactly when its minimal polynomial has degree deg f deg g.
func PrimitiveSearch(f, g poly.Poly, limit int64) (int64, poly.Poly, error) {
	for c := int64(1); c <= limit; c++ {
		// region primitive
		m, n, err := SumMinPoly(f, g, c)
		if err != nil {
			return 0, nil, err
		}
		if m.Degree() == n { // [Q(gamma) : Q] = [Q(alpha, beta) : Q]
			return c, m, nil
		}
		// endregion
	}
	return 0, nil, fmt.Errorf("separable: no c up to %d works", limit)
}
