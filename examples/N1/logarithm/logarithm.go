// Package logarithm bounds the integral of 1/t from 1 to x by lower and upper
// sums in exact rational arithmetic, an example of N1 Chapter 11.
package logarithm

import "math/big"

// Bounds returns the lower and the upper sum of 1/t on [1, x] for the partition
// into n equal pieces, for a rational x > 1. The function 1/t decreases, so on
// each piece its infimum is the value at the right end and its supremum the
// value at the left end. The integral l(x) lies between the two sums.
func Bounds(x *big.Rat, n int) (lower, upper *big.Rat) {
	// region bounds
	one := big.NewRat(1, 1)
	h := new(big.Rat).Sub(x, one)
	h.Quo(h, big.NewRat(int64(n), 1)) // the width of each piece
	lower, upper = new(big.Rat), new(big.Rat)
	t := new(big.Rat).Set(one) // the left end of the current piece
	for k := 1; k <= n; k++ {
		upper.Add(upper, new(big.Rat).Inv(t)) // M_k = 1/x_{k-1}
		t.Add(t, h)
		lower.Add(lower, new(big.Rat).Inv(t)) // m_k = 1/x_k
	}
	lower.Mul(lower, h)
	upper.Mul(upper, h)
	return lower, upper
	// endregion
}

// HarmonicBlock returns 1/(n+1) + 1/(n+2) + ... + 1/(2n), the lower sum of
// 1/t on [1, 2] with n equal pieces.
func HarmonicBlock(n int) *big.Rat {
	s := new(big.Rat)
	for k := n + 1; k <= 2*n; k++ {
		s.Add(s, big.NewRat(1, int64(k)))
	}
	return s
}
