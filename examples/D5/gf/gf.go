// Package gf holds the programs of D5 Coding Theory, Chapter 5 (Finite fields for coding). Chapters 6 to 13 import
// it. It computes in a field with q = p^m <= 65536 elements and with polynomials over such a field.
//
// An element is an int in {0, ..., q-1}. Its digits in base p are the coefficients of a polynomial of degree less
// than m, the digit of p^i belonging to x^i, and the field is F_p[x] modulo an irreducible polynomial of degree m. So
// 0 and 1 are the zero and the one, the constants of F_p are 0, ..., p-1, and for p = 2 an element is a string of bits.
//
// The interface:
//
//   - fields: New, Prime, Of; the fields P, M, Q and Mod of a Field
//   - elements: Add, Sub, Neg, Mul, Inv, Div, Pow, Order, Trace, InSubfield
//   - logarithms: Generator, Exp, Log, Zech, Root (an element of a given order)
//   - polynomials (type Poly, lowest coefficient first): PolyAdd, PolySub, PolyScale, PolyMul, PolyDivMod, PolyMod,
//     PolyMonic, PolyGCD, PolyDerivative, PolyPowMod, Euclid, Eval, Interpolate, FromRoots
//   - roots: Chien, Roots
//   - special polynomials: MinPoly, Irreducible, Primitive, OrderOfX
//   - words: Fourier, InverseFourier
//   - numbers: Cosets, OrderMod, PrimeFactors
//
// The functions do not change their arguments. A call that has no answer, such as Inv(0), panics. Elements of a
// subfield F_r of F_q are those a with a^r = a; so the trace and the minimal polynomials over F_r are written with
// elements of F_q. When r = p they are the constants 0, ..., p-1. A Field does not change after New, so goroutines may
// share it. The text prints the parts of these files between a line "// region <name>" and the next line
// "// endregion".
package gf

import (
	"errors"
	"fmt"
)

// MaxOrder is the largest number of elements of a Field.
const MaxOrder = 1 << 16

// Field is a finite field with Q = P^M elements. Mod is the monic polynomial over F_P that defines it.
type Field struct {
	P, M, Q int
	Mod     Poly
	exp     []int // exp[k] = g^k for 0 <= k < 2(Q-1), twice the period
	log     []int // log[g^k] = k for 0 <= k < Q-1; log[0] = -1
}

// New returns F_p[x]/(mod). The coefficients of mod are residues modulo p, the lowest first. It returns an error when p
// is not prime, when mod is not monic and irreducible of degree at least 1, or when the field is too large.
func New(p int, mod []int) (*Field, error) {
	if p > MaxOrder {
		return nil, errors.New("gf: the field is too large")
	}
	if fs := PrimeFactors(p); len(fs) != 1 || fs[0] != p {
		return nil, fmt.Errorf("gf: %d is not prime", p)
	}
	m := len(mod) - 1
	if m < 1 || mod[m] != 1 {
		return nil, errors.New("gf: the polynomial is not monic of degree at least 1")
	}
	q := 1
	for range m {
		if q *= p; q > MaxOrder {
			return nil, errors.New("gf: the field is too large")
		}
	}
	for _, c := range mod {
		if c < 0 || c >= p {
			return nil, errors.New("gf: a coefficient is not in {0, ..., p-1}")
		}
	}
	if m > 1 && !Prime(p).Irreducible(mod) {
		return nil, errors.New("gf: the polynomial is not irreducible")
	}
	f := &Field{P: p, M: m, Q: q, Mod: append(Poly(nil), mod...)}
	f.makeTables()
	return f, nil
}

// Prime returns the field with p elements, p prime. An element is its residue.
func Prime(p int) *Field {
	f, err := New(p, []int{0, 1})
	if err != nil {
		panic(err)
	}
	return f
}

// Of returns a field with q elements. For q = p^m with m > 1 the polynomial is the first primitive one, in the order
// of the numbers whose digits in base p are the coefficients. So x is a generator, and Generator returns x.
func Of(q int) *Field {
	fs := PrimeFactors(q)
	if q > MaxOrder || len(fs) != 1 {
		panic(fmt.Sprintf("gf: no field with %d elements in this package", q))
	}
	p := fs[0]
	if q == p {
		return Prime(p)
	}
	fp, m := Prime(p), 0
	for r := q; r > 1; r /= p {
		m++
	}
	for a := 1; ; a++ {
		mod := append(digits(a, p, m), 1)
		if mod[0] != 0 && fp.Primitive(mod) {
			f, err := New(p, mod)
			if err != nil {
				panic(err)
			}
			return f
		}
	}
}

func digits(a, p, m int) []int {
	d := make([]int, m)
	for i := range d {
		d[i], a = a%p, a/p
	}
	return d
}

// makeTables finds the least generator, with x tried first when it is a nonzero class, and fills the tables.
func (f *Field) makeTables() {
	n := f.Q - 1
	primes := PrimeFactors(n)
	power := func(a, e int) int {
		r := 1
		for ; e > 0; e >>= 1 {
			if e&1 == 1 {
				r = f.slowMul(r, a)
			}
			a = f.slowMul(a, a)
		}
		return r
	}
	generates := func(a int) bool {
		for _, l := range primes {
			if power(a, n/l) == 1 {
				return false
			}
		}
		return true
	}
	g := 1
	if f.M > 1 && generates(f.P) {
		g = f.P // the class of x
	} else {
		for !generates(g) {
			g++
		}
	}
	f.exp = make([]int, 2*n)
	f.log = make([]int, f.Q)
	// region tables
	f.log[0] = -1 // 0 has no logarithm
	a := 1
	for k := range n {
		f.exp[k], f.exp[k+n] = a, a // twice, so that a sum of two logarithms needs no reduction
		f.log[a] = k
		a = f.slowMul(a, g)
	}
	// endregion
}

