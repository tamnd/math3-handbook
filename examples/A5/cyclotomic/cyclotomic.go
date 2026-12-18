// Package cyclotomic computes with roots of unity, as in Chapter 7 of A5.
// It finds the cyclotomic polynomials over Z by dividing x^n - 1 by the
// polynomials of the proper divisors of n, forms the Gauss periods of a
// prime and the integer polynomial whose roots they are, and predicts the
// degrees of the factors of a cyclotomic polynomial modulo a prime q from
// the order of q modulo n.
package cyclotomic

import (
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/A4/zpoly"
)

// Totient returns the number of a in 1..n with gcd(a, n) = 1.
func Totient(n int) int {
	r, m := n, n
	for l := 2; l*l <= m; l++ {
		if m%l == 0 {
			r = r / l * (l - 1)
			for m%l == 0 {
				m /= l
			}
		}
	}
	if m > 1 {
		r = r / m * (m - 1)
	}
	return r
}

// region phi

var memo = map[int]zpoly.Poly{}

// Phi returns the cyclotomic polynomial Phi_n over Z. Since x^n - 1 is the
// product of Phi_d over the divisors d of n, Phi_n is x^n - 1 divided by
// Phi_d for each proper divisor d. Each Phi_d is monic, so each division
// is exact over Z and leaves integer coefficients.
func Phi(n int) zpoly.Poly {
	if f, ok := memo[n]; ok {
		return f
	}
	f := zpoly.Monomial(1, n).Sub(zpoly.New(1)) // x^n - 1
	for d := 1; d < n; d++ {
		if n%d == 0 {
			q, r, err := zpoly.DivModMonic(f, Phi(d))
			if err != nil || !r.IsZero() {
				panic("cyclotomic: inexact division")
			}
			f = q
		}
	}
	memo[n] = f
	return f
}

// endregion

// MultOrder returns the order of q modulo n, the least e >= 1 with
// q^e = 1 mod n. It needs gcd(q, n) = 1 and n >= 2.
func MultOrder(q, n int) int {
	a, e := q%n, 1
	for a != 1 {
		a = a * q % n
		e++
	}
	return e
}

// PrimitiveRootMod returns the least generator of (Z/pZ)^x for a prime p.
func PrimitiveRootMod(p int) int {
	for g := 2; g < p; g++ {
		if MultOrder(g, p) == p-1 {
			return g
		}
	}
	return 1 // p = 2
}

// region periods

// Periods returns the Gauss periods of length f for the prime p, where f
// divides p - 1. With g a generator mod p and e = (p-1)/f, the i-th period
// is the sum of zeta^(g^(i + e k)) for k = 0, ..., f-1, with zeta the root
// exp(2 pi i/p). The e periods are the sums over the cosets of the
// subgroup of order f.
func Periods(p, f int) []complex128 {
	e := (p - 1) / f
	g := PrimitiveRootMod(p)
	pow := make([]int, p-1) // pow[k] = g^k mod p
	pow[0] = 1
	for k := 1; k < p-1; k++ {
		pow[k] = pow[k-1] * g % p
	}
	eta := make([]complex128, e)
	for i := 0; i < e; i++ {
		for k := 0; k < f; k++ {
			a := float64(pow[i+e*k])
			eta[i] += cmplx.Exp(complex(0, 2*math.Pi*a/float64(p)))
		}
	}
	return eta
}

// PeriodPolynomial returns the coefficients, constant term first, of the
// product of x - eta over the periods eta of length f for p. The Galois
// group permutes the periods, so the coefficients are integers; the
// function rounds the floating values to the nearest integer.
func PeriodPolynomial(p, f int) []int64 {
	c := []complex128{1}
	for _, eta := range Periods(p, f) {
		d := make([]complex128, len(c)+1)
		for i, a := range c {
			d[i+1] += a     // x times a x^i
			d[i] -= eta * a // -eta times a x^i
		}
		c = d
	}
	out := make([]int64, len(c))
	for i, a := range c {
		out[i] = int64(math.Round(real(a)))
	}
	return out
}

// endregion

// region modq

// ModQDegrees returns the degrees of the irreducible factors of Phi_n
// modulo a prime q that does not divide n: phi(n)/e factors, each of
// degree e, the order of q modulo n. The Frobenius map a -> a^q acts on
// the primitive n-th roots as zeta -> zeta^q, and its orbits have e
// elements.
func ModQDegrees(n, q int) []int {
	if n == 1 {
		return []int{1}
	}
	e := MultOrder(q, n)
	ds := make([]int, Totient(n)/e)
	for i := range ds {
		ds[i] = e
	}
	return ds
}

// endregion
