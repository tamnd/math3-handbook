// Package rcf has the programs of F8 Chapter 6: polynomials in one variable
// with rational coefficients, Sturm chains, the number of real roots in an
// interval, isolating intervals, and the sign table of Cohen and Hormander,
// which decides sentences with one quantifier over each real closed field.
// Chapter 13 uses these functions for cylindrical algebraic decomposition.
package rcf

import (
	"fmt"
	"math/big"
	"strings"
)

// A Poly is a polynomial in one variable x with rational coefficients.
// The entry i is the coefficient of x^i. The last entry is not zero, so the
// zero polynomial is the empty slice. The functions never change a Poly.
type Poly []*big.Rat

// P returns the polynomial c[0] + c[1] x + c[2] x^2 + ... with integer
// coefficients.
func P(c ...int64) Poly {
	p := make(Poly, len(c))
	for i, a := range c {
		p[i] = big.NewRat(a, 1)
	}
	return p.trim()
}

// FromRats returns the polynomial with the coefficients c, lowest first.
func FromRats(c ...*big.Rat) Poly {
	p := make(Poly, len(c))
	for i, a := range c {
		p[i] = new(big.Rat).Set(a)
	}
	return p.trim()
}

func (p Poly) trim() Poly {
	n := len(p)
	for n > 0 && p[n-1].Sign() == 0 {
		n--
	}
	return p[:n]
}

// Deg returns the degree of p, and -1 for the zero polynomial.
func (p Poly) Deg() int { return len(p) - 1 }

// Lead returns the leading coefficient of p, and 0 for the zero polynomial.
func (p Poly) Lead() *big.Rat {
	if len(p) == 0 {
		return new(big.Rat)
	}
	return p[len(p)-1]
}

// Eval returns p(a), computed by Horner's rule.
func (p Poly) Eval(a *big.Rat) *big.Rat {
	v := new(big.Rat)
	for i := len(p) - 1; i >= 0; i-- {
		v.Mul(v, a)
		v.Add(v, p[i])
	}
	return v
}

// SignAt returns the sign of p(a): -1, 0 or 1.
func (p Poly) SignAt(a *big.Rat) int { return p.Eval(a).Sign() }

// SignInf returns the sign of p(x) for all large x if e = 1, and for all
// small x if e = -1. It is the sign of the leading coefficient, changed if
// e = -1 and the degree is odd. It is 0 only for the zero polynomial.
func (p Poly) SignInf(e int) int {
	l := p.Lead().Sign()
	if e < 0 && p.Deg()%2 == 1 {
		return -l
	}
	return l
}

// Add returns p + q.
func (p Poly) Add(q Poly) Poly {
	r := make(Poly, max(len(p), len(q)))
	for i := range r {
		r[i] = new(big.Rat)
		if i < len(p) {
			r[i].Add(r[i], p[i])
		}
		if i < len(q) {
			r[i].Add(r[i], q[i])
		}
	}
	return r.trim()
}

// Scale returns c p.
func (p Poly) Scale(c *big.Rat) Poly {
	r := make(Poly, len(p))
	for i, a := range p {
		r[i] = new(big.Rat).Mul(a, c)
	}
	return r.trim()
}

// Sub returns p - q.
func (p Poly) Sub(q Poly) Poly { return p.Add(q.Scale(big.NewRat(-1, 1))) }

// Mul returns p q.
func (p Poly) Mul(q Poly) Poly {
	if len(p) == 0 || len(q) == 0 {
		return Poly{}
	}
	r := make(Poly, len(p)+len(q)-1)
	for i := range r {
		r[i] = new(big.Rat)
	}
	t := new(big.Rat)
	for i, a := range p {
		for j, b := range q {
			r[i+j].Add(r[i+j], t.Mul(a, b))
		}
	}
	return r.trim()
}

// Deriv returns the derivative p'.
func (p Poly) Deriv() Poly {
	if len(p) <= 1 {
		return Poly{}
	}
	r := make(Poly, len(p)-1)
	for i := range r {
		r[i] = new(big.Rat).Mul(p[i+1], big.NewRat(int64(i+1), 1))
	}
	return r.trim()
}

// DivMod returns s and r with p = s q + r and deg r < deg q. It panics if q
// is the zero polynomial.
func (p Poly) DivMod(q Poly) (s, r Poly) {
	if len(q) == 0 {
		panic("rcf: division by the zero polynomial")
	}
	s = Poly{}
	r = p
	for r.Deg() >= q.Deg() {
		k := r.Deg() - q.Deg()
		m := make(Poly, k+1)
		for i := range m {
			m[i] = new(big.Rat)
		}
		m[k].Quo(r.Lead(), q.Lead())
		s = s.Add(m)
		r = r.Sub(m.Mul(q))
	}
	return s, r
}

// Rem returns the remainder of p after division by q.
func (p Poly) Rem(q Poly) Poly {
	_, r := p.DivMod(q)
	return r
}

// String writes p with the highest power first, as in x^3 - 3x + 1.
func (p Poly) String() string {
	if len(p) == 0 {
		return "0"
	}
	var b strings.Builder
	for i := len(p) - 1; i >= 0; i-- {
		c := p[i]
		if c.Sign() == 0 {
			continue
		}
		switch {
		case b.Len() == 0 && c.Sign() < 0:
			b.WriteString("-")
		case c.Sign() < 0:
			b.WriteString(" - ")
		case b.Len() > 0:
			b.WriteString(" + ")
		}
		a := new(big.Rat).Abs(c)
		switch {
		case i == 0 || !a.IsInt():
			if i > 0 {
				fmt.Fprintf(&b, "(%s)", a.RatString())
			} else {
				b.WriteString(a.RatString())
			}
		case a.Cmp(big.NewRat(1, 1)) != 0:
			b.WriteString(a.RatString())
		}
		switch {
		case i == 1:
			b.WriteString("x")
		case i > 1:
			fmt.Fprintf(&b, "x^%d", i)
		}
	}
	return b.String()
}
