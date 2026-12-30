// Package density has the programs of A18 Chapter 5. It finds the element of the Weyl algebra A_1(Q) of least order
// that sends x^0, ..., x^m to prescribed polynomials, it tests finite rings for the property x^n = x and for
// commutativity, it follows the two operators of the chapter that make the free algebra on two letters act on a
// space with a countable basis, and it checks the small facts that the figures of the chapter use.
package density

import (
	"fmt"
	"math/big"
	"strings"
)

// Poly is a polynomial in x with rational coefficients: Poly[i] is the coefficient of x^i. The zero polynomial is
// the empty slice, and a nonzero polynomial has a nonzero last coefficient.
type Poly []*big.Rat

func trim(f Poly) Poly {
	n := len(f)
	for n > 0 && f[n-1].Sign() == 0 {
		n--
	}
	return f[:n]
}

// P builds a polynomial from integer coefficients, constant term first.
func P(c ...int64) Poly {
	f := make(Poly, len(c))
	for i, v := range c {
		f[i] = big.NewRat(v, 1)
	}
	return trim(f)
}

// Mono is the monomial c x^k.
func Mono(c *big.Rat, k int) Poly {
	if c.Sign() == 0 {
		return Poly{}
	}
	f := make(Poly, k+1)
	for i := range f {
		f[i] = new(big.Rat)
	}
	f[k] = new(big.Rat).Set(c)
	return f
}

// Add returns f + g.
func Add(f, g Poly) Poly {
	n := max(len(f), len(g))
	h := make(Poly, n)
	for i := range h {
		h[i] = new(big.Rat)
		if i < len(f) {
			h[i].Add(h[i], f[i])
		}
		if i < len(g) {
			h[i].Add(h[i], g[i])
		}
	}
	return trim(h)
}

// Scale returns c f.
func Scale(c *big.Rat, f Poly) Poly {
	h := make(Poly, len(f))
	for i := range f {
		h[i] = new(big.Rat).Mul(c, f[i])
	}
	return trim(h)
}

// Mul returns f g.
func Mul(f, g Poly) Poly {
	if len(f) == 0 || len(g) == 0 {
		return Poly{}
	}
	h := make(Poly, len(f)+len(g)-1)
	for i := range h {
		h[i] = new(big.Rat)
	}
	for i := range f {
		for j := range g {
			h[i+j].Add(h[i+j], new(big.Rat).Mul(f[i], g[j]))
		}
	}
	return trim(h)
}

// Deriv returns the derivative f'.
func Deriv(f Poly) Poly {
	if len(f) <= 1 {
		return Poly{}
	}
	h := make(Poly, len(f)-1)
	for i := range h {
		h[i] = new(big.Rat).Mul(big.NewRat(int64(i+1), 1), f[i+1])
	}
	return trim(h)
}

// Equal reports whether f = g.
func Equal(f, g Poly) bool {
	f, g = trim(f), trim(g)
	if len(f) != len(g) {
		return false
	}
	for i := range f {
		if f[i].Cmp(g[i]) != 0 {
			return false
		}
	}
	return true
}

// String writes f with the highest power first, as 1/2x^3 - x.
func (f Poly) String() string {
	f = trim(f)
	if len(f) == 0 {
		return "0"
	}
	var s strings.Builder
	for i := len(f) - 1; i >= 0; i-- {
		c := f[i]
		if c.Sign() == 0 {
			continue
		}
		a := new(big.Rat).Abs(c)
		switch {
		case s.Len() == 0 && c.Sign() < 0:
			s.WriteString("-")
		case s.Len() > 0 && c.Sign() < 0:
			s.WriteString(" - ")
		case s.Len() > 0:
			s.WriteString(" + ")
		}
		one := a.Cmp(big.NewRat(1, 1)) == 0
		if !one || i == 0 {
			s.WriteString(a.RatString())
		}
		switch {
		case i == 1:
			s.WriteString("x")
		case i > 1:
			fmt.Fprintf(&s, "x^%d", i)
		}
	}
	return s.String()
}

// Op is the element sum_i Op[i](x) d^i of A_1(Q), with all x to the left of the derivative d. It acts on Q[x].
type Op []Poly

// Apply returns a(f).
func (a Op) Apply(f Poly) Poly {
	out := Poly{}
	d := f
	for i := range a {
		out = Add(out, Mul(a[i], d))
		d = Deriv(d)
	}
	return out
}

// Order is the largest i with a nonzero coefficient of d^i, and -1 for the zero element.
func (a Op) Order() int {
	for i := len(a) - 1; i >= 0; i-- {
		if len(trim(a[i])) > 0 {
			return i
		}
	}
	return -1
}

// Prescribe returns the unique element a = sum_{i <= m} p_i(x) d^i with a(x^j) = g[j] for j = 0, ..., m, where
// m + 1 = len(g). Since d^i x^j = j!/(j-i)! x^(j-i), the value a(x^j) is p_j j! plus terms with the p_i for i < j,
// so p_j = (g_j - sum_{i<j} p_i j!/(j-i)! x^(j-i)) / j!. Its order is the least order of all elements of A_1(Q)
// with these values (see LeastOrderIsUnique in the tests).
func Prescribe(g []Poly) Op {
	a := make(Op, len(g))
	fact := func(n int) *big.Rat { return new(big.Rat).SetInt(new(big.Int).MulRange(1, int64(n))) }
	for j := range g {
		rest := g[j]
		for i := 0; i < j; i++ {
			c := new(big.Rat).Quo(fact(j), fact(j-i))
			rest = Add(rest, Scale(new(big.Rat).Neg(c), Mul(a[i], Mono(big.NewRat(1, 1), j-i))))
		}
		a[j] = Scale(new(big.Rat).Inv(fact(j)), rest)
	}
	return a
}

// XPow is the monomial x^j.
func XPow(j int) Poly { return Mono(big.NewRat(1, 1), j) }
