// Package places computes at several places of a field at once. It finds a
// rational number near given numbers at given primes and on the real line, and
// it finds the orders of a rational function over a finite prime field, for
// Chapter 1 of T5.
package places

import (
	"fmt"
	"math/big"
)

// region approximate

// Cond asks for |x - A|_P <= P^-K with a prime P and K >= 1.
type Cond struct {
	P int64
	A *big.Rat
	K int
}

// Approximate returns a rational number x that satisfies all conditions, for
// different primes, and |x - a| <= eps on the real line, for eps > 0.
func Approximate(conds []Cond, a, eps *big.Rat) *big.Rat {
	d := big.NewInt(1) // d times each c.A has no c.P in the denominator
	for _, c := range conds {
		d.Mul(d, pow(c.P, order(c.A.Denom(), c.P)))
	}
	dr := new(big.Rat).SetInt(d)
	n, m := big.NewInt(0), big.NewInt(1) // d*x = n mod m is the congruence so far
	for _, c := range conds {
		q := pow(c.P, c.K+order(d, c.P))
		y := new(big.Rat).Mul(dr, c.A)
		u := new(big.Int).Sub(new(big.Int).Mul(y.Num(), inverse(y.Denom(), q)), n)
		u.Mod(u.Mul(u, inverse(m, q)), q)
		n.Add(n, u.Mul(u, m))
		m.Mul(m, q)
	}
	// the fractions l/e with l = n mod m have the distance m/e <= 2*eps*d
	half := new(big.Rat).Quo(big.NewRat(1, 2), new(big.Rat).Mul(eps, dr))
	e := ceil(half)
	e.Add(e.Mul(e, m), big.NewInt(1)) // e = 1 mod m
	w := new(big.Rat).Mul(new(big.Rat).Mul(a, dr), new(big.Rat).SetInt(e))
	w.Quo(w.Sub(w, new(big.Rat).SetInt(n)), new(big.Rat).SetInt(m))
	l := nearest(w)
	l.Add(l.Mul(l, m), n)
	return new(big.Rat).SetFrac(l, e.Mul(e, d))
}

// endregion

func pow(p int64, n int) *big.Int {
	return new(big.Int).Exp(big.NewInt(p), big.NewInt(int64(n)), nil)
}

// order returns the exponent of p in n, for n != 0.
func order(n *big.Int, p int64) int {
	k, q, r := 0, new(big.Int).Set(n), new(big.Int)
	for bp := big.NewInt(p); ; k++ {
		if q.QuoRem(q, bp, r); r.Sign() != 0 {
			return k
		}
	}
}

// inverse returns the inverse of a modulo q, and 0 for q = 1.
func inverse(a, q *big.Int) *big.Int {
	if q.Cmp(big.NewInt(1)) == 0 {
		return new(big.Int)
	}
	return new(big.Int).ModInverse(new(big.Int).Mod(a, q), q)
}

// nearest returns an integer nearest to x.
func nearest(x *big.Rat) *big.Int {
	y := new(big.Rat).Add(x, big.NewRat(1, 2))
	return new(big.Int).Div(y.Num(), y.Denom()) // rounds down, the denominator is positive
}

func ceil(x *big.Rat) *big.Int {
	z := new(big.Int).Neg(x.Num())
	return z.Neg(z.Div(z, x.Denom()))
}

// OrderRat returns the order of the rational number x != 0 at the prime p.
func OrderRat(x *big.Rat, p int64) int { return order(x.Num(), p) - order(x.Denom(), p) }

// Poly is a polynomial over the field with p elements. The coefficient of t^i
// is at index i, it lies in 0, ..., p-1, and the last one is not 0.
type Poly []int

func trim(g Poly) Poly {
	for len(g) > 0 && g[len(g)-1] == 0 {
		g = g[:len(g)-1]
	}
	return g
}

// Mul returns g*h modulo p.
func Mul(g, h Poly, p int) Poly {
	if len(g) == 0 || len(h) == 0 {
		return nil
	}
	f := make(Poly, len(g)+len(h)-1)
	for i, a := range g {
		for j, b := range h {
			f[i+j] = (f[i+j] + a*b) % p
		}
	}
	return trim(f)
}

// divmod returns the quotient and the remainder of g by the monic polynomial q.
func divmod(g, q Poly, p int) (quo, rem Poly) {
	r, n := append(Poly{}, g...), len(q)-1
	if len(r) <= n {
		return nil, r
	}
	quo = make(Poly, len(r)-n)
	for i := len(r) - 1; i >= n; i-- {
		c := r[i]
		quo[i-n] = c
		for j, b := range q {
			r[i-n+j] = ((r[i-n+j]-c*b)%p + p) % p
		}
	}
	return quo, trim(r)
}

// monic returns the monic polynomial of degree d whose lower coefficients are
// the digits of k in base p. It returns nil if k has more than d digits.
func monic(d, k, p int) Poly {
	g := make(Poly, d+1)
	for i := 0; i < d; i++ {
		g[i], k = k%p, k/p
	}
	if g[d] = 1; k > 0 {
		return nil
	}
	return g
}

// region orders

// Place is a place of F_p(t) with the order of a function there. The place at
// infinity has P = nil and the degree 1.
type Place struct {
	P        Poly
	Deg, Ord int
}

// Factor returns the monic irreducible factors of g != 0 with their exponents.
func Factor(g Poly, p int) []Place {
	var places []Place
	for d := 1; 2*d < len(g); d++ { // while 2d <= deg g
		for k := 0; ; k++ {
			q := monic(d, k, p)
			if q == nil {
				break
			}
			n := 0
			for quo, r := divmod(g, q, p); len(r) == 0; quo, r = divmod(g, q, p) {
				g, n = quo, n+1
			}
			if n > 0 {
				places = append(places, Place{q, d, n})
			}
		}
	}
	if len(g) > 1 { // no factor of degree <= deg(g)/2 is left
		c := inverseMod(g[len(g)-1], p)
		places = append(places, Place{Mul(g, Poly{c}, p), len(g) - 1, 1})
	}
	return places
}

// endregion

// Orders returns the places where g/h has an order different from 0.
func Orders(g, h Poly, p int) []Place {
	all := Factor(g, p)
	for _, b := range Factor(h, p) {
		b.Ord = -b.Ord
		all = append(all, b)
	}
	var places []Place
	at := map[string]int{}
	for _, b := range append(all, Place{nil, 1, len(h) - len(g)}) {
		key := fmt.Sprint(b.P)
		if i, ok := at[key]; ok {
			places[i].Ord += b.Ord
		} else {
			at[key] = len(places)
			places = append(places, b)
		}
	}
	return nonzero(places)
}

func nonzero(places []Place) []Place {
	var out []Place
	for _, b := range places {
		if b.Ord != 0 {
			out = append(out, b)
		}
	}
	return out
}

// inverseMod returns the inverse of a modulo the prime p.
func inverseMod(a, p int) int {
	x := 1
	for i := 0; i < p-2; i++ {
		x = x * a % p
	}
	return x
}
