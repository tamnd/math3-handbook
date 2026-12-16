// Package zpoly does arithmetic with polynomials over the integers, as in
// Chapter 5 of A4. The coefficients are math/big integers, so no product
// overflows. The package gives the ring operations, division with remainder
// by a monic divisor, the content and the primitive part of a polynomial, all
// rational roots by the rational root theorem, and the reduction modulo a
// prime into the package fpoly. Chapter 6 of A4 imports the package.
package zpoly

import (
	"errors"
	"math/big"
	"sort"
	"strings"

	"github.com/tamnd/math3-handbook/examples/A4/fpoly"
)

// Poly is a polynomial over Z. The coefficient of x^i is c[i], the constant
// term first, with no zero at the end; the zero polynomial has no
// coefficients. A Poly is never changed after it is made.
type Poly struct {
	c []*big.Int
}

// ErrNotMonic is the error of DivModMonic when the leading coefficient of
// the divisor is not 1 or -1.
var ErrNotMonic = errors.New("zpoly: the leading coefficient of the divisor is not a unit of Z")

func trim(c []*big.Int) []*big.Int {
	n := len(c)
	for n > 0 && c[n-1].Sign() == 0 {
		n--
	}
	return c[:n]
}

// New returns the polynomial c[0] + c[1] x + c[2] x^2 + ... over Z.
func New(c ...int64) Poly {
	d := make([]*big.Int, len(c))
	for i, a := range c {
		d[i] = big.NewInt(a)
	}
	return Poly{trim(d)}
}

// FromBig returns the polynomial with the coefficients c, constant term
// first. It copies c.
func FromBig(c []*big.Int) Poly {
	d := make([]*big.Int, len(c))
	for i, a := range c {
		d[i] = new(big.Int).Set(a)
	}
	return Poly{trim(d)}
}

// Zero returns the zero polynomial.
func Zero() Poly { return Poly{} }

// Monomial returns a x^k.
func Monomial(a int64, k int) Poly {
	c := make([]int64, k+1)
	c[k] = a
	return New(c...)
}

// X returns the polynomial x.
func X() Poly { return Monomial(1, 1) }

// Linear returns q x - p for the rational root r = p/q in lowest terms, with
// q > 0. It is the primitive polynomial of degree 1 with the root r.
func Linear(r *big.Rat) Poly {
	p, q := r.Num(), r.Denom()
	return FromBig([]*big.Int{new(big.Int).Neg(p), q})
}

// Deg returns the degree, and -1 for the zero polynomial.
func (f Poly) Deg() int { return len(f.c) - 1 }

// IsZero reports whether f is the zero polynomial.
func (f Poly) IsZero() bool { return len(f.c) == 0 }

// Coeff returns a copy of the coefficient of x^i, which is 0 when i > deg f.
func (f Poly) Coeff(i int) *big.Int {
	if i < 0 || i >= len(f.c) {
		return new(big.Int)
	}
	return new(big.Int).Set(f.c[i])
}

// Coeffs returns a copy of the coefficients, constant term first.
func (f Poly) Coeffs() []*big.Int {
	out := make([]*big.Int, len(f.c))
	for i, a := range f.c {
		out[i] = new(big.Int).Set(a)
	}
	return out
}

// Lead returns the leading coefficient, and 0 for the zero polynomial.
func (f Poly) Lead() *big.Int { return f.Coeff(f.Deg()) }

// IsMonic reports whether the leading coefficient is 1.
func (f Poly) IsMonic() bool { return !f.IsZero() && f.c[len(f.c)-1].Cmp(big.NewInt(1)) == 0 }

// Equal reports whether f and g are the same polynomial.
func (f Poly) Equal(g Poly) bool {
	if len(f.c) != len(g.c) {
		return false
	}
	for i := range f.c {
		if f.c[i].Cmp(g.c[i]) != 0 {
			return false
		}
	}
	return true
}

