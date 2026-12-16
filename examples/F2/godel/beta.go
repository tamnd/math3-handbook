package godel

import "math/big"

// Beta is Gödel's β function of Definition def:inc-beta: β(c, d, i) = c mod (1 + (i + 1)·d).
func Beta(c, d *big.Int, i int64) *big.Int {
	m := new(big.Int).Mul(big.NewInt(i+1), d)
	m.Add(m, big.NewInt(1))
	return new(big.Int).Mod(c, m)
}

// region beta

// FindBeta returns c and d with β(c, d, i) = a[i] for each i, as in the proof of Theorem thm:inc-beta. It takes
// d = s! for s the largest of k and the entries, where a has k + 1 entries, so that the moduli 1 + (i + 1)d are
// pairwise coprime and larger than the entries. Then the Chinese remainder theorem gives c below their product.
func FindBeta(a []int64) (c, d *big.Int) {
	s := int64(len(a) - 1)
	for _, x := range a {
		s = max(s, x)
	}
	d = big.NewInt(1)
	for j := int64(2); j <= s; j++ {
		d.Mul(d, big.NewInt(j))
	}
	c, M := big.NewInt(0), big.NewInt(1) // c solves the congruences for the entries so far, modulo M
	for i, x := range a {
		m := new(big.Int).Mul(big.NewInt(int64(i)+1), d)
		m.Add(m, big.NewInt(1))
		// Find c' = c + tM with c' ≡ x (mod m): t = (x − c)·M⁻¹ mod m.
		t := new(big.Int).Sub(big.NewInt(x), c)
		t.Mul(t, new(big.Int).ModInverse(M, m))
		t.Mod(t, m)
		c.Add(c, t.Mul(t, M))
		M.Mul(M, m)
	}
	return c, d
}

// endregion

// LeastC returns the least c with β(c, d, i) = a[i] for each i, for a given d, or false when there is none below the
// product of the moduli. It tries c = 0, 1, 2, ... and is meant for small examples.
func LeastC(a []int64, d int64, limit int64) (int64, bool) {
	D := big.NewInt(d)
	for c := int64(0); c < limit; c++ {
		C := big.NewInt(c)
		ok := true
		for i, x := range a {
			if Beta(C, D, int64(i)).Int64() != x {
				ok = false
				break
			}
		}
		if ok {
			return c, true
		}
	}
	return 0, false
}