// slowMul multiplies without tables: Horner's rule in the digits of b, with the reduction modulo Mod at each step.
func (f *Field) slowMul(a, b int) int {
	if f.M == 1 {
		return a * b % f.P
	}
	da, db := digits(a, f.P, f.M), digits(b, f.P, f.M)
	r := make([]int, f.M)
	for i := f.M - 1; i >= 0; i-- {
		top := r[f.M-1]
		for j := f.M - 1; j >= 0; j-- { // r becomes x r + b_i a
			prev := 0
			if j > 0 {
				prev = r[j-1]
			}
			r[j] = (prev + (f.P-f.Mod[j])*top + db[i]*da[j]) % f.P
		}
	}
	s := 0
	for j := f.M - 1; j >= 0; j-- {
		s = s*f.P + r[j]
	}
	return s
}

// Add returns a + b.
func (f *Field) Add(a, b int) int {
	switch {
	case f.P == 2:
		return a ^ b
	case f.M == 1:
		return (a + b) % f.P
	}
	s := 0
	for w := 1; w < f.Q; w *= f.P {
		s += (a%f.P + b%f.P) % f.P * w
		a, b = a/f.P, b/f.P
	}
	return s
}

// Neg returns -a.
func (f *Field) Neg(a int) int {
	if f.P == 2 {
		return a
	}
	s := 0
	for w := 1; w < f.Q; w *= f.P {
		s += (f.P - a%f.P) % f.P * w
		a /= f.P
	}
	return s
}

// Sub returns a - b.
func (f *Field) Sub(a, b int) int { return f.Add(a, f.Neg(b)) }

// Mul returns ab, by the tables.
func (f *Field) Mul(a, b int) int {
	// region mul
	if a == 0 || b == 0 {
		return 0
	}
	return f.exp[f.log[a]+f.log[b]]
	// endregion
}

// Inv returns 1/a. It panics when a = 0.
func (f *Field) Inv(a int) int {
	if a == 0 {
		panic("gf: 0 has no inverse")
	}
	return f.exp[f.Q-1-f.log[a]]
}

// Div returns a/b. It panics when b = 0.
func (f *Field) Div(a, b int) int { return f.Mul(a, f.Inv(b)) }

// Pow returns a^e. The exponent may be negative when a is not 0, and 0^0 = 1.
func (f *Field) Pow(a, e int) int {
	if a == 0 {
		switch {
		case e < 0:
			panic("gf: 0 has no inverse")
		case e == 0:
			return 1
		}
		return 0
	}
	return f.Exp(f.log[a] * (e % (f.Q - 1)))
}

// Generator returns the base g of the logarithms, a generator of the multiplicative group.
func (f *Field) Generator() int { return f.exp[1%len(f.exp)] }

// Exp returns g^k for any integer k.
func (f *Field) Exp(k int) int {
	n := f.Q - 1
	return f.exp[(k%n+n)%n]
}

// Log returns the k with 0 <= k < q-1 and g^k = a. It panics when a = 0.
func (f *Field) Log(a int) int {
	if a == 0 {
		panic("gf: 0 has no logarithm")
	}
	return f.log[a]
}

// Zech returns the z with g^z = 1 + g^i. The flag is false when 1 + g^i = 0.
func (f *Field) Zech(i int) (z int, ok bool) {
	s := f.Add(1, f.Exp(i))
	return f.log[s], s != 0
}

// Order returns the order of a in the multiplicative group. It panics when a = 0.
func (f *Field) Order(a int) int {
	n := f.Q - 1
	return n / gcd(f.Log(a), n)
}

// Root returns the element g^((q-1)/n) of order n. It panics when n does not divide q-1.
func (f *Field) Root(n int) int {
	if n < 1 || (f.Q-1)%n != 0 {
		panic(fmt.Sprintf("gf: no element of order %d in a field with %d elements", n, f.Q))
	}
	return f.Exp((f.Q - 1) / n)
}

// degreeOver returns the m with q = r^m, and panics when F_r is not a subfield.
func (f *Field) degreeOver(r int) int {
	m := 0
	for s := 1; s < f.Q && r > 1; m++ {
		s *= r
		if s == f.Q && r%f.P == 0 {
			return m + 1
		}
	}
	panic(fmt.Sprintf("gf: no subfield with %d elements in a field with %d", r, f.Q))
}

// InSubfield reports whether a lies in the subfield with r elements.
func (f *Field) InSubfield(a, r int) bool {
	f.degreeOver(r)
	return f.Pow(a, r) == a
}

// Trace returns the trace of a from F_q to its subfield with r elements, the sum a + a^r + a^(r^2) + ...
func (f *Field) Trace(a, r int) int {
	s := 0
	for range f.degreeOver(r) {
		s = f.Add(s, a)
		a = f.Pow(a, r)
	}
	return s
}
