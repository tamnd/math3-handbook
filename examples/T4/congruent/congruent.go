// Package congruent works with congruent numbers for T4, Chapter 11. A
// positive integer n is congruent when it is the area of a right triangle
// with rational sides. Point and Triangle pass between such triangles and
// the points of the curve E_n : y^2 = x^3 - n^2 x, Search looks for points of
// small height on E_n, and Counts computes the counts of ternary forms in
// Tunnell's theorem.
package congruent

import (
	"errors"
	"math/big"
)

// Triangle is a triple (A, B, C) of rationals with A^2 + B^2 = C^2. The
// signs are free, so a triangle with sides |A|, |B|, |C| has eight triples.
type Triangle struct {
	A, B, C *big.Rat
}

// ErrNotTriangle reports a triple that is not a right triangle of area n
// with a != c, or a point with y = 0.
var ErrNotTriangle = errors.New("congruent: not a right triangle of area n with c != a")

func rat(n int64) *big.Rat { return big.NewRat(n, 1) }

func mul(a, b *big.Rat) *big.Rat { return new(big.Rat).Mul(a, b) }

func add(a, b *big.Rat) *big.Rat { return new(big.Rat).Add(a, b) }

func sub(a, b *big.Rat) *big.Rat { return new(big.Rat).Sub(a, b) }

func quo(a, b *big.Rat) *big.Rat { return new(big.Rat).Quo(a, b) }

// Valid reports whether a^2 + b^2 = c^2 and ab = 2n.
func (t Triangle) Valid(n int64) bool {
	lhs := add(mul(t.A, t.A), mul(t.B, t.B))
	return lhs.Cmp(mul(t.C, t.C)) == 0 && mul(t.A, t.B).Cmp(rat(2*n)) == 0
}

// region triangle
// Point maps a triple with a^2 + b^2 = c^2, ab = 2n and c != a to the point
// (nb/(c - a), 2n^2/(c - a)) of E_n.
func Point(n int64, t Triangle) (x, y *big.Rat, err error) {
	if !t.Valid(n) || t.A.Cmp(t.C) == 0 {
		return nil, nil, ErrNotTriangle
	}
	d := sub(t.C, t.A)
	return quo(mul(rat(n), t.B), d), quo(rat(2*n*n), d), nil
}

// ToTriangle maps a point (x, y) of E_n with y != 0 to the triple
// ((x^2 - n^2)/y, 2nx/y, (x^2 + n^2)/y).
func ToTriangle(n int64, x, y *big.Rat) (Triangle, error) {
	if y.Sign() == 0 {
		return Triangle{}, ErrNotTriangle
	}
	x2, n2 := mul(x, x), rat(n*n)
	return Triangle{quo(sub(x2, n2), y), quo(mul(rat(2*n), x), y), quo(add(x2, n2), y)}, nil
}

// endregion

// Positive returns the triangle with sides |a|, |b|, |c|, the shorter leg
// first.
func (t Triangle) Positive() Triangle {
	a, b, c := new(big.Rat).Abs(t.A), new(big.Rat).Abs(t.B), new(big.Rat).Abs(t.C)
	if a.Cmp(b) > 0 {
		a, b = b, a
	}
	return Triangle{a, b, c}
}

// OnCurve reports whether (x, y) lies on E_n.
func OnCurve(n int64, x, y *big.Rat) bool {
	rhs := sub(mul(x, mul(x, x)), mul(rat(n*n), x))
	return mul(y, y).Cmp(rhs) == 0
}
