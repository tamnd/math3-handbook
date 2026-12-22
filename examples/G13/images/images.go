// Package images finds the image of an affine map as a finite union of locally closed sets, with the Gröbner bases of A7,
// and it counts the closed points of each degree of a scheme over a finite field.
package images

import (
	"math/big"
	"slices"

	"github.com/tamnd/math3-handbook/examples/A7/groebner"
	"github.com/tamnd/math3-handbook/examples/G13/spec"
)

// This file serves G13, Chapter 5, "Properties of schemes and of morphisms".

// Piece is the locally closed set where all polynomials in Closed vanish and none in Open vanishes. The polynomials have
// exponent vectors for x_1, ..., x_n, y_1, ..., y_m, and only the variables y occur in them.
type Piece struct {
	Closed, Open []groebner.Poly
}

func constant(e []int) bool { return !slices.ContainsFunc(e, func(a int) bool { return a != 0 }) }

// leading returns the leading coefficient of f, not zero, as a polynomial in the first n variables. The terms of f are in
// the lexicographic order, so its terms stand at the beginning.
func leading(n int, f groebner.Poly) groebner.Poly {
	var c groebner.Poly
	for _, t := range f {
		if !slices.Equal(t.E[:n], f[0].E[:n]) {
			break
		}
		e := slices.Clone(t.E)
		clear(e[:n])
		c = append(c, groebner.Term{C: t.C, E: e})
	}
	return c
}

// region image

// Image returns pieces with the union f(V(fs)), where f is the projection to the coordinates after the first n.
func Image(n int, fs []groebner.Poly) []Piece {
	g := groebner.Order(groebner.Lex).Reduced(fs)
	var p Piece
	for _, f := range g {
		c := leading(n, f)
		switch {
		case constant(f[0].E): // the ideal is (1)
			return nil
		case constant(f[0].E[:n]): // f has no x
			p.Closed = append(p.Closed, f)
		case !constant(c[0].E):
			p.Open = append(p.Open, c)
		}
	}
	out := []Piece{p}
	for _, c := range p.Open {
		out = append(out, Image(n, append(slices.Clone(g), c))...)
	}
	return out
}

// endregion

// value returns f(v) in F_p. The denominators in f must not be divisible by p.
func value(f groebner.Poly, v []int, p int) int {
	P := big.NewInt(int64(p))
	s := 0
	for _, t := range f {
		c := new(big.Int).ModInverse(t.C.Denom(), P)
		c.Mul(c, t.C.Num()).Mod(c, P)
		m := int(c.Int64())
		for i, a := range t.E {
			for range a {
				m = m * v[i] % p
			}
		}
		s = (s + m) % p
	}
	return s
}

// Contains reports whether the point y with coordinates in F_p lies in one of the pieces, reduced modulo p. The number of
// the variables x is n.
func Contains(pieces []Piece, n int, y []int, p int) bool {
	v := append(make([]int, n), y...)
	zero := func(f groebner.Poly) bool { return value(f, v, p) == 0 }
	return slices.ContainsFunc(pieces, func(q Piece) bool {
		return !slices.ContainsFunc(q.Open, zero) &&
			!slices.ContainsFunc(q.Closed, func(f groebner.Poly) bool { return !zero(f) })
	})
}

// Monic returns the monic polynomials of degree d over F_p. The coefficient of x^i has the index i.
func Monic(p, d int) [][]int {
	n := 1
	for range d {
		n *= p
	}
	out := make([][]int, n)
	for i := range out {
		g := make([]int, d+1)
		for j, r := 0, i; j < d; j, r = j+1, r/p {
			g[j] = r % p
		}
		g[d] = 1
		out[i] = g
	}
	return out
}

// Irreducible returns the lists of the monic irreducible polynomials over F_p of the degrees 0 to n. The list for the
// degree 0 is empty. It crosses out all products.
func Irreducible(p, n int) [][][]int {
	R := spec.Poly{P: p}
	out := make([][][]int, n+1)
	for d := 1; d <= n; d++ {
		product := map[string]bool{}
		key := func(g []int) string {
			b := make([]byte, len(g))
			for i, c := range g {
				b[i] = byte(c)
			}
			return string(b)
		}
		for a := 1; 2*a <= d; a++ {
			for _, g := range out[a] {
				for _, h := range Monic(p, d-a) {
					product[key(R.Mul(g, h))] = true
				}
			}
		}
		for _, g := range Monic(p, d) {
			if !product[key(g)] {
				out[d] = append(out[d], g)
			}
		}
	}
	return out
}

// Field is a finite field with Q elements, written 0, ..., Q-1. The elements 0 and 1 are the numbers 0 and 1.
type Field struct {
	Q        int
	Add, Mul [][]int
}

// NewField returns the field with p^n elements. The element a stands for the polynomial with the digits of a to the
// base p, modulo an irreducible polynomial of degree n.
func NewField(p, n int) Field {
	R := spec.Poly{P: p}
	g := Irreducible(p, n)[n][0]
	q := len(Monic(p, n))
	digits := func(a int) (f []int) {
		for ; a > 0; a /= p {
			f = append(f, a%p)
		}
		return f
	}
	number := func(f []int) (a int) {
		for i := len(f) - 1; i >= 0; i-- {
			a = a*p + f[i]
		}
		return a
	}
	F := Field{Q: q, Add: make([][]int, q), Mul: make([][]int, q)}
	for a := range q {
		F.Add[a], F.Mul[a] = make([]int, q), make([]int, q)
		for b := range q {
			_, r := R.DivMod(R.Mul(digits(a), digits(b)), g)
			F.Add[a][b], F.Mul[a][b] = number(R.Add(digits(a), digits(b))), number(r)
		}
	}
	return F
}

// region degrees

// Degrees returns the numbers N_1, ..., N_n of the closed points of the degrees 1 to n. The number of the points with
// values in the field with q^i elements is values[i-1].
func Degrees(values []int) []int {
	N := make([]int, len(values))
	for i := range values {
		n, rest := i+1, values[i]
		for d := 1; d < n; d++ {
			if n%d == 0 {
				rest -= d * N[d-1]
			}
		}
		N[i] = rest / n
	}
	return N
}

// endregion
