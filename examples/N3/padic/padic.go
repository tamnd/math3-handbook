// Package padic computes the p-adic valuation and the p-adic absolute value
// of a rational number with math/big, as in N3 Chapter 1
// (alg:ms-p-adic-valuation).
package padic

import "math/big"

// count returns the exponent of the prime p in the positive integer n.
func count(n, p *big.Int) int {
	// region count
	k := 0
	q, r := new(big.Int), new(big.Int)
	m := new(big.Int).Set(n)
	for {
		q.QuoRem(m, p, r)
		if r.Sign() != 0 {
			return k
		}
		m.Set(q) // p divides m: divide it out
		k++
	}
	// endregion
}

// Valuation returns v_p(x), the exponent of the prime p in the nonzero
// rational x. It panics for x = 0, where v_p is infinite.
func Valuation(x *big.Rat, p int64) int {
	if x.Sign() == 0 {
		panic("padic: the valuation of 0 is infinite")
	}
	P := big.NewInt(p)
	num := new(big.Int).Abs(x.Num())
	// region valuation
	// x = a/b in lowest terms, so p divides at most one of a and b.
	return count(num, P) - count(x.Denom(), P)
	// endregion
}

// Abs returns the p-adic absolute value |x|_p = p^(-v_p(x)), and 0 for x = 0.
func Abs(x *big.Rat, p int64) *big.Rat {
	if x.Sign() == 0 {
		return new(big.Rat)
	}
	v := Valuation(x, p)
	pw := new(big.Int).Exp(big.NewInt(p), big.NewInt(int64(max(v, -v))), nil)
	if v >= 0 {
		return new(big.Rat).SetFrac(big.NewInt(1), pw)
	}
	return new(big.Rat).SetInt(pw)
}

// Dist returns the p-adic distance |x - y|_p.
func Dist(x, y *big.Rat, p int64) *big.Rat {
	return Abs(new(big.Rat).Sub(x, y), p)
}
