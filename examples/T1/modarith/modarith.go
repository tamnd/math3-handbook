// Package modarith computes in the integers modulo n, the ring Z/nZ of
// Chapter 1 of T1: products and powers, inverses, the Chinese remainder
// theorem by Garner's method, and the lifting of roots of a polynomial to
// prime powers. The residues are uint64 values in 0, 1, ..., n-1. Later
// chapters of T1 import the package.
package modarith

import "math/bits"

// MulMod returns ab mod n for n >= 1. The product is formed in 128 bits, so
// it does not overflow.
func MulMod(a, b, n uint64) uint64 {
	hi, lo := bits.Mul64(a%n, b%n)
	return bits.Rem64(hi, lo, n)
}

// PowMod returns a^e mod n for n >= 1. It reads the binary digits of e from
// the left: for each digit after the first it squares, and when the digit is
// 1 it also multiplies by a. So it makes at most 2 log2(e) products.
func PowMod(a, e, n uint64) uint64 {
	if n == 1 {
		return 0
	}
	if e == 0 {
		return 1
	}
	a %= n
	// region powmod
	r := a // the power of a whose exponent is the first digit of e
	for i := bits.Len64(e) - 2; i >= 0; i-- {
		r = MulMod(r, r, n) // the exponent doubles
		if e>>uint(i)&1 == 1 {
			r = MulMod(r, a, n) // the exponent grows by 1
		}
	}
	return r
	// endregion
}

// Inverse returns the inverse of a modulo n and true when gcd(a, n) = 1, and
// 0 and false when gcd(a, n) > 1. The modulus n must satisfy 1 <= n < 2^63.
func Inverse(a, n uint64) (uint64, bool) {
	// region inverse
	// At each step r0 ≡ s0·a and r1 ≡ s1·a (mod n).
	r0, r1 := int64(n), int64(a%n)
	s0, s1 := int64(0), int64(1)
	for r1 != 0 {
		q := r0 / r1
		r0, r1 = r1, r0-q*r1
		s0, s1 = s1, s0-q*s1
	}
	if r0 != 1 {
		return 0, false // r0 = gcd(a, n) > 1
	}
	if s0 < 0 {
		s0 += int64(n)
	}
	return uint64(s0), true
	// endregion
}

// CRT returns the x with 0 <= x < m[0]m[1]...m[k-1] and x ≡ a[i] (mod m[i])
// for each i, by Garner's method, and true. The slices must have the same
// length k >= 1, each m[i] must be at least 1 and less than 2^63, and the
// product of the moduli must be less than 2^64. CRT returns false when two
// moduli are not coprime.
func CRT(a, m []uint64) (uint64, bool) {
	// region garner
	x, M := a[0]%m[0], m[0] // x solves the first i congruences, modulo M
	for i := 1; i < len(m); i++ {
		u, ok := Inverse(M%m[i], m[i])
		if !ok {
			return 0, false
		}
		d := (a[i]%m[i] + m[i] - x%m[i]) % m[i] // a[i] - x modulo m[i]
		v := MulMod(d, u, m[i])                 // the next mixed-radix digit
		x += v * M                              // now x ≡ a[i] (mod m[i]) too
		M *= m[i]
	}
	return x, true
	// endregion
}

// Eval returns f(x) mod n for n >= 1, where f[j] is the coefficient of x^j.
// The modulus must be less than 2^63.
func Eval(f []int64, x, n uint64) uint64 {
	r := uint64(0)
	for j := len(f) - 1; j >= 0; j-- {
		c := uint64((f[j]%int64(n) + int64(n)) % int64(n))
		r = (MulMod(r, x, n) + c) % n
	}
	return r
}

// Deriv returns the coefficients of the derivative f' of the polynomial f:
// the coefficient of x^(j-1) in f' is j times the coefficient of x^j in f.
func Deriv(f []int64) []int64 {
	if len(f) <= 1 {
		return []int64{0}
	}
	d := make([]int64, len(f)-1)
	for j := 1; j < len(f); j++ {
		d[j-1] = int64(j) * f[j]
	}
	return d
}

// Lift takes a root a of f modulo the prime p with f'(a) ≢ 0 (mod p), and
// returns the root of f modulo p^k that is congruent to a modulo p, and true.
// It returns false when a is not a root modulo p or f'(a) ≡ 0 (mod p). The
// power p^k must be less than 2^63.
func Lift(f []int64, a, p uint64, k int) (uint64, bool) {
	a %= p
	if Eval(f, a, p) != 0 {
		return 0, false
	}
	u, ok := Inverse(Eval(Deriv(f), a, p), p)
	if !ok {
		return 0, false
	}
	// region hensel
	q := p // a is a root of f modulo q = p^j
	for j := 1; j < k; j++ {
		c := Eval(f, a, q*p) / q // f(a) ≡ c·q (mod pq)
		t := MulMod(p-c, u, p)   // t ≡ -c / f'(a) (mod p)
		a += t * q               // a root modulo pq
		q *= p
	}
	return a, true
	// endregion
}
