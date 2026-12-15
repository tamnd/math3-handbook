package lgv

import "math/big"

// Catalan returns C_0, ..., C_{n-1}, the numbers of Dyck paths.
func Catalan(n int) []*big.Int {
	c := make([]*big.Int, n)
	for k := range c {
		c[k] = new(big.Int).Quo(Binom(2*k, k), big.NewInt(int64(k+1)))
	}
	return c
}

// Motzkin returns M_0, ..., M_{n-1}, the numbers of Motzkin paths: the paths
// from (0, 0) to (k, 0) with the steps (1, 1), (1, 0) and (1, -1) that do not
// go below the x-axis. A path with 2j steps that are not level is a Dyck path
// of semilength j with k - 2j level steps put in, so M_k is the sum of
// C(k, 2j) C_j.
func Motzkin(n int) []*big.Int {
	c := Catalan(n)
	m := make([]*big.Int, n)
	for k := range m {
		m[k] = new(big.Int)
		for j := 0; 2*j <= k; j++ {
			m[k].Add(m[k], new(big.Int).Mul(Binom(k, 2*j), c[j]))
		}
	}
	return m
}

// Hankel returns the n by n Hankel matrix (s[i + j + shift]) of the sequence s
// (def:lgv-hankel-determinant).
func Hankel(s []*big.Int, n, shift int) [][]*big.Int {
	h := make([][]*big.Int, n)
	for i := range h {
		h[i] = make([]*big.Int, n)
		for j := range h[i] {
			h[i][j] = s[i+j+shift]
		}
	}
	return h
}
