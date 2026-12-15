// Package primality tests numbers for primality, for Chapter 11 of T1: the
// Fermat test, the Solovay-Strassen test, the Miller-Rabin test with fixed
// bases for 64-bit numbers and with random bases for large numbers, and the
// Lucas-Lehmer test for the Mersenne numbers 2^p - 1.
package primality

import (
	"math/big"
	"math/rand"

	"github.com/tamnd/math3-handbook/examples/T1/modarith"
	"github.com/tamnd/math3-handbook/examples/T1/qres"
)

// region fermat

// Fermat reports whether n >= 2 passes the Fermat test to the base a, that
// is, whether a^(n-1) ≡ 1 (mod n). A prime n passes for every a with
// gcd(a, n) = 1. A composite n that passes is a pseudoprime to the base a.
func Fermat(n, a uint64) bool {
	return modarith.PowMod(a, n-1, n) == 1
}

// endregion

// region solovay

// Euler reports whether the odd n >= 3 passes the Solovay-Strassen test to
// the base a, that is, whether a^((n-1)/2) ≡ (a/n) (mod n) with the Jacobi
// symbol (a/n), and (a/n) is not 0.
func Euler(n, a uint64) bool {
	j := qres.Jacobi(a, n)
	x := modarith.PowMod(a, (n-1)/2, n)
	return (j == 1 && x == 1) || (j == -1 && x == n-1)
}

// endregion

// region miller-rabin

// Strong reports whether the odd n >= 3 passes the Miller-Rabin test to the
// base a, with 1 <= a < n. Write n - 1 = 2^s d with d odd. Then n passes
// when a^d ≡ 1 or a^(2^r d) ≡ -1 (mod n) for some r < s.
func Strong(n, a uint64) bool {
	d, s := n-1, 0
	for d%2 == 0 {
		d /= 2
		s++
	}
	x := modarith.PowMod(a, d, n)
	if x == 1 || x == n-1 {
		return true
	}
	for r := 1; r < s; r++ {
		x = modarith.MulMod(x, x, n)
		if x == n-1 {
			return true
		}
		if x == 1 {
			return false // a square root of 1 that is not ±1
		}
	}
	return false
}

// bases are the first twelve primes. No composite n < 3.18 × 10^23 passes
// the test to all twelve, so they decide every n < 2^64.
var bases = []uint64{2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37}

// IsPrime reports whether n is prime, for every n < 2^64.
func IsPrime(n uint64) bool {
	if n < 2 {
		return false
	}
	for _, p := range bases {
		if n%p == 0 {
			return n == p
		}
	}
	for _, a := range bases {
		if !Strong(n, a) {
			return false
		}
	}
	return true
}

// endregion

// region miller-rabin-big

// ProbablyPrime runs the Miller-Rabin test on n >= 2 with k random bases. It
// returns false only for a composite n. A composite n passes with
// probability at most 4^(-k).
func ProbablyPrime(n *big.Int, k int, rnd *rand.Rand) bool {
	one := big.NewInt(1)
	if n.Cmp(big.NewInt(4)) < 0 {
		return n.Cmp(one) > 0
	}
	if n.Bit(0) == 0 {
		return false
	}
	m := new(big.Int).Sub(n, one) // n - 1 = 2^s d
	s := m.TrailingZeroBits()
	d := new(big.Int).Rsh(m, s)
	limit := new(big.Int).Sub(n, big.NewInt(3))
	a, x := new(big.Int), new(big.Int)
	for range k {
		a.Rand(rnd, limit).Add(a, big.NewInt(2)) // 2 <= a <= n - 2
		x.Exp(a, d, n)
		if x.Cmp(one) == 0 || x.Cmp(m) == 0 {
			continue
		}
		passed := false
		for r := uint(1); r < s && !passed; r++ {
			x.Mul(x, x).Mod(x, n)
			passed = x.Cmp(m) == 0
		}
		if !passed {
			return false
		}
	}
	return true
}

// endregion

// region lucas-lehmer

// LucasLehmer reports whether the Mersenne number M = 2^p - 1 is prime, for
// an odd prime p. It computes s_0 = 4 and s_(k+1) = s_k^2 - 2 modulo M, and
// M is prime exactly when s_(p-2) ≡ 0 (mod M).
func LucasLehmer(p uint) bool {
	two := big.NewInt(2)
	m := new(big.Int).Lsh(big.NewInt(1), p)
	m.Sub(m, big.NewInt(1))
	s := big.NewInt(4)
	for range p - 2 {
		s.Mul(s, s).Sub(s, two).Mod(s, m)
	}
	return s.Sign() == 0
}

// endregion