// Add returns f + g.
func (f Poly) Add(g Poly) Poly {
	n := max(len(f.c), len(g.c))
	c := make([]*big.Int, n)
	for i := range c {
		c[i] = new(big.Int).Add(f.Coeff(i), g.Coeff(i))
	}
	return Poly{trim(c)}
}

// Neg returns -f.
func (f Poly) Neg() Poly { return f.Scale(big.NewInt(-1)) }

// Sub returns f - g.
func (f Poly) Sub(g Poly) Poly { return f.Add(g.Neg()) }

// Scale returns a f for an integer a.
func (f Poly) Scale(a *big.Int) Poly {
	c := make([]*big.Int, len(f.c))
	for i := range f.c {
		c[i] = new(big.Int).Mul(a, f.c[i])
	}
	return Poly{trim(c)}
}

// region mul

// Mul returns f g. The coefficient of x^k in f g is the sum of a_i b_j over
// i + j = k, the convolution of the two rows of coefficients.
func (f Poly) Mul(g Poly) Poly {
	if f.IsZero() || g.IsZero() {
		return Zero()
	}
	c := make([]*big.Int, len(f.c)+len(g.c)-1)
	for k := range c {
		c[k] = new(big.Int)
	}
	t := new(big.Int)
	for i, a := range f.c {
		for j, b := range g.c {
			c[i+j].Add(c[i+j], t.Mul(a, b))
		}
	}
	return Poly{trim(c)}
}

// endregion

// Eval returns f(a) by Horner's rule.
func (f Poly) Eval(a *big.Int) *big.Int {
	v := new(big.Int)
	for i := len(f.c) - 1; i >= 0; i-- {
		v.Mul(v, a)
		v.Add(v, f.c[i])
	}
	return v
}

// EvalRat returns f(r) for a rational number r.
func (f Poly) EvalRat(r *big.Rat) *big.Rat {
	v := new(big.Rat)
	for i := len(f.c) - 1; i >= 0; i-- {
		v.Mul(v, r)
		v.Add(v, new(big.Rat).SetInt(f.c[i]))
	}
	return v
}

// region divmonic

// DivModMonic returns q and r with f = q g + r and deg r < deg g. The
// leading coefficient u of g must be 1 or -1. Each step removes the leading
// term of r with the multiple (lead r / u) x^(deg r - deg g) of g, and the
// quotient lead r / u is an integer because u is a unit of Z.
func DivModMonic(f, g Poly) (q, r Poly, err error) {
	if g.IsZero() || g.Lead().CmpAbs(big.NewInt(1)) != 0 {
		return Zero(), Zero(), ErrNotMonic
	}
	u := g.Lead()
	q, r = Zero(), f
	for !r.IsZero() && r.Deg() >= g.Deg() {
		a := new(big.Int).Mul(r.Lead(), u) // lead r / u, since u = 1/u
		t := Monomial(1, r.Deg()-g.Deg()).Scale(a)
		q = q.Add(t)
		r = r.Sub(t.Mul(g))
	}
	return q, r, nil
}

// endregion

// region content

// Content returns the content of f: the gcd of its coefficients, with the
// sign of the leading coefficient, so that f = Content(f) PrimitivePart(f)
// and the primitive part has a positive leading coefficient. The content of
// the zero polynomial is 0.
func Content(f Poly) *big.Int {
	g := new(big.Int)
	for _, a := range f.c {
		g.GCD(nil, nil, g, new(big.Int).Abs(a))
	}
	if !f.IsZero() && f.Lead().Sign() < 0 {
		g.Neg(g)
	}
	return g
}

// PrimitivePart returns f / Content(f), and 0 for the zero polynomial.
func PrimitivePart(f Poly) Poly {
	if f.IsZero() {
		return Zero()
	}
	c := Content(f)
	d := make([]*big.Int, len(f.c))
	for i, a := range f.c {
		d[i] = new(big.Int).Quo(a, c) // exact: c divides each coefficient
	}
	return Poly{d}
}

