// Package weyl has the programs of A18 Chapter 1. It computes normal forms in the Weyl algebra A_n(k) over the
// rational numbers and over the field F_p, the symbols of an element for the order filtration and for the Bernstein
// filtration, and the action of an element on polynomials. It also has exact polynomials in three variables, for
// the map of Section 1.8: its Jacobian determinant, its values at points, and the dual derivations.
package weyl

import (
	"fmt"
	"math/big"
	"sort"
	"strings"
)

// A monomial x^a d^b of A_n is stored as a string key made from the 2n exponents a_1..a_n, b_1..b_n.

// Mono is the pair of exponent vectors of the normal monomial x^a d^b.
type Mono struct {
	A, B []int
}

func (m Mono) key() string {
	var s strings.Builder
	for _, e := range m.A {
		fmt.Fprintf(&s, "%d,", e)
	}
	s.WriteString("|")
	for _, e := range m.B {
		fmt.Fprintf(&s, "%d,", e)
	}
	return s.String()
}

func parseKey(n int, k string) Mono {
	parts := strings.Split(k, "|")
	m := Mono{A: make([]int, n), B: make([]int, n)}
	for i, f := range strings.Split(strings.TrimSuffix(parts[0], ","), ",") {
		fmt.Sscan(f, &m.A[i])
	}
	for i, f := range strings.Split(strings.TrimSuffix(parts[1], ","), ",") {
		fmt.Sscan(f, &m.B[i])
	}
	return m
}

// Elem is an element of A_n(k) in normal form: a sum of c x^a d^b with all x to the left. P is the characteristic:
// 0 for the rational numbers, or a prime p for F_p, where each coefficient is an integer from 0 to p-1.
type Elem struct {
	N int
	P int64
	c map[string]*big.Rat
}

// Zero returns 0 in A_n over the field of characteristic p.
func Zero(n int, p int64) Elem { return Elem{N: n, P: p, c: map[string]*big.Rat{}} }

func (e Elem) addTerm(m Mono, r *big.Rat) {
	k := m.key()
	s := new(big.Rat).Set(r)
	if old, ok := e.c[k]; ok {
		s.Add(s, old)
	}
	if e.P > 0 {
		if !s.IsInt() {
			panic("weyl: a fraction in characteristic p")
		}
		z := new(big.Int).Mod(s.Num(), big.NewInt(e.P))
		s.SetInt(z)
	}
	if s.Sign() == 0 {
		delete(e.c, k)
	} else {
		e.c[k] = s
	}
}

// Term returns c x^a d^b.
func Term(p int64, c *big.Rat, a, b []int) Elem {
	e := Zero(len(a), p)
	e.addTerm(Mono{A: append([]int(nil), a...), B: append([]int(nil), b...)}, c)
	return e
}

// Const returns the constant c in A_n.
func Const(n int, p int64, c int64) Elem {
	return Term(p, big.NewRat(c, 1), make([]int, n), make([]int, n))
}

// X returns the generator x_i (i from 1 to n).
func X(n int, p int64, i int) Elem {
	a := make([]int, n)
	a[i-1] = 1
	return Term(p, big.NewRat(1, 1), a, make([]int, n))
}

// D returns the generator d_i (i from 1 to n), the operator that acts as the derivative in x_i.
func D(n int, p int64, i int) Elem {
	b := make([]int, n)
	b[i-1] = 1
	return Term(p, big.NewRat(1, 1), make([]int, n), b)
}

// Add returns e + f.
func Add(e, f Elem) Elem {
	r := Zero(e.N, e.P)
	for k, v := range e.c {
		r.addTerm(parseKey(e.N, k), v)
	}
	for k, v := range f.c {
		r.addTerm(parseKey(f.N, k), v)
	}
	return r
}

// Scale returns c e.
func Scale(c *big.Rat, e Elem) Elem {
	r := Zero(e.N, e.P)
	for k, v := range e.c {
		r.addTerm(parseKey(e.N, k), new(big.Rat).Mul(c, v))
	}
	return r
}

// Sub returns e - f.
func Sub(e, f Elem) Elem { return Add(e, Scale(big.NewRat(-1, 1), f)) }

func binom(n, k int) *big.Int { return new(big.Int).Binomial(int64(n), int64(k)) }

func fact(n int) *big.Int { return new(big.Int).MulRange(1, int64(n)) }

// DPowXPow returns the normal form of d^a x^b in one variable as a list of (j, coefficient): the term of index j is
// j! C(a, j) C(b, j) x^(b-j) d^(a-j). This is the formula of Exercise 5.
func DPowXPow(a, b int) map[int]*big.Int {
	r := map[int]*big.Int{}
	for j := 0; j <= a && j <= b; j++ {
		c := new(big.Int).Mul(fact(j), binom(a, j))
		c.Mul(c, binom(b, j))
		r[j] = c
	}
	return r
}

