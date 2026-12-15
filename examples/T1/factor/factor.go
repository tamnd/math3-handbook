// Package factor finds factors of integers, for Chapter 11 of T1: Fermat's
// method of a difference of squares, Pollard's p - 1 method and Pollard's
// rho method with Floyd's cycle method.
package factor

import (
	"math/bits"

	"github.com/tamnd/math3-handbook/examples/T1/modarith"
	"github.com/tamnd/math3-handbook/examples/T1/primality"
)

func gcd(a, b uint64) uint64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// isqrt returns the largest r with r^2 <= n.
func isqrt(n uint64) uint64 {
	if n == 0 {
		return 0
	}
	r := uint64(1) << ((bits.Len64(n) + 1) / 2) // r^2 >= n
	for {
		s := (r + n/r) / 2
		if s >= r {
			return r
		}
		r = s
	}
}

// region fermat-factor

// Fermat returns a <= b with n = ab, for an odd n >= 3. It tries
// x = ceil(sqrt(n)), x + 1, ... until x^2 - n is a square y^2, and returns
// x - y and x + y. For a prime n it returns 1 and n. The squares x^2 must
// fit in 64 bits, which holds for n < 2^32 and for larger n with two close
// factors.
func Fermat(n uint64) (uint64, uint64) {
	x := isqrt(n)
	if x*x < n {
		x++
	}
	for {
		r := x*x - n
		y := isqrt(r)
		if y*y == r {
			return x - y, x + y
		}
		x++
	}
}

// endregion

// region pollard-p-1

// PMinus1 runs Pollard's p - 1 method on n >= 5 with the bound B. It
// computes a = 3^M mod n, where M is the product of the largest powers of
// the primes q <= B that are at most B, and returns gcd(a - 1, n) when it
// is a proper factor of n. Each prime p | n whose p - 1 has all its prime
// powers at most B divides the gcd.
func PMinus1(n, B uint64) (uint64, bool) {
	a := uint64(3) // not 2, which has a small order modulo 2^k ± 1
	for q := uint64(2); q <= B; q++ {
		if !smallPrime(q) {
			continue
		}
		qk := q
		for qk <= B/q {
			qk *= q
		}
		a = modarith.PowMod(a, qk, n)
	}
	g := gcd((a+n-1)%n, n)
	return g, 1 < g && g < n
}

// endregion

func smallPrime(q uint64) bool {
	for d := uint64(2); d*d <= q; d++ {
		if q%d == 0 {
			return false
		}
	}
	return q >= 2
}

// region pollard-rho

// Rho runs Pollard's rho method on a composite n with 4 <= n < 2^63, with
// the map x -> x^2 + c (mod n). Floyd's method moves x one step and y two
// steps at a time, until gcd(x - y, n) > 1. It returns that gcd and whether
// it is a proper factor; if not, try another c.
func Rho(n, c uint64) (uint64, bool) {
	f := func(x uint64) uint64 { return (modarith.MulMod(x, x, n) + c) % n }
	x, y, d := uint64(2), uint64(2), uint64(1)
	for d == 1 {
		x = f(x)
		y = f(f(y))
		d = gcd(max(x, y)-min(x, y), n)
	}
	return d, d != n
}

// endregion

// Factor returns the prime factors of n < 2^63 in increasing order, with
// repetition. It splits n with Rho and tests the parts with IsPrime.
func Factor(n uint64) []uint64 {
	if n < 2 {
		return nil
	}
	var out []uint64
	var split func(m uint64)
	split = func(m uint64) {
		if m == 1 {
			return
		}
		if primality.IsPrime(m) {
			out = append(out, m)
			return
		}
		if m%2 == 0 {
			out = append(out, 2)
			split(m / 2)
			return
		}
		for c := uint64(1); ; c++ {
			if d, ok := Rho(m, c); ok {
				split(d)
				split(m / d)
				return
			}
		}
	}
	split(n)
	for i := 1; i < len(out); i++ {
		for j := i; j > 0 && out[j] < out[j-1]; j-- {
			out[j], out[j-1] = out[j-1], out[j]
		}
	}
	return out
}
