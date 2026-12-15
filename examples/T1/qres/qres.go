// Package qres computes Legendre symbols and square roots modulo a prime, for
// Chapter 3 of T1.
package qres

import "github.com/tamnd/math3-handbook/examples/T1/modarith"

// Legendre returns the Legendre symbol (a/p) for an odd prime p: 0 when p
// divides a, 1 when a is a quadratic residue and -1 when it is a nonresidue.
func Legendre(a, p uint64) int {
	// region legendre
	r := modarith.PowMod(a%p, (p-1)/2, p) // Euler's criterion
	switch r {
	case 0:
		return 0
	case 1:
		return 1
	}
	return -1 // r = p - 1
	// endregion
}

// LeastNonresidue returns the least quadratic nonresidue modulo the odd
// prime p.
func LeastNonresidue(p uint64) uint64 {
	z := uint64(2)
	for Legendre(z, p) != -1 {
		z++
	}
	return z
}

// Sqrt returns x with x^2 ≡ a (mod p) and true, for an odd prime p. It
// returns 0 and false when a is a nonresidue.
func Sqrt(a, p uint64) (uint64, bool) {
	a %= p
	if a == 0 {
		return 0, true
	}
	if Legendre(a, p) != 1 {
		return 0, false
	}
	// region sqrt
	if p%4 == 3 {
		return modarith.PowMod(a, (p+1)/4, p), true
	}
	q, m := p-1, 0
	for q%2 == 0 {
		q /= 2
		m++ // p - 1 = 2^m q with q odd
	}
	c := modarith.PowMod(LeastNonresidue(p), q, p) // order 2^m
	t := modarith.PowMod(a, q, p)                  // the error
	x := modarith.PowMod(a, (q+1)/2, p)            // x^2 ≡ a t
	for t != 1 {
		i, u := 0, t
		for u != 1 {
			u = modarith.MulMod(u, u, p)
			i++ // t has order 2^i, and i < m
		}
		b := c
		for j := 0; j < m-i-1; j++ {
			b = modarith.MulMod(b, b, p) // b has order 2^(i+1)
		}
		x = modarith.MulMod(x, b, p)
		c = modarith.MulMod(b, b, p) // order 2^i
		t = modarith.MulMod(t, c, p) // order below 2^i
		m = i
	}
	return x, true
	// endregion
}
