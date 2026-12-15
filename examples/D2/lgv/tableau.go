package lgv

import "math/big"

// CountTableaux counts the semistandard tableaux of the shape lambda with
// entries in 1, ..., n (def:lgv-semistandard-tableau): the rows increase
// weakly and the columns increase strictly. It fills the cells row by row.
func CountTableaux(lambda []int, n int) int {
	t := make([][]int, len(lambda))
	for i := range t {
		t[i] = make([]int, lambda[i])
	}
	var fill func(i, j int) int
	fill = func(i, j int) int {
		if i == len(lambda) {
			return 1
		}
		if j == lambda[i] {
			return fill(i+1, 0)
		}
		lo := 1
		if j > 0 {
			lo = t[i][j-1]
		}
		if i > 0 && t[i-1][j]+1 > lo {
			lo = t[i-1][j] + 1
		}
		s := 0
		for v := lo; v <= n; v++ {
			t[i][j] = v
			s += fill(i, j+1)
		}
		return s
	}
	return fill(0, 0)
}

// TableauMatrix returns the matrix (C(lambda_j - j + i + n - 1, n - 1)) of
// thm:lgv-tableau-count, with i and j from 1 to the number of rows.
func TableauMatrix(lambda []int, n int) [][]*big.Int {
	k := len(lambda)
	m := make([][]*big.Int, k)
	for i := range m {
		m[i] = make([]*big.Int, k)
		for j := range m[i] {
			m[i][j] = Binom(lambda[j]-j+i+n-1, n-1)
		}
	}
	return m
}
