// Package fpoly does arithmetic with polynomials over the field F_p of the
// integers modulo a prime p, and in the quotient rings F_p[x]/(f), as in
// Chapter 2 of A4. A polynomial is a slice of coefficients in 0, ..., p-1,
// the constant term first, with no zero at the end; the zero polynomial is
// the empty slice. Chapters 5, 6, 7 and 10 of A4 import this package.
package fpoly

import (
	"fmt"
	"strings"
)

// Poly is a polynomial over F_p: C[i] is the coefficient of x^i.
type Poly struct {
	P int   // the prime p
	C []int // the coefficients, constant term first, no zero at the end
}

// New returns the polynomial c[0] + c[1] x + ... over F_p. The coefficients
// may be any integers; New reduces them modulo p. It panics when p < 2.
// New does not test that p is prime; the division and the inverses need it.
func New(p int, c ...int) Poly {
	if p < 2 {
		panic("fpoly: the modulus is less than 2")
	}
	d := make([]int, len(c))
	for i, a := range c {
		d[i] = mod(a, p)
	}
	return Poly{P: p, C: trim(d)}
}

// Zero returns the zero polynomial over F_p.
func Zero(p int) Poly { return New(p) }

// Monomial returns a x^k over F_p.
func Monomial(p, a, k int) Poly {
	c := make([]int, k+1)
	c[k] = a
	return New(p, c...)
}

// X returns the polynomial x over F_p.
func X(p int) Poly { return Monomial(p, 1, 1) }

func mod(a, p int) int { return ((a % p) + p) % p }

func trim(c []int) []int {
	n := len(c)
	for n > 0 && c[n-1] == 0 {
		n--
	}
	return c[:n]
}

// Deg returns the degree, and -1 for the zero polynomial.
func (f Poly) Deg() int { return len(f.C) - 1 }

// IsZero reports whether f is the zero polynomial.
func (f Poly) IsZero() bool { return len(f.C) == 0 }

// Coeff returns the coefficient of x^i, which is 0 when i > deg f.
func (f Poly) Coeff(i int) int {
	if i < 0 || i >= len(f.C) {
		return 0
	}
	return f.C[i]
}

// Lead returns the leading coefficient, and 0 for the zero polynomial.
func (f Poly) Lead() int { return f.Coeff(f.Deg()) }

// Equal reports whether f and g are the same polynomial over the same F_p.
func (f Poly) Equal(g Poly) bool {
	if f.P != g.P || len(f.C) != len(g.C) {
		return false
	}
	for i := range f.C {
		if f.C[i] != g.C[i] {
			return false
		}
	}
	return true
}

func same(f, g Poly) {
	if f.P != g.P {
		panic(fmt.Sprintf("fpoly: polynomials over F_%d and F_%d", f.P, g.P))
	}
}

// Add returns f + g.
func (f Poly) Add(g Poly) Poly {
	same(f, g)
	n := max(len(f.C), len(g.C))
	c := make([]int, n)
	for i := range c {
		c[i] = (f.Coeff(i) + g.Coeff(i)) % f.P
	}
	return Poly{P: f.P, C: trim(c)}
}

// Neg returns -f.
func (f Poly) Neg() Poly { return f.Scale(f.P - 1) }

// Sub returns f - g.
func (f Poly) Sub(g Poly) Poly { return f.Add(g.Neg()) }

// Scale returns a f for an integer a, taken modulo p.
func (f Poly) Scale(a int) Poly {
	a = mod(a, f.P)
	c := make([]int, len(f.C))
	for i, b := range f.C {
		c[i] = a * b % f.P
	}
	return Poly{P: f.P, C: trim(c)}
}

// Mul returns the product f g.
func (f Poly) Mul(g Poly) Poly {
	same(f, g)
	if f.IsZero() || g.IsZero() {
		return Zero(f.P)
	}
	c := make([]int, len(f.C)+len(g.C)-1)
	for i, a := range f.C {
		for j, b := range g.C {
			c[i+j] = (c[i+j] + a*b) % f.P
		}
	}
	return Poly{P: f.P, C: trim(c)}
}

// Eval returns f(a) in F_p, by Horner's rule.
func (f Poly) Eval(a int) int {
	a = mod(a, f.P)
	v := 0
	for i := len(f.C) - 1; i >= 0; i-- {
		v = (v*a + f.C[i]) % f.P
	}
	return v
}

