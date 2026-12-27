// Package analyticsets holds the programs of N15 Chapter 8: equations of the
// projections of curves, resultants and discriminants, and numbers of sheets,
// all with exact rational coefficients.
package analyticsets

import (
	"fmt"
	"math/big"
	"strings"
)

// Poly is a polynomial in x: Poly[i] is the coefficient of x^i.
type Poly []*big.Rat

// P returns the polynomial with the given integer coefficients.
func P(c ...int64) Poly {
	p := make(Poly, len(c))
	for i, v := range c {
		p[i] = big.NewRat(v, 1)
	}
	return p
}

// Mono returns c x^e.
func Mono(c int64, e int) Poly {
	p := make(Poly, e+1)
	for i := range p {
		p[i] = new(big.Rat)
	}
	p[e].SetInt64(c)
	return p
}

func (p Poly) trim() Poly {
	for len(p) > 0 && p[len(p)-1].Sign() == 0 {
		p = p[:len(p)-1]
	}
	return p
}

// Plus returns p + c q for a rational number c.
func (p Poly) Plus(q Poly, c *big.Rat) Poly {
	r := make(Poly, max(len(p), len(q)))
	for i := range r {
		r[i] = new(big.Rat)
		if i < len(p) {
			r[i].Set(p[i])
		}
		if i < len(q) {
			r[i].Add(r[i], new(big.Rat).Mul(c, q[i]))
		}
	}
	return r.trim()
}

// Times returns p q.
func (p Poly) Times(q Poly) Poly {
	if len(p) == 0 || len(q) == 0 {
		return nil
	}
	r := Mono(0, len(p)+len(q)-2)
	for i, a := range p {
		for j, b := range q {
			r[i+j].Add(r[i+j], new(big.Rat).Mul(a, b))
		}
	}
	return r.trim()
}

// String writes the terms from the highest power down, such as -27 x^8.
func (p Poly) String() string {
	var s []string
	for i := len(p) - 1; i >= 0; i-- {
		if p[i].Sign() != 0 {
			s = append(s, fmt.Sprintf("%s x^%d", p[i].RatString(), i))
		}
	}
	if len(s) == 0 {
		return "0"
	}
	return strings.Join(s, " + ")
}
