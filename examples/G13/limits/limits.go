// Package limits finds limits of moving points of projective space: at t = 0 for a point over k((t)), and at a prime p
// for a point over Q.
package limits

import (
	"math"
	"math/big"
)

// This file serves G13, Chapter 6, "Separated and proper morphisms, the valuative criteria".

// Laurent is a Laurent polynomial over Q: the coefficient of t^e is stored at e.
type Laurent map[int]*big.Rat

// region limit

// Limit returns the limit at t = 0 of the point (f[0] : ... : f[n]). Not all f[i] are 0.
func Limit(f []Laurent) []*big.Rat {
	m := math.MaxInt
	for _, g := range f {
		for e, c := range g {
			if c.Sign() != 0 {
				m = min(m, e)
			}
		}
	}
	p := make([]*big.Rat, len(f))
	for i, g := range f {
		p[i] = new(big.Rat)
		if c, ok := g[m]; ok {
			p[i].Set(c)
		}
	}
	return p
}

// endregion

// region reduce

// Reduce returns the reduction modulo the prime p of the point (a[0] : ... : a[n]). Not all a[i] are 0.
func Reduce(a []*big.Rat, p *big.Int) []*big.Int {
	m := math.MaxInt
	for _, x := range a {
		if x.Sign() != 0 {
			m = min(m, Order(x, p))
		}
	}
	r := make([]*big.Int, len(a))
	for i, x := range a {
		r[i] = new(big.Int)
		if x.Sign() != 0 && Order(x, p) == m {
			u, v := unit(x.Num(), p), unit(x.Denom(), p)
			r[i].Mul(u, v.ModInverse(v, p)).Mod(r[i], p)
		}
	}
	return r
}

// endregion

// split writes z = p^e u with u prime to p, for z not 0.
func split(z, p *big.Int) (e int, u *big.Int) {
	u = new(big.Int).Set(z)
	q, r := new(big.Int), new(big.Int)
	for {
		if q.QuoRem(u, p, r); r.Sign() != 0 {
			return e, u
		}
		u.Set(q)
		e++
	}
}

func unit(z, p *big.Int) *big.Int {
	_, u := split(z, p)
	return u
}

// Order returns the p-adic value of x, for x not 0.
func Order(x *big.Rat, p *big.Int) int {
	a, _ := split(x.Num(), p)
	b, _ := split(x.Denom(), p)
	return a - b
}

// region primitive

// Primitive returns integers without a common factor that give the same point of projective space over Q as a.
func Primitive(a []*big.Rat) []*big.Int {
	d, g := big.NewInt(1), new(big.Int)
	for _, x := range a { // d becomes a common denominator
		d.Mul(d, new(big.Int).Div(x.Denom(), new(big.Int).GCD(nil, nil, d, x.Denom())))
	}
	z := make([]*big.Int, len(a))
	for i, x := range a {
		z[i] = new(big.Int).Mul(x.Num(), new(big.Int).Div(d, x.Denom()))
		g.GCD(nil, nil, g, new(big.Int).Abs(z[i]))
	}
	for i := range z {
		z[i].Quo(z[i], g)
	}
	return z
}

// endregion
