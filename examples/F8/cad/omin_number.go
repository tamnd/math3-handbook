package cad

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/F8/rcf"
)

// An Alg is a real algebraic number: the only root of the squarefree
// polynomial Q in the open interval (Lo, Hi), whose ends are no roots of Q.
// A rational number r can also be given by Lo = Hi = r.
type Alg struct {
	Q      rcf.Poly
	Lo, Hi *big.Rat
}

// Rational returns the number r.
func Rational(r *big.Rat) *Alg {
	return &Alg{rcf.FromRats(new(big.Rat).Neg(r), big.NewRat(1, 1)), r, r}
}

func mid(a, b *big.Rat) *big.Rat {
	m := new(big.Rat).Add(a, b)
	return m.Mul(m, big.NewRat(1, 2))
}

// refine cuts the interval of a in half. The number does not change.
func (a *Alg) refine() {
	if a.Lo == a.Hi {
		return
	}
	m := mid(a.Lo, a.Hi)
	switch a.Q.SignAt(m) {
	case 0:
		*a = *Rational(m)
	case a.Q.SignAt(a.Lo):
		a.Lo = m
	default:
		a.Hi = m
	}
}

// Sign returns the sign of p at the number a.
func (a *Alg) Sign(p rcf.Poly) int {
	if a.Lo == a.Hi || p.Deg() < 1 {
		return p.SignAt(a.Lo)
	}
	if g := gcd(p, a.Q); g.Deg() > 0 && rcf.CountRoots(g, a.Lo, a.Hi) == 1 {
		return 0
	}
	for a.Lo != a.Hi && (p.SignAt(a.Lo) == 0 || p.SignAt(a.Hi) == 0 ||
		rcf.CountRoots(p, a.Lo, a.Hi) > 0) {
		a.refine()
	}
	return p.SignAt(a.Hi)
}

// reduce removes from f the leading coefficients that are zero at a, and it
// makes the other coefficients small without a change of their signs at a.
func (a *Alg) reduce(f Poly2) Poly2 {
	r := make(Poly2, len(f))
	for i := range f {
		r[i] = f[i].Rem(a.Q)
	}
	n := len(r)
	for n > 0 && a.Sign(r[n-1]) == 0 {
		n--
	}
	r = r[:n]
	if n == 0 {
		return r
	}
	c := new(big.Rat).Abs(r[n-1].Lead())
	c.Inv(c)
	for i := range r {
		r[i] = r[i].Scale(c)
	}
	return r
}

// rem returns the remainder of f by g at a, up to a positive factor.
func (a *Alg) rem(f, g Poly2) Poly2 {
	for len(f) >= len(g) {
		c := g.lead()
		f = a.reduce(sub(c.Mul(c), f, c.Mul(f.lead()), len(f)-len(g), g))
	}
	return f
}

// gcd returns the gcd of f(a, y) and g(a, y), up to a constant factor.
func (a *Alg) gcd(f, g Poly2) Poly2 {
	f, g = a.reduce(f), a.reduce(g)
	for len(g) > 0 {
		f, g = g, a.rem(f, g)
	}
	return f
}

// region chain
// chain returns the Sturm chain of the polynomial f(a, y).
func (a *Alg) chain(f Poly2) []Poly2 {
	f = a.reduce(f)
	c := []Poly2{f}
	for g := a.reduce(f.deriv()); len(g) > 0; {
		c = append(c, g)
		f, g = g, sub(rcf.P(-1), a.rem(f, g), nil, 0, nil)
	}
	return c
}

// endregion

// changes returns the number of changes of sign of the chain at y.
func (a *Alg) changes(c []Poly2, y *big.Rat) int {
	s := make([]int, len(c))
	for i, f := range c {
		s[i] = a.Sign(f.at(y))
	}
	return rcf.Changes(s)
}

// count returns the number of roots of f(a, y) between the numbers u and v,
// which are no roots.
func (a *Alg) count(f Poly2, u, v *big.Rat) int {
	if f = a.reduce(f); len(f) < 2 {
		return 0
	}
	c := a.chain(f)
	return a.changes(c, u) - a.changes(c, v)
}

// roots returns isolating intervals for the roots of f(a, y), in order. The
// first and the last entry of the result are numbers below and above all roots.
func (a *Alg) roots(f Poly2) (lo *big.Rat, iv []rcf.Interval, hi *big.Rat) {
	f = a.reduce(f)
	c := a.chain(f)
	low, high := make([]int, len(c)), make([]int, len(c))
	for i, g := range c {
		high[i] = a.Sign(g.lead())
		low[i] = high[i] * (1 - 2*(g.deg()%2))
	}
	all := rcf.Changes(low) - rcf.Changes(high)
	hi = big.NewRat(1, 1)
	for {
		lo = new(big.Rat).Neg(hi)
		if a.Sign(f.at(lo)) != 0 && a.Sign(f.at(hi)) != 0 &&
			a.changes(c, lo)-a.changes(c, hi) == all {
			break
		}
		hi = new(big.Rat).Add(hi, hi)
	}
	var split func(u, v *big.Rat, n int)
	split = func(u, v *big.Rat, n int) {
		if n == 0 {
			return
		}
		if n == 1 {
			iv = append(iv, rcf.Interval{Lo: u, Hi: v})
			return
		}
		m := a.between(f, u, v)
		k := a.changes(c, u) - a.changes(c, m)
		split(u, m, k)
		split(m, v, n-k)
	}
	split(lo, hi, all)
	return lo, iv, hi
}

// between returns a number between u and v that is no root of f(a, y).
func (a *Alg) between(f Poly2, u, v *big.Rat) *big.Rat {
	m := mid(u, v)
	for a.Sign(f.at(m)) == 0 {
		m = mid(u, m)
	}
	return m
}

// signAtRoot returns the sign of p(a, y), where y is the only root of f(a, y)
// in the interval iv.
func (a *Alg) signAtRoot(p, f Poly2, iv rcf.Interval) int {
	if p = a.reduce(p); len(p) == 0 {
		return 0
	}
	if a.count(a.gcd(p, f), iv.Lo, iv.Hi) == 1 {
		return 0
	}
	u, v := iv.Lo, iv.Hi
	for a.Sign(p.at(u)) == 0 || a.Sign(p.at(v)) == 0 || a.count(p, u, v) > 0 {
		if m := a.between(f, u, v); a.count(f, u, m) == 1 {
			v = m
		} else {
			u = m
		}
	}
	return a.Sign(p.at(u))
}
