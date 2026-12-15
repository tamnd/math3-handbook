// Package poly computes with polynomials over the rational numbers, for
// A2, Chapter 5: division with remainder, Euclid's algorithm and the
// coefficients of Bézout. Chapters 6 and 7 build on it.
package poly

import (
	"fmt"
	"math/big"
	"strings"
)

// Poly is a polynomial with rational coefficients. Entry i is the
// coefficient of x^i. A Poly made by this package has no zero leading
// coefficient, and the zero polynomial is the empty slice.
type Poly []*big.Rat

// New returns the polynomial c[0] + c[1] x + ... with integer coefficients.
func New(c ...int64) Poly {
	p := make(Poly, len(c))
	for i, v := range c {
		p[i] = big.NewRat(v, 1)
	}
	return p.trim()
}

// FromRats returns the polynomial with the coefficients c, copied.
func FromRats(c []*big.Rat) Poly {
	p := make(Poly, len(c))
	for i, v := range c {
		p[i] = new(big.Rat).Set(v)
	}
	return p.trim()
}

// X returns the polynomial x - a.
func X(a *big.Rat) Poly {
	return Poly{new(big.Rat).Neg(a), big.NewRat(1, 1)}.trim()
}

func (p Poly) trim() Poly {
	n := len(p)
	for n > 0 && p[n-1].Sign() == 0 {
		n--
	}
	return p[:n]
}

// Degree returns the degree of p, and -1 for the zero polynomial.
func (p Poly) Degree() int { return len(p.trim()) - 1 }

// IsZero reports whether p is the zero polynomial.
func (p Poly) IsZero() bool { return p.Degree() < 0 }

// Lead returns the leading coefficient of p, and 0 for the zero polynomial.
func (p Poly) Lead() *big.Rat {
	p = p.trim()
	if len(p) == 0 {
		return new(big.Rat)
	}
	return new(big.Rat).Set(p[len(p)-1])
}

// Coeff returns the coefficient of x^i.
func (p Poly) Coeff(i int) *big.Rat {
	if i < 0 || i >= len(p) {
		return new(big.Rat)
	}
	return new(big.Rat).Set(p[i])
}

// Add returns p + q.
func Add(p, q Poly) Poly {
	n := max(len(p), len(q))
	r := make(Poly, n)
	for i := range r {
		r[i] = new(big.Rat).Add(p.Coeff(i), q.Coeff(i))
	}
	return r.trim()
}

// Scale returns c p.
func Scale(c *big.Rat, p Poly) Poly {
	r := make(Poly, len(p))
	for i := range p {
		r[i] = new(big.Rat).Mul(c, p[i])
	}
	return r.trim()
}

// Sub returns p - q.
func Sub(p, q Poly) Poly { return Add(p, Scale(big.NewRat(-1, 1), q)) }

// Mul returns p q.
func Mul(p, q Poly) Poly {
	if p.IsZero() || q.IsZero() {
		return Poly{}
	}
	r := make(Poly, len(p)+len(q)-1)
	for i := range r {
		r[i] = new(big.Rat)
	}
	t := new(big.Rat)
	for i := range p {
		for j := range q {
			r[i+j].Add(r[i+j], t.Mul(p[i], q[j]))
		}
	}
	return r.trim()
}

// Monic returns p divided by its leading coefficient. The zero polynomial
// stays zero.
func Monic(p Poly) Poly {
	if p.IsZero() {
		return Poly{}
	}
	return Scale(new(big.Rat).Inv(p.Lead()), p)
}

// Equal reports whether p and q are the same polynomial.
func Equal(p, q Poly) bool { return Sub(p, q).IsZero() }

// Eval returns p(a), by Horner's rule.
func (p Poly) Eval(a *big.Rat) *big.Rat {
	s := new(big.Rat)
	for i := len(p) - 1; i >= 0; i-- {
		s.Mul(s, a)
		s.Add(s, p[i])
	}
	return s
}

// DivMod returns the quotient q and the remainder r of a by b, with
// a = q b + r and deg r < deg b. It panics when b is zero.
func DivMod(a, b Poly) (q, r Poly) {
	b = b.trim()
	if len(b) == 0 {
		panic("poly: division by the zero polynomial")
	}
	// region divmod
	r = FromRats(a)
	n := b.Degree()
	q = make(Poly, max(r.Degree()-n+1, 0))
	for i := range q {
		q[i] = new(big.Rat)
	}
	inv := new(big.Rat).Inv(b[n])
	for r.Degree() >= n {
		k := r.Degree() - n                  // the next term of q is c x^k
		c := new(big.Rat).Mul(r.Lead(), inv) // it cancels the leading term of r
		q[k] = c
		for i := 0; i <= n; i++ {
			r[i+k].Sub(r[i+k], new(big.Rat).Mul(c, b[i]))
		}
		r = r.trim()
	}
	return q.trim(), r
	// endregion
}

// GCD returns the monic greatest common divisor of a and b, by Euclid's
// algorithm. The gcd of two zero polynomials is zero.
func GCD(a, b Poly) Poly {
	g, _, _ := ExtGCD(a, b)
	return g
}

// ExtGCD returns the monic gcd g of a and b with polynomials s and t for
// which s a + t b = g, the identity of Bézout.
func ExtGCD(a, b Poly) (g, s, t Poly) {
	// region gcd
	r0, r1 := FromRats(a), FromRats(b)
	s0, s1 := New(1), Poly{} // invariant: r0 = s0 a + t0 b
	t0, t1 := Poly{}, New(1) // and r1 = s1 a + t1 b
	for !r1.IsZero() {
		q, r := DivMod(r0, r1)
		r0, r1 = r1, r
		s0, s1 = s1, Sub(s0, Mul(q, s1))
		t0, t1 = t1, Sub(t0, Mul(q, t1))
	}
	if r0.IsZero() {
		return Poly{}, Poly{}, Poly{}
	}
	c := new(big.Rat).Inv(r0.Lead()) // make the gcd monic
	return Scale(c, r0), Scale(c, s0), Scale(c, t0)
	// endregion
}

// Remainders returns the degrees of the remainders of Euclid's algorithm
// on a and b, starting with the degrees of a and b.
func Remainders(a, b Poly) []int {
	d := []int{a.Degree(), b.Degree()}
	for !b.IsZero() {
		_, r := DivMod(a, b)
		a, b = b, r
		d = append(d, r.Degree())
	}
	return d
}

// LCM returns the monic least common multiple of a and b.
func LCM(a, b Poly) Poly {
	if a.IsZero() || b.IsZero() {
		return Poly{}
	}
	q, _ := DivMod(Mul(a, b), GCD(a, b))
	return Monic(q)
}

// String writes p with the variable x, as "x^3 - 2x + 1/2".
func (p Poly) String() string {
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
		a := new(big.Rat).Abs(c)
		switch {
		case b.Len() == 0 && c.Sign() < 0:
			b.WriteString("-")
		case b.Len() > 0 && c.Sign() < 0:
			b.WriteString(" - ")
		case b.Len() > 0:
			b.WriteString(" + ")
		}
		one := a.Cmp(big.NewRat(1, 1)) == 0
		if !one || i == 0 {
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
