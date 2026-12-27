package hypergeometric

import "math/big"

// Sum returns the sum of (a_1)_k ... (a_p)_k / ((b_1)_k ... (b_q)_k k!) over
// 0 <= k <= n. No factor of a denominator may be 0.
func Sum(a, b []*big.Rat, n int) *big.Rat {
	// region sum
	term, sum := big.NewRat(1, 1), big.NewRat(1, 1)
	for k := int64(0); k < int64(n); k++ {
		for _, p := range a {
			term.Mul(term, new(big.Rat).Add(p, big.NewRat(k, 1)))
		}
		for _, q := range b {
			term.Quo(term, new(big.Rat).Add(q, big.NewRat(k, 1)))
		}
		term.Quo(term, big.NewRat(k+1, 1))
		sum.Add(sum, term)
	}
	// endregion
	return sum
}

// Poch is the Pochhammer symbol (a)_n.
func Poch(a *big.Rat, n int) *big.Rat {
	p := big.NewRat(1, 1)
	for k := int64(0); k < int64(n); k++ {
		p.Mul(p, new(big.Rat).Add(a, big.NewRat(k, 1)))
	}
	return p
}

// Apery returns the sum of C(n, k)^2 C(n+k, k)^2 over 0 <= k <= n.
func Apery(n int) *big.Int {
	s := new(big.Int)
	for k := int64(0); k <= int64(n); k++ {
		s.Add(s, AperyTerm(int64(n), k))
	}
	return s
}

// AperyTerm returns C(n, k)^2 C(n+k, k)^2, and 0 if k < 0 or k > n.
func AperyTerm(n, k int64) *big.Int {
	if k < 0 || k > n {
		return new(big.Int)
	}
	t := new(big.Int).Mul(new(big.Int).Binomial(n, k), new(big.Int).Binomial(n+k, k))
	return t.Mul(t, t)
}
