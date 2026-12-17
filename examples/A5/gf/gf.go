// Package gf computes in finite fields, as in Chapter 5 of A5. A field of
// p^n elements is F_p[x]/(f) for an irreducible f of degree n, built on the
// quotient rings of A4 (package fpoly). The package finds a generator of
// the multiplicative group, tests irreducibility by Rabin's test, finds the
// conjugates and the minimal polynomial of an element by the Frobenius map,
// runs a linear feedback shift register, and multiplies bytes in the field
// F_256 of the AES cipher.
package gf

import (
	"github.com/tamnd/math3-handbook/examples/A4/fpoly"
)

// PrimeFactors returns the distinct primes that divide m >= 1, in
// increasing order.
func PrimeFactors(m int) []int {
	var ps []int
	for l := 2; l*l <= m; l++ {
		if m%l == 0 {
			ps = append(ps, l)
			for m%l == 0 {
				m /= l
			}
		}
	}
	if m > 1 {
		ps = append(ps, m)
	}
	return ps
}

// IsGenerator reports whether the nonzero class a generates the group of
// units of the field q, of order m = q.Size() - 1. The order of a divides
// m, and it is less than m exactly when it divides m/l for some prime l
// that divides m. So a is a generator exactly when a^(m/l) != 1 for each l.
func IsGenerator(q fpoly.Quotient, a fpoly.Poly) bool {
	one := fpoly.New(q.P(), 1)
	m := q.Size() - 1
	if q.Reduce(a).IsZero() {
		return false
	}
	// region generator
	for _, l := range PrimeFactors(m) {
		if q.Pow(a, m/l).Equal(one) {
			return false // the order of a divides m/l
		}
	}
	return true
	// endregion
}

// Generator returns the first generator of the group of units of the field
// q, in the order of Elem. A field has phi(q - 1) generators, so the search
// ends soon.
func Generator(q fpoly.Quotient) fpoly.Poly {
	for i := 1; i < q.Size(); i++ {
		if a := q.Elem(i); IsGenerator(q, a) {
			return a
		}
	}
	panic("gf: no generator; the modulus is not irreducible")
}

// Generators counts the generators of the group of units of the field q.
func Generators(q fpoly.Quotient) int {
	c := 0
	for i := 1; i < q.Size(); i++ {
		if IsGenerator(q, q.Elem(i)) {
			c++
		}
	}
	return c
}

// Phi returns Euler's phi(m), the number of k in 1, ..., m prime to m.
func Phi(m int) int {
	r := m
	for _, l := range PrimeFactors(m) {
		r = r / l * (l - 1)
	}
	return r
}

// frobPow returns x^(p^k) modulo f, by k steps of raising to the power p.
func frobPow(f fpoly.Poly, k int) fpoly.Poly {
	h := fpoly.X(f.P).Mod(f)
	for range k {
		h = fpoly.PowMod(h, f.P, f)
	}
	return h
}

// Rabin reports whether f, monic of degree n >= 1 over F_p, is irreducible.
// By Rabin's test, f is irreducible exactly when f divides x^(p^n) - x and
// gcd(f, x^(p^(n/l)) - x) = 1 for every prime l that divides n.
func Rabin(f fpoly.Poly) bool {
	n := f.Deg()
	if n < 1 {
		return false
	}
	x := fpoly.X(f.P)
	// region rabin
	if !frobPow(f, n).Sub(x).Mod(f).IsZero() {
		return false // f does not divide x^(p^n) - x
	}
	for _, l := range PrimeFactors(n) {
		h := frobPow(f, n/l).Sub(x) // x^(p^(n/l)) - x, modulo f
		if fpoly.GCD(f, h).Deg() > 0 {
			return false // f has a factor of degree dividing n/l
		}
	}
	return true
	// endregion
}

// Monics returns the p^d monic polynomials of degree d over F_p.
func Monics(p, d int) []fpoly.Poly {
	total := 1
	for range d {
		total *= p
	}
	out := make([]fpoly.Poly, 0, total)
	for k := range total {
		c := make([]int, d+1)
		for i, m := 0, k; i < d; i++ {
			c[i], m = m%p, m/p
		}
		c[d] = 1
		out = append(out, fpoly.New(p, c...))
	}
	return out
}

// Irreducibles returns the monic irreducible polynomials of degree d over
// F_p, found by Rabin's test.
func Irreducibles(p, d int) []fpoly.Poly {
	var out []fpoly.Poly
	for _, f := range Monics(p, d) {
		if Rabin(f) {
			out = append(out, f)
		}
	}
	return out
}

// Mobius returns the Mobius function mu(n): 0 when a square divides n, and
// (-1)^k when n is a product of k distinct primes.
func Mobius(n int) int {
	ps := PrimeFactors(n)
	r := 1
	for _, l := range ps {
		if (n/l)%l == 0 {
			return 0
		}
		r = -r
	}
	return r
}

