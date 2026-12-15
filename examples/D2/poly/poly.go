// Package poly holds polynomials in one variable with big integer
// coefficients, for the generating polynomials of D2. Chapter 3 builds it for
// the distributions of permutation statistics; later chapters use it for
// q-analogues and for the polynomials of partitions and of graphs.
package poly

import (
	"fmt"
	"math/big"
	"strings"
)

// Poly is a polynomial with integer coefficients. The entry p[i] is the
// coefficient of x^i. The zero polynomial is the empty slice, and the
// functions of this package return polynomials without trailing zeros.
type Poly []*big.Int

// New returns the polynomial c[0] + c[1] x + c[2] x^2 + ...
func New(c ...int64) Poly {
	p := make(Poly, len(c))
	for i, x := range c {
		p[i] = big.NewInt(x)
	}
	return p.trim()
}

// Monomial returns c x^k.
func Monomial(c int64, k int) Poly {
	p := make(Poly, k+1)
	for i := range p {
		p[i] = new(big.Int)
	}
	p[k].SetInt64(c)
	return p.trim()
}

// trim removes the trailing zero coefficients.
func (p Poly) trim() Poly {
	n := len(p)
	for n > 0 && p[n-1].Sign() == 0 {
		n--
	}
	return p[:n]
}

// Deg returns the degree of p, and -1 for the zero polynomial.
func (p Poly) Deg() int { return len(p.trim()) - 1 }

// Coeff returns the coefficient of x^k, which is 0 beyond the degree.
func (p Poly) Coeff(k int) *big.Int {
	if k < 0 || k >= len(p) {
		return new(big.Int)
	}
	return new(big.Int).Set(p[k])
}

// Add returns p + q.
func Add(p, q Poly) Poly {
	if len(p) < len(q) {
		p, q = q, p
	}
	r := make(Poly, len(p))
	for i := range p {
		r[i] = new(big.Int).Set(p[i])
		if i < len(q) {
			r[i].Add(r[i], q[i])
		}
	}
	return r.trim()
}

// Scale returns c p.
func Scale(c *big.Int, p Poly) Poly {
	r := make(Poly, len(p))
	for i := range p {
		r[i] = new(big.Int).Mul(c, p[i])
	}
	return r.trim()
}

// Mul returns the product p q.
func Mul(p, q Poly) Poly {
	if len(p) == 0 || len(q) == 0 {
		return Poly{}
	}
	// region mul
	r := make(Poly, len(p)+len(q)-1)
	for k := range r {
		r[k] = new(big.Int)
	}
	t := new(big.Int)
	for i := range p {
		for j := range q { // the term x^i times x^j adds to x^(i+j)
			r[i+j].Add(r[i+j], t.Mul(p[i], q[j]))
		}
	}
	// endregion
	return r.trim()
}

// Prod returns the product of the polynomials, and 1 for none.
func Prod(ps ...Poly) Poly {
	r := New(1)
	for _, p := range ps {
		r = Mul(r, p)
	}
	return r
}

// Eval returns p(x), by Horner's rule.
func (p Poly) Eval(x *big.Int) *big.Int {
	r := new(big.Int)
	for i := len(p) - 1; i >= 0; i-- {
		r.Mul(r, x)
		r.Add(r, p[i])
	}
	return r
}

// DivMonic divides p by a monic polynomial d, with leading coefficient 1,
// and returns the quotient and the remainder, with deg r < deg d. It panics
// when d is not monic.
func DivMonic(p, d Poly) (q, r Poly) {
	d = d.trim()
	m := len(d) - 1
	if m < 0 || d[m].Cmp(big.NewInt(1)) != 0 {
		panic("poly: the divisor is not monic")
	}
	r = Add(p, Poly{})
	if len(r) <= m {
		return Poly{}, r
	}
	q = make(Poly, len(r)-m)
	for k := len(r) - 1; k >= m; k-- {
		c := new(big.Int).Set(r[k]) // the next coefficient of the quotient
		q[k-m] = c
		for i := 0; i <= m; i++ {
			r[k-m+i].Sub(r[k-m+i], new(big.Int).Mul(c, d[i]))
		}
	}
	return q.trim(), r.trim()
}

// Equal reports whether p and q are the same polynomial.
func Equal(p, q Poly) bool {
	p, q = p.trim(), q.trim()
	if len(p) != len(q) {
		return false
	}
	for i := range p {
		if p[i].Cmp(q[i]) != 0 {
			return false
		}
	}
	return true
}

// String writes p with the variable x, highest power first, as in
// "x^3 + 3x^2 + 2x" or "-x + 1".
func (p Poly) String() string { return p.Format("x") }

// Format writes p with the given name for the variable.
func (p Poly) Format(v string) string {
	p = p.trim()
	if len(p) == 0 {
		return "0"
	}
	var b strings.Builder
	for i := len(p) - 1; i >= 0; i-- {
		c := p[i]
		if c.Sign() == 0 {
			continue
		}
		a := new(big.Int).Abs(c)
		switch {
		case b.Len() == 0 && c.Sign() < 0:
			b.WriteString("-")
		case b.Len() > 0 && c.Sign() < 0:
			b.WriteString(" - ")
		case b.Len() > 0:
			b.WriteString(" + ")
		}
		if i == 0 || a.Cmp(big.NewInt(1)) != 0 {
			b.WriteString(a.String())
		}
		switch {
		case i == 1:
			b.WriteString(v)
		case i > 1:
			fmt.Fprintf(&b, "%s^%d", v, i)
		}
	}
	return b.String()
}
