// Package proj computes primitive integer coordinates of rational points, saturations of homogeneous ideals over Q, and
// equations of the image of a projective curve under a linear projection over F_p, for Chapter 7 of volume G13.
package proj

import (
	"math/big"
	"slices"

	"github.com/tamnd/math3-handbook/examples/A7/groebner"
)

// region clear

// Clear returns the primitive integer vector of the point (a[0] : ... : a[n]) over Q whose first nonzero entry is
// positive. Not all a[i] are 0.
func Clear(a []*big.Rat) []*big.Int {
	d := big.NewInt(1)
	for _, x := range a {
		g := new(big.Int).GCD(nil, nil, d, x.Denom())
		d.Mul(d, new(big.Int).Quo(x.Denom(), g)) // the least common multiple
	}
	z, g := make([]*big.Int, len(a)), new(big.Int)
	for i, x := range a {
		z[i] = new(big.Int).Mul(x.Num(), new(big.Int).Quo(d, x.Denom()))
		if g.Sign() == 0 {
			g.Set(z[i]) // the first nonzero entry gives the sign
		} else if s := g.Sign(); z[i].Sign() != 0 {
			g.GCD(nil, nil, new(big.Int).Abs(g), new(big.Int).Abs(z[i]))
			g.Mul(g, big.NewInt(int64(s)))
		}
	}
	for i := range z {
		z[i].Quo(z[i], g)
	}
	return z
}

// endregion

// times returns c * t^e * f, where t is a new first variable.
func times(c int64, e int, f groebner.Poly) groebner.Poly {
	g := make(groebner.Poly, len(f))
	for i, s := range f {
		g[i] = groebner.Term{C: new(big.Rat).Mul(big.NewRat(c, 1), s.C), E: append([]int{e}, s.E...)}
	}
	return g
}

// eliminate removes t from the ideal of the polynomials fs in t and the other variables.
func eliminate(fs []groebner.Poly) []groebner.Poly {
	out := groebner.Eliminate(1, fs)
	for _, g := range out {
		for i := range g {
			g[i].E = g[i].E[1:]
		}
	}
	return out
}

// region saturate

// Quotient returns the reduced lex Gröbner basis of the ideal of all F such that x_i^N F is in the ideal of the
// polynomials fs in n variables for some N.
func Quotient(n int, fs []groebner.Poly, i int) []groebner.Poly {
	one := groebner.Poly{{C: big.NewRat(1, 1), E: make([]int, n)}}
	x := groebner.Poly{{C: big.NewRat(1, 1), E: make([]int, n)}}
	x[0].E[i] = 1
	gs := []groebner.Poly{append(times(-1, 1, x), times(1, 0, one)...)} // 1 - t x_i
	for _, f := range fs {
		gs = append(gs, times(1, 0, f))
	}
	return eliminate(gs)
}

// Intersect returns the reduced lex Gröbner basis of the intersection of the ideals of fs and gs.
func Intersect(fs, gs []groebner.Poly) []groebner.Poly {
	var hs []groebner.Poly
	for _, f := range fs {
		hs = append(hs, times(1, 1, f)) // t f
	}
	for _, g := range gs {
		hs = append(hs, append(times(-1, 1, g), times(1, 0, g)...)) // (1 - t) g
	}
	return eliminate(hs)
}

// Saturate returns the reduced lex Gröbner basis of the saturation of the ideal of the forms fs in n variables.
func Saturate(n int, fs []groebner.Poly) []groebner.Poly {
	sat := Quotient(n, fs, 0)
	for i := 1; i < n; i++ {
		sat = Intersect(sat, Quotient(n, fs, i))
	}
	return sat
}

// SameSubscheme reports whether the forms fs and gs in n variables define the same closed subscheme of P^(n-1) over Q.
func SameSubscheme(n int, fs, gs []groebner.Poly) bool {
	return slices.EqualFunc(Saturate(n, fs), Saturate(n, gs), equal)
}

// endregion

// equal compares two polynomials whose terms are sorted by the same order.
func equal(f, g groebner.Poly) bool {
	return slices.EqualFunc(f, g, func(s, t groebner.Term) bool {
		return s.C.Cmp(t.C) == 0 && slices.Equal(s.E, t.E)
	})
}