// CountIrreducible returns N_p(n), the number of monic irreducible
// polynomials of degree n over F_p, by Mobius inversion of Gauss's formula:
// N_p(n) = (1/n) sum over d | n of mu(d) p^(n/d).
func CountIrreducible(p, n int) int {
	s := 0
	for d := 1; d <= n; d++ {
		if n%d == 0 {
			t := 1
			for range n / d {
				t *= p
			}
			s += Mobius(d) * t
		}
	}
	return s / n
}

// Conjugates returns a, a^p, a^(p^2), ..., up to the first repeat: the
// orbit of a under the Frobenius map of the field q.
func Conjugates(q fpoly.Quotient, a fpoly.Poly) []fpoly.Poly {
	a = q.Reduce(a)
	out := []fpoly.Poly{a}
	for b := q.Pow(a, q.P()); !b.Equal(a); b = q.Pow(b, q.P()) {
		out = append(out, b)
	}
	return out
}

// MinPoly returns the minimal polynomial of a over F_p: the product of
// y - c over the conjugates c of a. Its coefficients are classes of the
// field q; MinPoly checks that each is a constant, an element of F_p, and
// panics if not.
func MinPoly(q fpoly.Quotient, a fpoly.Poly) fpoly.Poly {
	p := q.P()
	m := []fpoly.Poly{fpoly.New(p, 1)} // the coefficients in q, constant first
	for _, c := range Conjugates(q, a) {
		next := make([]fpoly.Poly, len(m)+1) // m (y - c)
		for i := range next {
			next[i] = fpoly.Zero(p)
		}
		for i, b := range m {
			next[i+1] = q.Add(next[i+1], b)
			next[i] = q.Sub(next[i], q.Mul(b, c))
		}
		m = next
	}
	out := make([]int, len(m))
	for i, b := range m {
		if b.Deg() > 0 {
			panic("gf: a coefficient of the minimal polynomial is not in F_p")
		}
		out[i] = b.Coeff(0)
	}
	return fpoly.New(p, out...)
}

// FixedCount returns the number of elements a of the field q with
// a^(p^m) = a: the size of the fixed field of the m-th power of the
// Frobenius map.
func FixedCount(q fpoly.Quotient, m int) int {
	c := 0
	for _, a := range q.Elements() {
		b := a
		for range m {
			b = q.Pow(b, q.P())
		}
		if b.Equal(a) {
			c++
		}
	}
	return c
}

// Step returns the next state of the linear feedback shift register with
// feedback polynomial f, monic of degree n over F_p. The state s holds n
// cells s[0], ..., s[n-1], the coefficients of a class of F_p[x]/(f), and
// one step multiplies the class by x.
func Step(f fpoly.Poly, s []int) []int {
	n, p := f.Deg(), f.P
	// region lfsr
	top := s[n-1] // the cell that leaves the register
	next := make([]int, n)
	for i := range n {
		prev := 0
		if i > 0 {
			prev = s[i-1] // each cell moves up by one
		}
		next[i] = ((prev-top*f.Coeff(i))%p + p) % p // x^n = -(f_0 + ... ) feeds back
	}
	return next
	// endregion
}

// Period returns the number of steps after which the register with
// feedback f first returns to the state s, nonzero, and 0 when it never
// does (when f(0) = 0 the register can lose its state).
func Period(f fpoly.Poly, s []int) int {
	start := append([]int(nil), s...)
	same := func(a []int) bool {
		for i := range a {
			if a[i] != start[i] {
				return false
			}
		}
		return true
	}
	limit := 1
	for range f.Deg() {
		limit *= f.P
	}
	for k := 1; k <= limit; k++ {
		s = Step(f, s)
		if same(s) {
			return k
		}
	}
	return 0
}

// AESPoly is x^8 + x^4 + x^3 + x + 1, the modulus of the AES field F_256.
const AESPoly = 0x11B

// MulByte multiplies two bytes in F_256 = F_2[x]/(x^8 + x^4 + x^3 + x + 1).
// A byte b7 ... b0 stands for b7 x^7 + ... + b0; addition is XOR.
func MulByte(a, b byte) byte {
	var r byte
	// region aesmul
	for b != 0 {
		if b&1 == 1 {
			r ^= a // add a x^k when the bit k of b is 1
		}
		hi := a & 0x80
		a <<= 1 // a times x
		if hi != 0 {
			a ^= AESPoly & 0xFF // x^8 = x^4 + x^3 + x + 1
		}
		b >>= 1
	}
	// endregion
	return r
}

// InvByte returns the inverse of a nonzero byte in F_256, as a^254, since
// a^255 = 1; it returns 0 for 0, as AES does.
func InvByte(a byte) byte {
	r, b := byte(1), a
	for e := 254; e > 0; e >>= 1 {
		if e&1 == 1 {
			r = MulByte(r, b)
		}
		b = MulByte(b, b)
	}
	if a == 0 {
		return 0
	}
	return r
}
