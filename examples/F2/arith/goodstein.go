// Package arith gives two algorithms of F2, Chapter 10. Bump and Goodstein compute the terms of a Goodstein sequence
// with the hereditary base-b notation (Algorithm alg:pa-goodstein). Sat decides the truth of a Δ₀ formula in the
// natural numbers by bounded search (Algorithm alg:pa-delta-zero).
package arith

import (
	"math/big"
	"strings"
)

// Hereditary writes n in the hereditary base-b notation of Definition def:pa-goodstein: n is a sum of terms d·b^e
// with 0 < d < b, and each exponent e is written in the same way. For n = 266 and b = 2 it gives
// 2^(2^(2 + 1)) + 2^(2 + 1) + 2.
func Hereditary(n *big.Int, b int64) string {
	B := big.NewInt(b)
	m := new(big.Int).Set(n)
	d := new(big.Int)
	var terms []string
	for e := int64(0); m.Sign() > 0; e++ {
		m.QuoRem(m, B, d)
		if d.Sign() == 0 {
			continue
		}
		var t string
		switch {
		case e == 0:
			t = d.String()
		default:
			t = B.String()
			if e > 1 {
				x := Hereditary(big.NewInt(e), b)
				if strings.Contains(x, " ") {
					x = "(" + x + ")"
				}
				t += "^" + x
			}
			if d.Cmp(big.NewInt(1)) > 0 {
				t = d.String() + "·" + t
			}
		}
		terms = append([]string{t}, terms...)
	}
	if len(terms) == 0 {
		return "0"
	}
	return strings.Join(terms, " + ")
}

// Bump writes n in the hereditary base-b notation and puts b + 1 for each b. The exponents are bumped in the same
// way, by a recursive call.
func Bump(n *big.Int, b int64) *big.Int {
	// region bump
	B, B1 := big.NewInt(b), big.NewInt(b+1)
	m := new(big.Int).Set(n)
	d := new(big.Int)
	sum := new(big.Int)
	for e := int64(0); m.Sign() > 0; e++ {
		m.QuoRem(m, B, d) // d is the digit of b^e
		if d.Sign() > 0 {
			exp := Bump(big.NewInt(e), b)
			term := new(big.Int).Exp(B1, exp, nil)
			sum.Add(sum, term.Mul(term, d))
		}
	}
	return sum
	// endregion
}

// Goodstein returns the Goodstein sequence that starts at m, up to the term 0 or up to max terms, whichever comes
// first. The term with index k is written in base k + 2.
func Goodstein(m int64, max int) []*big.Int {
	// region goodstein
	g := big.NewInt(m)
	seq := []*big.Int{new(big.Int).Set(g)}
	for b := int64(2); g.Sign() > 0 && len(seq) < max; b++ {
		g = Bump(g, b)
		g.Sub(g, big.NewInt(1))
		seq = append(seq, new(big.Int).Set(g))
	}
	return seq
	// endregion
}
