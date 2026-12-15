// Package partitions counts the integer partitions of n in two ways: by dynamic programming over the largest
// allowed part, and by Euler's pentagonal recurrence. It also counts partitions into odd parts and into distinct
// parts, and the ways to make change with a given set of coins.
package partitions

import "math/big"

// ByParts returns p(0), ..., p(n) as big integers. After the pass for the part k, row[m] is the number of
// partitions of m into parts of size at most k. This is the product of the series 1/(1 - x^k), one factor at a time.
func ByParts(n int) []*big.Int {
	// region dp
	row := make([]*big.Int, n+1)
	for m := range row {
		row[m] = big.NewInt(0)
	}
	row[0].SetInt64(1) // the empty partition

	// multiply by 1/(1 - x^k) for k = 1, ..., n
	for k := 1; k <= n; k++ {
		for m := k; m <= n; m++ {
			row[m].Add(row[m], row[m-k]) // use the part k once more
		}
	}
	return row
	// endregion
}

// Pentagonal returns p(0), ..., p(n) as big integers by the recurrence
// p(m) = sum over j >= 1 of (-1)^(j+1) (p(m - j(3j-1)/2) + p(m - j(3j+1)/2)), with p of a negative number 0.
func Pentagonal(n int) []*big.Int {
	// region pentagonal
	p := make([]*big.Int, n+1)
	p[0] = big.NewInt(1)
	for m := 1; m <= n; m++ {
		s := big.NewInt(0)
		for j := 1; j*(3*j-1)/2 <= m; j++ {
			for _, g := range []int{j * (3*j - 1) / 2, j * (3*j + 1) / 2} { // the pentagonal numbers
				if g > m {
					continue
				}
				if j%2 == 1 {
					s.Add(s, p[m-g])
				} else {
					s.Sub(s, p[m-g])
				}
			}
		}
		p[m] = s
	}
	return p
	// endregion
}

// Change returns the number of ways to pay the amount n with coins of the given values, each value used any
// number of times, with the order of the coins ignored. It is the coefficient of x^n in the product of 1/(1 - x^c).
func Change(n int, coins []int) *big.Int {
	row := make([]*big.Int, n+1)
	for m := range row {
		row[m] = big.NewInt(0)
	}
	row[0].SetInt64(1)
	for _, c := range coins {
		for m := c; m <= n; m++ {
			row[m].Add(row[m], row[m-c])
		}
	}
	return row[n]
}

// OddAndDistinct returns, for each m <= n, the number of partitions of m into odd parts and the number of
// partitions of m into distinct parts.
func OddAndDistinct(n int) (odd, distinct []int64) {
	odd = make([]int64, n+1)
	distinct = make([]int64, n+1)
	odd[0], distinct[0] = 1, 1
	for k := 1; k <= n; k++ {
		if k%2 == 1 { // multiply by 1/(1 - x^k)
			for m := k; m <= n; m++ {
				odd[m] += odd[m-k]
			}
		}
		for m := n; m >= k; m-- { // multiply by 1 + x^k
			distinct[m] += distinct[m-k]
		}
	}
	return odd, distinct
}

// Catalan returns C_0, ..., C_n as big integers by the rule C_{m+1} = sum of C_i C_{m-i} for i = 0, ..., m.
func Catalan(n int) []*big.Int {
	c := make([]*big.Int, n+1)
	c[0] = big.NewInt(1)
	for m := 0; m < n; m++ {
		s := big.NewInt(0)
		for i := 0; i <= m; i++ {
			s.Add(s, new(big.Int).Mul(c[i], c[m-i]))
		}
		c[m+1] = s
	}
	return c
}
