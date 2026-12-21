// Package lseries computes the L-function of an elliptic curve over Q, for
// T4, Chapter 12: the traces a_p for the primes up to 10^6, the
// coefficients a_n, the partial products of Birch and Swinnerton-Dyer, the
// value L(E, s) for real s, the derivatives at s = 1 from the functional
// equation, a check of the functional equation that confirms a conductor
// and a root number, and the canonical height and regulator for the check
// of the conjecture.
//
// A curve is an ecfp.Curve, a Weierstrass equation [a1, a2, a3, a4, a6]
// with integer coefficients. The equation must be minimal, so that a_p at a
// bad prime p is the right local datum: 1 for split multiplicative
// reduction, -1 for nonsplit and 0 for additive.
package lseries

import (
	"github.com/tamnd/math3-handbook/examples/T1/modarith"
	"github.com/tamnd/math3-handbook/examples/T1/qres"
	"github.com/tamnd/math3-handbook/examples/T4/ecfp"
)

// small is the bound below which Trace counts points by Legendre symbols.
const small = 1000

func mod(a, p int64) int64 {
	a %= p
	if a < 0 {
		a += p
	}
	return a
}

// pt is an affine point of y^2 = x^3 + Ax + B over F_p, or O when inf.
type pt struct {
	x, y int64
	inf  bool
}

// short is the curve y^2 = x^3 + Ax + B over F_p, p >= 5.
type short struct{ A, B, p int64 }

func (e short) inv(a int64) int64 {
	v, _ := modarith.Inverse(uint64(a), uint64(e.p))
	return int64(v)
}

func (e short) add(P, Q pt) pt {
	p := e.p
	switch {
	case P.inf:
		return Q
	case Q.inf:
		return P
	}
	var l int64
	if P.x == Q.x {
		if (P.y+Q.y)%p == 0 {
			return pt{inf: true}
		}
		l = (3*P.x%p*P.x + e.A) % p * e.inv(2*P.y%p) % p
	} else {
		l = mod(Q.y-P.y, p) * e.inv(mod(Q.x-P.x, p)) % p
	}
	x := mod(l*l-P.x-Q.x, p)
	return pt{x: x, y: mod(l*(P.x-x)-P.y, p)}
}

func (e short) mul(m int64, P pt) pt {
	if m < 0 {
		m, P = -m, pt{x: P.x, y: mod(-P.y, e.p), inf: P.inf}
	}
	R := pt{inf: true}
	for ; m > 0; m >>= 1 {
		if m&1 == 1 {
			R = e.add(R, P)
		}
		P = e.add(P, P)
	}
	return R
}

// point returns the point of the curve with the least x >= x0, and the
// next x to try.
func (e short) point(x0 int64) (pt, int64) {
	p := e.p
	for x := x0; ; x++ {
		f := mod((x%p*x%p+e.A)%p*(x%p)+e.B, p)
		if y, ok := qres.Sqrt(uint64(f), uint64(p)); ok {
			return pt{x: x % p, y: int64(y)}, x + 1
		}
	}
}

// region bsgs
// multiple returns some m in [lo, hi] with mP = O, or 0 if there is none,
// by baby steps jP for 1 <= j <= s and giant steps of (2s + 1)P.
func (e short) multiple(P pt, lo, hi int64) int64 {
	s := int64(1)
	for s*s < hi-lo+1 {
		s++
	}
	baby := make(map[int64]int64, s) // x(jP) -> j
	J := P
	for j := int64(1); j <= s && !J.inf; j++ {
		baby[J.x] = j
		J = e.add(J, P)
	}
	G := e.mul(2*s+1, P)
	R := e.mul(lo+s, P)
	for c := lo + s; c-s <= hi; c += 2*s + 1 { // here R = cP
		if R.inf {
			return c
		}
		if j, ok := baby[R.x]; ok { // R = jP or R = -jP
			m := c + j
			if Q := e.mul(j, P); Q.y == R.y {
				m = c - j
			}
			if lo <= m && m <= hi {
				return m
			}
		}
		R = e.add(R, G)
	}
	return 0
}

// order returns the order of P, given a multiple m of it.
func (e short) order(P pt, m int64) int64 {
	qs, _ := modarith.Factor(uint64(m))
	for _, q := range qs {
		for m%int64(q) == 0 && e.mul(m/int64(q), P).inf {
			m /= int64(q)
		}
	}
	return m
}

// endregion

// region trace
// Trace returns a_p = p + 1 - #E(F_p) for a prime p. Below 1000, and at the
// primes of bad reduction, it counts the points of the cubic by Legendre
// symbols with ecfp.Count. Above, it moves to y^2 = x^3 - 27c4 x - 54c6,
// takes the least common multiple L of the orders of some points, and
// stops when one multiple of L lies in the Hasse interval. If ten points
// leave two multiples, it counts.
func Trace(c ecfp.Curve, p int64) int64 {
	if p < small || !c.Good(p) {
		return c.Trace(p)
	}
	b2 := c.A1*c.A1 + 4*c.A2
	b4 := 2*c.A4 + c.A1*c.A3
	b6 := c.A3*c.A3 + 4*c.A6
	c4 := b2*b2 - 24*b4
	c6 := -b2*b2*b2 + 36*b2*b4 - 216*b6
	e := short{A: mod(-27*c4, p), B: mod(-54*c6, p), p: p}
	lo, hi := ecfp.Hasse(p)
	L, x := int64(1), int64(0)
	for range 10 {
		var P pt
		P, x = e.point(x)
		m := e.multiple(P, lo, hi)
		if m == 0 {
			break
		}
		d := e.order(P, m)
		L = L / gcd(L, d) * d
		if first := (lo + L - 1) / L * L; first+L > hi {
			return p + 1 - first // the only multiple of L in [lo, hi]
		}
	}
	return c.Trace(p)
}

// endregion

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}
