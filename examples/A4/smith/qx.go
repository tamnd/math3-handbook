package smith

import (
	"fmt"
	"math/big"
	"strings"
)

// Poly is a polynomial with rational coefficients, the coefficient of x^i at
// index i. The zero polynomial has no coefficients, and the last coefficient
// of any other polynomial is not zero.
type Poly []*big.Rat

func trim(p Poly) Poly {
	n := len(p)
	for n > 0 && p[n-1].Sign() == 0 {
		n--
	}
	return p[:n]
}

// P builds a polynomial from integer coefficients, the constant term first.
func P(c ...int64) Poly {
	p := make(Poly, len(c))
	for i, v := range c {
		p[i] = new(big.Rat).SetInt64(v)
	}
	return trim(p)
}

// Deg is the degree of p, and -1 for the zero polynomial.
func (p Poly) Deg() int { return len(p) - 1 }

func (p Poly) coeff(i int) *big.Rat {
	if i < len(p) {
		return p[i]
	}
	return new(big.Rat)
}

// QX is the ring Q[x], with the elements Poly.
type QX struct{}

func (QX) Zero() Poly          { return Poly{} }
func (QX) One() Poly           { return P(1) }
func (QX) IsZero(a Poly) bool  { return len(a) == 0 }
func (QX) Less(a, b Poly) bool { return a.Deg() < b.Deg() }

func (QX) Equal(a, b Poly) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if a[i].Cmp(b[i]) != 0 {
			return false
		}
	}
	return true
}

func (QX) Add(a, b Poly) Poly {
	n := max(len(a), len(b))
	s := make(Poly, n)
	for i := range s {
		s[i] = new(big.Rat).Add(a.coeff(i), b.coeff(i))
	}
	return trim(s)
}

func (QX) Sub(a, b Poly) Poly {
	n := max(len(a), len(b))
	s := make(Poly, n)
	for i := range s {
		s[i] = new(big.Rat).Sub(a.coeff(i), b.coeff(i))
	}
	return trim(s)
}

func (QX) Mul(a, b Poly) Poly {
	if len(a) == 0 || len(b) == 0 {
		return Poly{}
	}
	s := make(Poly, len(a)+len(b)-1)
	for i := range s {
		s[i] = new(big.Rat)
	}
	t := new(big.Rat)
	for i, u := range a {
		for j, v := range b {
			s[i+j].Add(s[i+j], t.Mul(u, v))
		}
	}
	return trim(s)
}

// DivMod is long division by a nonzero b.
func (QX) DivMod(a, b Poly) (Poly, Poly) {
	if len(b) == 0 {
		panic("smith: division by the zero polynomial")
	}
	r := make(Poly, len(a))
	for i, c := range a {
		r[i] = new(big.Rat).Set(c)
	}
	if len(a) < len(b) {
		return Poly{}, r
	}
	q := make(Poly, len(a)-len(b)+1)
	for i := range q {
		q[i] = new(big.Rat)
	}
	lead := b[len(b)-1]
	t := new(big.Rat)
	for k := len(a) - len(b); k >= 0; k-- {
		c := new(big.Rat).Quo(r[k+len(b)-1], lead)
		q[k] = c
		for j, v := range b {
			r[k+j].Sub(r[k+j], t.Mul(c, v))
		}
	}
	return trim(q), trim(r)
}

func (QX) Normal(a Poly) Poly {
	if len(a) == 0 {
		return P(1)
	}
	return Poly{new(big.Rat).Inv(a[len(a)-1])}
}

func (QX) String(a Poly) string {
	if len(a) == 0 {
		return "0"
	}
	var terms []string
	for i := len(a) - 1; i >= 0; i-- {
		c := a[i]
		if c.Sign() == 0 {
			continue
		}
		s := c.RatString()
		switch {
		case i == 0:
		case s == "1":
			s = ""
		case s == "-1":
			s = "-"
		}
		switch i {
		case 0:
		case 1:
			s += "x"
		default:
			s += fmt.Sprintf("x^%d", i)
		}
		terms = append(terms, s)
	}
	return strings.ReplaceAll(strings.Join(terms, " + "), "+ -", "- ")
}

// CharMatrix returns x I - A for a square matrix A of integers, as a matrix
// over Q[x].
func CharMatrix(a [][]int64) [][]Poly {
	n := len(a)
	m := make([][]Poly, n)
	for i := range m {
		m[i] = make([]Poly, n)
		for j := range m[i] {
			if i == j {
				m[i][j] = P(-a[i][j], 1)
			} else {
				m[i][j] = P(-a[i][j])
			}
		}
	}
	return m
}