// IsPrimitive reports whether the gcd of the coefficients of f is 1.
func IsPrimitive(f Poly) bool { return Content(f).CmpAbs(big.NewInt(1)) == 0 }

// endregion

// divisors returns the positive divisors of n != 0 in increasing order, by
// trial division up to the square root of |n|.
func divisors(n *big.Int) []*big.Int {
	m := new(big.Int).Abs(n)
	var low, high []*big.Int
	d := big.NewInt(1)
	one := big.NewInt(1)
	sq, rem := new(big.Int), new(big.Int)
	for sq.Mul(d, d).Cmp(m) <= 0 {
		if rem.Rem(m, d).Sign() == 0 {
			low = append(low, new(big.Int).Set(d))
			if e := new(big.Int).Quo(m, d); e.Cmp(d) != 0 {
				high = append(high, e)
			}
		}
		d.Add(d, one)
	}
	for i := len(high) - 1; i >= 0; i-- {
		low = append(low, high[i])
	}
	return low
}

// region roots

// RationalRoots returns the distinct rational roots of f in increasing
// order. By the rational root theorem, a root p/q in lowest terms of a
// polynomial with a_0 != 0 has p | a_0 and q | a_n. A factor x^k of f gives
// the root 0 and is removed first. It panics when f is the zero polynomial.
func RationalRoots(f Poly) []*big.Rat {
	if f.IsZero() {
		panic("zpoly: every number is a root of the zero polynomial")
	}
	var roots []*big.Rat
	k := 0
	for f.c[k].Sign() == 0 {
		k++
	}
	if k > 0 {
		roots = append(roots, new(big.Rat))
		f = Poly{f.c[k:]} // f / x^k
	}
	a0, an := f.c[0], f.Lead()
	g := new(big.Int)
	for _, p := range divisors(a0) {
		for _, q := range divisors(an) {
			if g.GCD(nil, nil, p, q).Cmp(big.NewInt(1)) != 0 {
				continue // p/q is not in lowest terms
			}
			for _, s := range []int64{1, -1} {
				r := new(big.Rat).SetFrac(new(big.Int).Mul(p, big.NewInt(s)), q)
				if f.EvalRat(r).Sign() == 0 {
					roots = append(roots, r)
				}
			}
		}
	}
	sort.Slice(roots, func(i, j int) bool { return roots[i].Cmp(roots[j]) < 0 })
	return roots
}

// endregion

// Reduce returns the reduction of f modulo a prime p, as a polynomial over
// F_p of the package fpoly. Its degree is less than deg f exactly when p
// divides the leading coefficient.
func (f Poly) Reduce(p int) fpoly.Poly {
	c := make([]int, len(f.c))
	m := big.NewInt(int64(p))
	for i, a := range f.c {
		c[i] = int(new(big.Int).Mod(a, m).Int64())
	}
	return fpoly.New(p, c...)
}

// String writes f in the usual way, as 6x^3 - 5x^2 - 2x + 1.
func (f Poly) String() string {
	if f.IsZero() {
		return "0"
	}
	var b strings.Builder
	for i := len(f.c) - 1; i >= 0; i-- {
		a := f.c[i]
		if a.Sign() == 0 {
			continue
		}
		abs := new(big.Int).Abs(a)
		switch {
		case b.Len() == 0 && a.Sign() < 0:
			b.WriteString("-")
		case b.Len() > 0 && a.Sign() < 0:
			b.WriteString(" - ")
		case b.Len() > 0:
			b.WriteString(" + ")
		}
		if i == 0 || abs.Cmp(big.NewInt(1)) != 0 {
			b.WriteString(abs.String())
		}
		switch {
		case i == 1:
			b.WriteString("x")
		case i > 1:
			b.WriteString("x^")
			b.WriteString(big.NewInt(int64(i)).String())
		}
	}
	return b.String()
}
