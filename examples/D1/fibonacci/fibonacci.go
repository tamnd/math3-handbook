// Package fibonacci computes the Fibonacci numbers in three ways: by the recurrence, by fast doubling with big
// integers, and by Binet's formula in floating point. It also finds the period of the Fibonacci numbers modulo m.
package fibonacci

import (
	"math"
	"math/big"
	"math/bits"
)

// Iter returns F_n by the recurrence F_{k+2} = F_{k+1} + F_k. The value fits in a uint64 for n <= 93.
func Iter(n int) uint64 {
	// region iter
	a, b := uint64(0), uint64(1) // F_0 and F_1
	for k := 0; k < n; k++ {
		a, b = b, a+b // from (F_k, F_{k+1}) to (F_{k+1}, F_{k+2})
	}
	return a
	// endregion
}

// FastDoubling returns F_n as a big integer, with about log2(n) steps of doubling.
func FastDoubling(n int) *big.Int {
	// region doubling
	a, b := big.NewInt(0), big.NewInt(1) // a = F_k and b = F_{k+1}, for k = 0
	for i := bits.Len(uint(n)) - 1; i >= 0; i-- {
		t := new(big.Int).Lsh(b, 1)
		t.Sub(t, a)
		c := new(big.Int).Mul(a, t) // F_{2k} = F_k (2 F_{k+1} - F_k)
		d := new(big.Int).Mul(a, a)
		d.Add(d, new(big.Int).Mul(b, b)) // F_{2k+1} = F_k^2 + F_{k+1}^2
		if n>>i&1 == 1 {
			c.Add(c, d) // F_{2k+2} = F_{2k} + F_{2k+1}
			c, d = d, c // now k becomes 2k + 1
		}
		a, b = c, d // k is now 2k or 2k + 1: the bits of n read so far
	}
	return a
	// endregion
}

// Phi is the golden ratio (1 + sqrt 5) / 2.
var Phi = (1 + math.Sqrt(5)) / 2

// Binet returns phi^n / sqrt 5 rounded to the nearest integer, in float64 arithmetic.
func Binet(n int) float64 {
	return math.Round(math.Pow(Phi, float64(n)) / math.Sqrt(5))
}

// FirstBinetFailure returns the least n <= 93 for which Binet(n) differs from F_n, or -1 if there is none.
func FirstBinetFailure() int {
	for n := 0; n <= 93; n++ {
		if b := Binet(n); b >= 1<<64 || uint64(b) != Iter(n) {
			return n
		}
	}
	return -1
}

// Period returns the least p >= 1 with F_{k+p} = F_k mod m for all k, for m >= 2.
func Period(m int) int {
	a, b := 0, 1
	for p := 1; ; p++ {
		a, b = b, (a+b)%m
		if a == 0 && b == 1 {
			return p
		}
	}
}