// InvMod returns the inverse of a modulo the prime p. It panics when p
// divides a.
func InvMod(a, p int) int {
	a = mod(a, p)
	if a == 0 {
		panic("fpoly: 0 has no inverse")
	}
	// a^(p-2) = a^(-1) by Fermat's little theorem
	r, b, e := 1, a, p-2
	for e > 0 {
		if e&1 == 1 {
			r = r * b % p
		}
		b = b * b % p
		e >>= 1
	}
	return r
}

// Monic returns f divided by its leading coefficient; the zero polynomial
// stays zero.
func (f Poly) Monic() Poly {
	if f.IsZero() {
		return f
	}
	return f.Scale(InvMod(f.Lead(), f.P))
}

// DivMod returns q and r with f = q g + r and deg r < deg g
// (alg:rquo-divmod). It panics when g is zero.
func (f Poly) DivMod(g Poly) (q, r Poly) {
	same(f, g)
	if g.IsZero() {
		panic("fpoly: division by the zero polynomial")
	}
	p, m := f.P, g.Deg()
	u := InvMod(g.Lead(), p) // the inverse of the leading coefficient of g
	r = Poly{P: p, C: append([]int(nil), f.C...)}
	qc := make([]int, max(f.Deg()-m+1, 0))
	// region divmod
	for r.Deg() >= m {
		k := r.Deg() - m      // the degree of the next term of q
		a := r.Lead() * u % p // its coefficient
		qc[k] = a
		for j, b := range g.C { // r = r - a x^k g
			r.C[j+k] = mod(r.C[j+k]-a*b, p)
		}
		r.C = trim(r.C) // the term of degree k + m is now 0
	}
	// endregion
	return Poly{P: p, C: trim(qc)}, r
}

// Mod returns the remainder of f on division by g.
func (f Poly) Mod(g Poly) Poly {
	_, r := f.DivMod(g)
	return r
}

// GCD returns the monic greatest common divisor of f and g, and 0 when both
// are 0.
func GCD(f, g Poly) Poly {
	for !g.IsZero() {
		f, g = g, f.Mod(g)
	}
	return f.Monic()
}

// ExtGCD returns d = gcd(f, g), monic, with polynomials s and t such that
// s f + t g = d (the extended Euclidean algorithm).
func ExtGCD(f, g Poly) (d, s, t Poly) {
	same(f, g)
	p := f.P
	// the rows (r, s, t) keep the invariant s f + t g = r
	r0, s0, t0 := f, New(p, 1), Zero(p)
	r1, s1, t1 := g, Zero(p), New(p, 1)
	for !r1.IsZero() {
		q, r := r0.DivMod(r1)
		r0, r1 = r1, r
		s0, s1 = s1, s0.Sub(q.Mul(s1))
		t0, t1 = t1, t0.Sub(q.Mul(t1))
	}
	if r0.IsZero() {
		return r0, s0, t0
	}
	u := InvMod(r0.Lead(), p)
	return r0.Scale(u), s0.Scale(u), t0.Scale(u)
}

// PowMod returns f^n modulo m, by repeated squaring.
func PowMod(f Poly, n int, m Poly) Poly {
	r, b := New(f.P, 1).Mod(m), f.Mod(m)
	for ; n > 0; n >>= 1 {
		if n&1 == 1 {
			r = r.Mul(b).Mod(m)
		}
		b = b.Mul(b).Mod(m)
	}
	return r
}

// IsIrreducible reports whether f, of degree at least 1, is irreducible over
// F_p. It uses the test of Ben-Or: f of degree n is irreducible exactly when
// gcd(f, x^(p^i) - x) = 1 for i = 1, ..., n/2.
func IsIrreducible(f Poly) bool {
	n := f.Deg()
	if n < 1 {
		return false
	}
	x := X(f.P)
	h := x.Mod(f) // h = x^(p^i) mod f
	for i := 1; i <= n/2; i++ {
		h = PowMod(h, f.P, f)
		if GCD(f, h.Sub(x)).Deg() > 0 {
			return false
		}
	}
	return true
}

// String writes f as in the text, highest degree first, as x^2 + 2x + 1.
func (f Poly) String() string {
	if f.IsZero() {
		return "0"
	}
	var parts []string
	for i := f.Deg(); i >= 0; i-- {
		a := f.C[i]
		if a == 0 {
			continue
		}
		var s string
		switch {
		case i == 0:
			s = fmt.Sprint(a)
		case a == 1:
			s = "x"
		default:
			s = fmt.Sprintf("%dx", a)
		}
		if i > 1 {
			s += fmt.Sprintf("^%d", i)
		}
		parts = append(parts, s)
	}
	return strings.Join(parts, " + ")
}
