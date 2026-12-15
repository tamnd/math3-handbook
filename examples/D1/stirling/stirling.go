// Package stirling computes the Stirling numbers of both kinds and the Bell numbers of D1 Chapter 8.
//
// All numbers are big integers, since B_26 is already larger than 2^64.
package stirling

import "math/big"

// Second returns the rows 0 to n of the Stirling numbers of the second kind: Second(n)[m][k] is S(m, k), the
// number of partitions of an m-set into k nonempty blocks.
func Second(n int) [][]*big.Int {
	// region second
	S := make([][]*big.Int, n+1)
	for m := 0; m <= n; m++ {
		S[m] = make([]*big.Int, m+1)
		for k := range S[m] {
			S[m][k] = new(big.Int)
		}
	}
	S[0][0].SetInt64(1)
	for m := 1; m <= n; m++ {
		for k := 1; k <= m; k++ {
			// S(m, k) = k S(m-1, k) + S(m-1, k-1); S(m-1, m) is 0
			if k < m {
				S[m][k].Mul(big.NewInt(int64(k)), S[m-1][k])
			}
			S[m][k].Add(S[m][k], S[m-1][k-1])
		}
	}
	return S
	// endregion
}

// First returns the rows 0 to n of the unsigned Stirling numbers of the first kind: First(n)[m][k] is c(m, k),
// the number of permutations of [m] with k cycles.
func First(n int) [][]*big.Int {
	c := make([][]*big.Int, n+1)
	for m := 0; m <= n; m++ {
		c[m] = make([]*big.Int, m+1)
		for k := range c[m] {
			c[m][k] = new(big.Int)
		}
	}
	c[0][0].SetInt64(1)
	for m := 1; m <= n; m++ {
		for k := 1; k <= m; k++ {
			// c(m, k) = (m-1) c(m-1, k) + c(m-1, k-1)
			if k < m {
				c[m][k].Mul(big.NewInt(int64(m-1)), c[m-1][k])
			}
			c[m][k].Add(c[m][k], c[m-1][k-1])
		}
	}
	return c
}

// BellTriangle returns the Bell numbers B_0, ..., B_n by the Bell triangle: each row starts with the last entry
// of the row above, and each further entry is the entry to its left plus the entry above that one.
func BellTriangle(n int) []*big.Int {
	// region triangle
	B := []*big.Int{big.NewInt(1)}
	row := []*big.Int{big.NewInt(1)}
	for len(B) <= n {
		next := []*big.Int{row[len(row)-1]}
		for _, a := range row {
			next = append(next, new(big.Int).Add(next[len(next)-1], a))
		}
		B = append(B, next[0])
		row = next
	}
	return B
	// endregion
}

// BellSum returns the Bell numbers B_0, ..., B_n as the row sums of the Stirling numbers of the second kind.
func BellSum(n int) []*big.Int {
	S := Second(n)
	B := make([]*big.Int, n+1)
	for m := 0; m <= n; m++ {
		B[m] = new(big.Int)
		for _, s := range S[m] {
			B[m].Add(B[m], s)
		}
	}
	return B
}
