// Package limits computes the terms of a sequence and the index N of the definition of a limit, in exact
// rational arithmetic (N1, Chapter 2).
package limits

import "math/big"

// Seq is a sequence of rational numbers: Seq(n) is the term a_n, for n >= 1.
type Seq func(n int64) *big.Rat

// Terms returns the first k terms a_1 to a_k.
func Terms(a Seq, k int64) []*big.Rat {
	out := make([]*big.Rat, 0, k)
	for n := int64(1); n <= k; n++ {
		out = append(out, a(n))
	}
	return out
}

// region index

// Index returns the smallest N <= max such that |a_n - L| < eps for every n with N <= n <= max,
// or max+1 if even a_max fails. It looks only at the terms up to max: a proof must cover the rest.
func Index(a Seq, L, eps *big.Rat, max int64) int64 {
	d := new(big.Rat)
	N := max + 1
	for n := max; n >= 1; n-- {
		d.Sub(a(n), L)
		d.Abs(d)
		if d.Cmp(eps) >= 0 {
			break // a_n is outside the band, so N cannot be n or smaller
		}
		N = n
	}
	return N
}

// endregion
