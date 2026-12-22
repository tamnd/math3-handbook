// Package spec computes with functions on spectra: it glues fractions that agree on the overlaps to one element of the
// ring, and it finds the points of a closed subset of Spec Z[x] in the fibres over small primes.
package spec

import (
	"errors"

	zx "github.com/tamnd/math3-handbook/examples/A7/spec"
)

// This file serves G13, Chapter 2, "The spectrum of a ring".

// Euclid is a Euclidean domain R: Z or the polynomials over F_p.
type Euclid[E any] interface {
	Const(n int) E          // the image of the integer n in R
	Add(a, b E) E           // a + b
	Mul(a, b E) E           // a b
	DivMod(a, b E) (q, r E) // a = q b + r for b not 0, with r = 0 or r smaller than b
	IsZero(a E) bool
}

// Gcd returns a greatest common divisor d of a and b with s and t such that d = s a + t b.
func Gcd[E any](R Euclid[E], a, b E) (d, s, t E) {
	s, t = R.Const(1), R.Const(0)
	u, v := R.Const(0), R.Const(1)
	minus := R.Const(-1)
	for !R.IsZero(b) {
		q, r := R.DivMod(a, b)
		q = R.Mul(minus, q)
		a, b = b, r
		s, u = u, R.Add(s, R.Mul(q, u))
		t, v = v, R.Add(t, R.Mul(q, v))
	}
	return a, s, t
}

// quotient computes in A = R/(m). For m = 0 this is R.
type quotient[E any] struct {
	R Euclid[E]
	m E
}

func (A quotient[E]) mod(a E) E {
	if A.R.IsZero(A.m) {
		return a
	}
	_, r := A.R.DivMod(a, A.m)
	return r
}

func (A quotient[E]) mul(a, b E) E { return A.mod(A.R.Mul(a, b)) }

func (A quotient[E]) pow(a E, n int) E {
	r := A.mod(A.R.Const(1))
	for range n {
		r = A.mul(r, a)
	}
	return r
}

// agree reports whether (f_i f_j)^N (a_i f_j - a_j f_i) = 0 in A for all i and j.
func (A quotient[E]) agree(a, f []E, N int) bool {
	for i := range f {
		for j := range i {
			v := A.R.Add(A.mul(a[i], f[j]), A.R.Mul(A.R.Const(-1), A.mul(a[j], f[i])))
			if !A.R.IsZero(A.mul(A.pow(A.mul(f[i], f[j]), N), v)) {
				return false
			}
		}
	}
	return true
}

// maxPower is enough for N when m is not 0: an int below 2^63 has at most 62 prime factors, and for polynomials we
// ask that the degree of m is at most 62.
const maxPower = 62

var (
	ErrCover = errors.New("the sets D(f_i) do not cover the spectrum")
	ErrAgree = errors.New("two fractions differ on an overlap")
)

// Glue returns the element b of A = R/(m) with b = a_i/f_i in the ring of fractions A_{f_i} for all i, and the power N
// that it used. For integers all entries and m must be below 2^31 in size, and small when m = 0.
func Glue[E any](R Euclid[E], m E, a, f []E) (b E, N int, err error) {
	A := quotient[E]{R, m}
	limit := maxPower
	if R.IsZero(m) {
		limit = 1 // A is a domain, so a power of f_i f_j helps only when it is 0
	}
	// region glue
	for N = 0; !A.agree(a, f, N); N++ { // (f_i f_j)^N (a_i f_j - a_j f_i) = 0 for all i, j
		if N == limit {
			return b, N, ErrAgree
		}
	}
	d, c := m, make([]E, len(f)) // d = c_0 f_0^(N+1) + ... in A
	for i := range f {
		var s, t E
		d, s, t = Gcd(R, d, A.pow(f[i], N+1))
		for j := range i {
			c[j] = A.mul(s, c[j])
		}
		c[i] = A.mod(t)
	}
	if R.IsZero(d) {
		return b, N, ErrCover
	}
	u, r := R.DivMod(R.Const(1), d)
	if !R.IsZero(r) {
		return b, N, ErrCover // d is not a unit
	}
	b = R.Const(0)
	for i := range f { // b is the sum of the c_i a_i f_i^N
		b = A.mod(R.Add(b, A.mul(A.mul(u, c[i]), A.mul(a[i], A.pow(f[i], N)))))
	}
	return b, N, nil
	// endregion
}

// Int is the ring Z.
type Int struct{}

func (Int) Const(n int) int   { return n }
func (Int) Add(a, b int) int  { return a + b }
func (Int) Mul(a, b int) int  { return a * b }
func (Int) IsZero(a int) bool { return a == 0 }

// DivMod gives a remainder from 0 to |b| - 1.
func (Int) DivMod(a, b int) (int, int) {
	r := a % b
	if r < 0 {
		r += max(b, -b)
	}
	return (a - r) / b, r
}

// Poly is the ring F_P[x] for a prime P. The coefficient of x^i has the index i, and the last one is not 0.
type Poly struct{ P int }

// Reduce brings the coefficients into 0, ..., P-1 and cuts the zeros at the end.
func (R Poly) Reduce(a []int) []int {
	b := make([]int, len(a))
	n := 0
	for i, c := range a {
		_, b[i] = Int{}.DivMod(c, R.P)
		if b[i] != 0 {
			n = i + 1
		}
	}
	return b[:n]
}

func (R Poly) Const(n int) []int   { return R.Reduce([]int{n}) }
func (R Poly) IsZero(a []int) bool { return len(a) == 0 }

func (R Poly) Add(a, b []int) []int {
	c := make([]int, max(len(a), len(b)))
	copy(c, a)
	for i, y := range b {
		c[i] += y
	}
	return R.Reduce(c)
}

func (R Poly) Mul(a, b []int) []int {
	c := make([]int, len(a)+len(b))
	for i, x := range a {
		for j, y := range b {
			c[i+j] = (c[i+j] + x*y) % R.P
		}
	}
	return R.Reduce(c)
}

func (R Poly) DivMod(a, b []int) (q, r []int) {
	_, inv, _ := Gcd(Int{}, b[len(b)-1], R.P)
	for r = a; len(r) >= len(b); {
		t := make([]int, len(r)-len(b)+1) // the term that removes the leading term of r
		t[len(t)-1] = r[len(r)-1] * inv % R.P
		t = R.Reduce(t)
		q = R.Add(q, t)
		r = R.Add(r, R.Mul(R.Const(-1), R.Mul(t, b)))
	}
	return q, r
}

// Point is a closed point (P, G) of Spec Z[x], with a monic G that is irreducible modulo P.
type Point struct {
	P    int
	G    []int
	Deg  int // the degree of its residue field over F_P
	Mult int // the exponent of G in the greatest common divisor of the reductions of the equations
}

// Fibre returns the points over the prime p of the closed subset V(I) of Spec Z[x], where eqs generates the ideal I.
// The second result is false when p divides all coefficients: then V(I) contains the whole fibre.
func Fibre(eqs [][]int, p int) ([]Point, bool) {
	// region fibre
	R := Poly{p}
	var h []int // a generator of the image of I in F_p[x]
	for _, f := range eqs {
		h, _, _ = Gcd(R, h, R.Reduce(f))
	}
	factors, ok := zx.FibreZx(h, p) // the irreducible factors of h, by trial division
	var out []Point
	for _, g := range factors {
		out = append(out, Point{P: p, G: g.G, Deg: g.G.Deg(), Mult: g.Mult})
	}
	return out, ok
	// endregion
}
