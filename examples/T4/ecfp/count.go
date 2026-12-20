// Package ecfp counts the points of elliptic curves over F_p and finds the
// orders of points and the structure of the group E(F_p), for T4, Chapter 6.
//
// A curve is a Weierstrass equation [a1, a2, a3, a4, a6] with integer
// coefficients, read modulo p. Count uses the Legendre symbol of T1, Order
// uses baby steps and giant steps in the Hasse interval, and Structure finds
// the two invariants n1 | n2 from the orders of random points.
package ecfp

import (
	"github.com/tamnd/math3-handbook/examples/T1/qres"
)

// Curve holds the coefficients a1, a2, a3, a4, a6 of
// y^2 + a1 xy + a3 y = x^3 + a2 x^2 + a4 x + a6.
type Curve struct {
	A1, A2, A3, A4, A6 int64
}

// Short is the curve y^2 = x^3 + ax + b.
func Short(a, b int64) Curve { return Curve{A4: a, A6: b} }

func mod(a, p int64) int64 {
	a %= p
	if a < 0 {
		a += p
	}
	return a
}

// cubic returns the coefficients of 4x^3 + b2 x^2 + 2 b4 x + b6 modulo p,
// the right side after the change Y = 2y + a1 x + a3.
func (c Curve) cubic(p int64) (c2, c1, c0 int64) {
	b2 := c.A1*c.A1 + 4*c.A2
	b4 := 2*c.A4 + c.A1*c.A3
	b6 := c.A3*c.A3 + 4*c.A6
	return mod(b2, p), mod(2*b4, p), mod(b6, p)
}

// Discriminant is the discriminant of the curve, from b2, b4, b6, b8.
func (c Curve) Discriminant() int64 {
	b2 := c.A1*c.A1 + 4*c.A2
	b4 := 2*c.A4 + c.A1*c.A3
	b6 := c.A3*c.A3 + 4*c.A6
	b8 := c.A1*c.A1*c.A6 + 4*c.A2*c.A6 - c.A1*c.A3*c.A4 + c.A2*c.A3*c.A3 - c.A4*c.A4
	return -b2*b2*b8 - 8*b4*b4*b4 - 27*b6*b6 + 9*b2*b4*b6
}

// Good reports whether p does not divide the discriminant.
func (c Curve) Good(p int64) bool { return mod(c.Discriminant(), p) != 0 }

// region count
// Count is #E(F_p) for a prime p. For odd p, completing the square gives
// (2y + a1 x + a3)^2 = 4x^3 + b2 x^2 + 2 b4 x + b6, so each x adds
// 1 + (f(x)/p) points and #E(F_p) = p + 1 + sum of (f(x)/p). For p = 2 it
// tries the four pairs (x, y).
func (c Curve) Count(p int64) int64 {
	if p == 2 {
		return c.countSmall(p)
	}
	c2, c1, c0 := c.cubic(p)
	n := p + 1
	for x := range p {
		f := mod(((4*x+c2)*x%p+c1)*x+c0, p) // Horner: 4x^3 + c2 x^2 + c1 x + c0
		n += int64(qres.Legendre(uint64(f), uint64(p)))
	}
	return n
}

// endregion

func (c Curve) countSmall(p int64) int64 {
	n := int64(1)
	for x := range p {
		for y := range p {
			l := y*y + c.A1*x*y + c.A3*y
			r := x*x*x + c.A2*x*x + c.A4*x + c.A6
			if mod(l-r, p) == 0 {
				n++
			}
		}
	}
	return n
}

// Trace is a_p = p + 1 - #E(F_p).
func (c Curve) Trace(p int64) int64 { return p + 1 - c.Count(p) }

// Primes lists the primes p <= n by the sieve of Eratosthenes.
func Primes(n int64) []int64 {
	comp := make([]bool, n+1)
	var out []int64
	for i := int64(2); i <= n; i++ {
		if comp[i] {
			continue
		}
		out = append(out, i)
		for j := i * i; j <= n; j += i {
			comp[j] = true
		}
	}
	return out
}

// TraceRow is the trace a_p at one prime p of good reduction.
type TraceRow struct {
	P, A int64
}

// Traces lists a_p for the primes p < n of good reduction. It replaces the
// Legendre symbol by a table of the squares modulo p, which is faster when
// all the x of F_p are needed.
func (c Curve) Traces(n int64) []TraceRow {
	var out []TraceRow
	for _, p := range Primes(n - 1) {
		if !c.Good(p) {
			continue
		}
		if p == 2 {
			out = append(out, TraceRow{2, 3 - c.countSmall(2)})
			continue
		}
		sq := make([]bool, p)
		for y := range p {
			sq[y*y%p] = true
		}
		c2, c1, c0 := c.cubic(p)
		s := int64(0)
		for x := range p {
			f := mod(((4*x+c2)*x%p+c1)*x+c0, p)
			switch {
			case f == 0:
			case sq[f]:
				s++
			default:
				s--
			}
		}
		out = append(out, TraceRow{p, -s}) // #E = p + 1 + s, so a_p = -s
	}
	return out
}