// mulMono returns the product (x^a d^b)(x^c d^d) in normal form, by the formula for d_i^b x_i^c in each variable;
// the variables with different indices commute.
func mulMono(n int, p int64, m1, m2 Mono) Elem {
	// start with the list of (exponents, coefficient) and expand variable by variable
	type part struct {
		a, b []int
		c    *big.Int
	}
	parts := []part{{a: make([]int, n), b: make([]int, n), c: big.NewInt(1)}}
	for i := 0; i < n; i++ {
		var next []part
		for _, pt := range parts {
			for j, c := range DPowXPow(m1.B[i], m2.A[i]) {
				na := append([]int(nil), pt.a...)
				nb := append([]int(nil), pt.b...)
				na[i] = m1.A[i] + m2.A[i] - j
				nb[i] = m1.B[i] - j + m2.B[i]
				next = append(next, part{na, nb, new(big.Int).Mul(pt.c, c)})
			}
		}
		parts = next
	}
	r := Zero(n, p)
	for _, pt := range parts {
		r.addTerm(Mono{pt.a, pt.b}, new(big.Rat).SetInt(pt.c))
	}
	return r
}

// Mul returns the product e f in normal form.
func Mul(e, f Elem) Elem {
	r := Zero(e.N, e.P)
	for k1, v1 := range e.c {
		for k2, v2 := range f.c {
			t := mulMono(e.N, e.P, parseKey(e.N, k1), parseKey(f.N, k2))
			r = Add(r, Scale(new(big.Rat).Mul(v1, v2), t))
		}
	}
	return r
}

// Pow returns e^k.
func Pow(e Elem, k int) Elem {
	r := Const(e.N, e.P, 1)
	for i := 0; i < k; i++ {
		r = Mul(r, e)
	}
	return r
}

// Bracket returns the commutator [e, f] = e f - f e.
func Bracket(e, f Elem) Elem { return Sub(Mul(e, f), Mul(f, e)) }

// IsZero reports whether e = 0.
func (e Elem) IsZero() bool { return len(e.c) == 0 }

// Equal reports whether e = f.
func Equal(e, f Elem) bool { return Sub(e, f).IsZero() }

// Coeff returns the coefficient of x^a d^b in e.
func (e Elem) Coeff(a, b []int) *big.Rat {
	if v, ok := e.c[Mono{a, b}.key()]; ok {
		return new(big.Rat).Set(v)
	}
	return new(big.Rat)
}

// Terms returns the monomials of e with their coefficients, sorted by the key.
func (e Elem) Terms() []struct {
	M Mono
	C *big.Rat
} {
	keys := make([]string, 0, len(e.c))
	for k := range e.c {
		keys = append(keys, k)
	}
	sort.Strings(keys)
	var r []struct {
		M Mono
		C *big.Rat
	}
	for _, k := range keys {
		r = append(r, struct {
			M Mono
			C *big.Rat
		}{parseKey(e.N, k), e.c[k]})
	}
	return r
}

func sum(v []int) int {
	s := 0
	for _, x := range v {
		s += x
	}
	return s
}

// Order returns the order of e, the largest |b| of a monomial x^a d^b in e; it is -1 for e = 0.
func (e Elem) Order() int {
	o := -1
	for _, t := range e.Terms() {
		if s := sum(t.M.B); s > o {
			o = s
		}
	}
	return o
}

// BernsteinDegree returns the largest |a| + |b| of a monomial of e; it is -1 for e = 0.
func (e Elem) BernsteinDegree() int {
	o := -1
	for _, t := range e.Terms() {
		if s := sum(t.M.A) + sum(t.M.B); s > o {
			o = s
		}
	}
	return o
}

// Symbol returns the part of e of top degree, for the order filtration (bernstein false) or the Bernstein
// filtration (bernstein true). Read in the commutative ring k[x, xi], the monomial x^a d^b of the top part stands
// for x^a xi^b.
func (e Elem) Symbol(bernstein bool) Elem {
	top := e.Order()
	if bernstein {
		top = e.BernsteinDegree()
	}
	r := Zero(e.N, e.P)
	for _, t := range e.Terms() {
		d := sum(t.M.B)
		if bernstein {
			d += sum(t.M.A)
		}
		if d == top {
			r.addTerm(t.M, t.C)
		}
	}
	return r
}

// String writes e with x1, d1 and so on; in one variable it writes x and d.
func (e Elem) String() string {
	if e.IsZero() {
		return "0"
	}
	var parts []string
	for _, t := range e.Terms() {
		var f []string
		for i, a := range t.M.A {
			f = append(f, power(name("x", i, e.N), a))
		}
		for i, b := range t.M.B {
			f = append(f, power(name("d", i, e.N), b))
		}
		var m []string
		for _, s := range f {
			if s != "" {
				m = append(m, s)
			}
		}
		c := t.C.RatString()
		switch {
		case len(m) == 0:
			parts = append(parts, c)
		case c == "1":
			parts = append(parts, strings.Join(m, " "))
		default:
			parts = append(parts, c+" "+strings.Join(m, " "))
		}
	}
	return strings.Join(parts, " + ")
}

func name(v string, i, n int) string {
	if n == 1 {
		return v
	}
	return fmt.Sprintf("%s%d", v, i+1)
}

func power(v string, e int) string {
	switch e {
	case 0:
		return ""
	case 1:
		return v
	}
	return fmt.Sprintf("%s^%d", v, e)
}

// CountBernstein returns the number of monomials x^a d^b in n variables with |a| + |b| <= m, the dimension of B_m.
func CountBernstein(n, m int) int {
	var rec func(left, slots int) int
	rec = func(left, slots int) int { // number of vectors of length slots with sum <= left
		if slots == 0 {
			return 1
		}
		t := 0
		for e := 0; e <= left; e++ {
			t += rec(left-e, slots-1)
		}
		return t
	}
	return rec(m, 2*n)
}
