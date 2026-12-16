package fpoly

import "fmt"

// Quotient is the ring F_p[x]/(f) for a polynomial f of degree n >= 1. Each
// class has one representative of degree less than n, the remainder on
// division by f, and the ring has p^n elements.
type Quotient struct {
	F Poly // the modulus f
}

// NewQuotient returns F_p[x]/(f). It panics when deg f < 1.
func NewQuotient(f Poly) Quotient {
	if f.Deg() < 1 {
		panic("fpoly: the modulus of a quotient has degree less than 1")
	}
	return Quotient{F: f}
}

// P returns the characteristic p of the ring.
func (q Quotient) P() int { return q.F.P }

// N returns the degree n of the modulus.
func (q Quotient) N() int { return q.F.Deg() }

// Size returns p^n, the number of elements.
func (q Quotient) Size() int {
	s := 1
	for range q.N() {
		s *= q.P()
	}
	return s
}

// Reduce returns the representative of the class of g, the remainder of g
// on division by f.
func (q Quotient) Reduce(g Poly) Poly { return g.Mod(q.F) }

// Add returns the class of a + b.
func (q Quotient) Add(a, b Poly) Poly { return q.Reduce(a.Add(b)) }

// Sub returns the class of a - b.
func (q Quotient) Sub(a, b Poly) Poly { return q.Reduce(a.Sub(b)) }

// Mul returns the class of a b: the product, reduced modulo f.
func (q Quotient) Mul(a, b Poly) Poly { return q.Reduce(a.Mul(b)) }

// Pow returns the class of a^k for k >= 0.
func (q Quotient) Pow(a Poly, k int) Poly { return PowMod(a, k, q.F) }

// Inv returns the inverse of the class of a and true, or false when the class
// has no inverse (alg:rquo-quotient-field). By the extended Euclidean
// algorithm s a + t f = d with d = gcd(a, f). When d = 1 the class of s is
// the inverse, since s a = 1 - t f. When d is not 1, the class of f/d is a
// nonzero class whose product with a is 0, so a has no inverse.
func (q Quotient) Inv(a Poly) (Poly, bool) {
	a = q.Reduce(a)
	if a.IsZero() {
		return a, false
	}
	// region inverse
	d, s, _ := ExtGCD(a, q.F) // s a + t f = d
	if d.Deg() != 0 {
		return Poly{}, false // d is a factor of f of degree at least 1
	}
	return q.Reduce(s), true // d = 1, so s a = 1 modulo f
	// endregion
}

// Elem returns the element of number i, for 0 <= i < p^n: the coefficients
// of its representative are the digits of i in base p, the constant term
// first. So Elem(0) is 0, Elem(1) is 1 and Elem(p) is x.
func (q Quotient) Elem(i int) Poly {
	c := make([]int, q.N())
	for k := range c {
		c[k] = i % q.P()
		i /= q.P()
	}
	return New(q.P(), c...)
}

// Index returns the number of the class of a, the inverse of Elem.
func (q Quotient) Index(a Poly) int {
	a = q.Reduce(a)
	i := 0
	for k := a.Deg(); k >= 0; k-- {
		i = i*q.P() + a.C[k]
	}
	return i
}

// Elements returns all p^n representatives, in the order of Elem.
func (q Quotient) Elements() []Poly {
	e := make([]Poly, q.Size())
	for i := range e {
		e[i] = q.Elem(i)
	}
	return e
}

// Tables returns the addition and the multiplication tables, by the numbers
// of Elem: add[i][j] is the number of Elem(i) + Elem(j).
func (q Quotient) Tables() (add, mul [][]int) {
	e := q.Elements()
	add, mul = make([][]int, len(e)), make([][]int, len(e))
	for i, a := range e {
		add[i], mul[i] = make([]int, len(e)), make([]int, len(e))
		for j, b := range e {
			add[i][j] = q.Index(q.Add(a, b))
			mul[i][j] = q.Index(q.Mul(a, b))
		}
	}
	return add, mul
}

// IsField reports whether every nonzero class has an inverse, found by Inv.
// By Chapter 2 of A4 this holds exactly when f is irreducible.
func (q Quotient) IsField() bool {
	for _, a := range q.Elements()[1:] {
		if _, ok := q.Inv(a); !ok {
			return false
		}
	}
	return true
}

// ZeroDivisor returns nonzero classes a and b with a b = 0, and false when
// there are none. It searches the multiplication table, so it does not use
// Inv; the tests compare the two.
func (q Quotient) ZeroDivisor() (a, b Poly, ok bool) {
	e := q.Elements()
	for _, a := range e[1:] {
		for _, b := range e[1:] {
			if q.Mul(a, b).IsZero() {
				return a, b, true
			}
		}
	}
	return Poly{}, Poly{}, false
}

// Order returns the multiplicative order of a nonzero class: the least
// k >= 1 with a^k = 1, or 0 when there is no such k.
func (q Quotient) Order(a Poly) int {
	one := New(q.P(), 1)
	b := q.Reduce(a)
	for k := 1; k < q.Size(); k++ {
		if b.Equal(one) {
			return k
		}
		b = q.Mul(b, a)
	}
	return 0
}

// String names the ring, as F_2[x]/(x^2 + x + 1).
func (q Quotient) String() string { return fmt.Sprintf("F_%d[x]/(%v)", q.P(), q.F) }
