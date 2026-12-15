// Package modpow computes powers modulo n by square and multiply, the method
// of Chapter 9 of F1 Proofs.
//
// The text prints the regions between a line "// region <name>" and the next
// line "// endregion".
package modpow

import "math/bits"

// mulMod returns a*b mod n without overflow: the product has 128 bits.
func mulMod(a, b, n uint64) uint64 {
	hi, lo := bits.Mul64(a, b)
	return bits.Rem64(hi, lo, n)
}

// region modpow

// Pow returns a^k mod n for n >= 1. It reads the bits of k from the right:
// each step squares the power a^(2^i), and multiplies it into the result
// when bit i of k is 1. So it makes about 2 log2(k) multiplications.
func Pow(a, k, n uint64) uint64 {
	result := 1 % n
	a %= n
	for k > 0 {
		if k&1 == 1 {
			result = mulMod(result, a, n)
		}
		a = mulMod(a, a, n)
		k >>= 1
	}
	return result
}

// endregion
