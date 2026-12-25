// Package completion computes in adic completions to finite precision: roots of polynomials modulo p^n by Newton's
// method, power series over F_p truncated at a degree, and the p-adic digits of a fraction. Mul, Inverse and Digits
// compute with int64: they need a prime p < 2^31, and |a|, |b| < 2^31 in Digits, |f[i]| < 2^31 in Mul and Inverse.
package completion

import "math/big"

// This file serves A7, Chapter 8, "Completion and the Artin-Rees lemma".

// Eval returns f(a) and f'(a) modulo q. The polynomial f has the coefficient f[i] at x^i.
func Eval(f []int64, a, q *big.Int) (y, d *big.Int) {
	y, d = new(big.Int), new(big.Int)
	for i := len(f) - 1; i >= 0; i-- { // Horner's rule for the value and the derivative
		d.Mul(d, a).Add(d, y).Mod(d, q)
		y.Mul(y, a).Add(y, big.NewInt(f[i])).Mod(y, q)
	}
	return y, d
}

// Newton lifts a simple root a0 of f modulo a prime p to a root modulo p^n, for n >= 1. It reports false when a0 is
// not a root of f modulo p, or not a simple one.
func Newton(f []int64, a0, prime int64, n int) (*big.Int, bool) {
	p := big.NewInt(prime)
	a := new(big.Int).Mod(big.NewInt(a0), p)
	if y, d := Eval(f, a, p); y.Sign() != 0 || d.Sign() == 0 {
		return nil, false
	}
	// region newton
	for e := 1; e < n; { // a is a root modulo p^e
		e = min(2*e, n)
		q := new(big.Int).Exp(p, big.NewInt(int64(e)), nil)
		y, d := Eval(f, a, q)
		d.ModInverse(d, q)              // f'(a) is a unit modulo p, so modulo q as well
		a.Sub(a, y.Mul(y, d)).Mod(a, q) // the Newton step a - f(a)/f'(a)
	}
	// endregion
	return a, true
}

// Mul returns the product of two power series over F_p modulo x^n, where n is the length of the shorter one. The
// coefficients lie in 0, ..., p-1.
func Mul(f, g []int64, p int64) []int64 {
	h := make([]int64, min(len(f), len(g)))
	for n := range h {
		for i := 0; i <= n; i++ {
			h[n] = (h[n] + f[i]*g[n-i]) % p
		}
		h[n] = (h[n] + p) % p // the operator % of Go keeps the sign of a negative number
	}
	return h
}

// Inverse returns the inverse of the power series f over F_p modulo x^len(f). The coefficients lie in 0, ..., p-1. It
// reports false when the constant term of f is 0, since then f is not a unit.
func Inverse(f []int64, p int64) ([]int64, bool) {
	g := make([]int64, len(f))
	if len(f) == 0 {
		return g, true // modulo x^0 every series is 0 and also 1
	}
	b := new(big.Int).ModInverse(big.NewInt(f[0]), big.NewInt(p))
	if b == nil {
		return nil, false
	}
	inv := b.Int64()
	// region power-series
	g[0] = inv
	for n := 1; n < len(f); n++ {
		var s int64 // the coefficient of x^n in f*g without the term f_0*g_n
		for i := 1; i <= n; i++ {
			s = (s + f[i]*g[n-i]) % p
		}
		g[n] = (p - s) % p * inv % p // so that the coefficient of x^n in f*g is 0
	}
	// endregion
	return g, true
}

// Digits returns the first n digits of the p-adic integer a/b, where the prime p does not divide b. It reports false
// when p divides b.
func Digits(a, b, p int64, n int) ([]int64, bool) {
	c := new(big.Int).ModInverse(big.NewInt(b), big.NewInt(p))
	if c == nil {
		return nil, false
	}
	digits := make([]int64, n)
	for i := range digits {
		d := ((a%p*c.Int64())%p + p) % p // the digit d with a = d*b modulo p
		digits[i] = d
		a = (a - d*b) / p // a/b = d + p*(a'/b)
	}
	return digits, true
}
