// Package permanent has the programs of D15 Chapter 12. They compute
// permanents exactly by the formula of Ryser, run the chain with hole
// weights on the perfect and near-perfect matchings of K_{n,n}, compute
// the ideal weights and the shares of the classes, check the congestion
// of the canonical paths, and estimate a permanent by annealing.
package permanent

import "math/bits"

// region ryser
// Ryser returns the permanent of the n by n matrix a by the formula
//
//	per(a) = sum over the nonempty column sets S of (-1)^(n-|S|)
//	         times the product over the rows i of sum_{j in S} a[i][j].
//
// It uses about 2^n n^2 operations, against n! n for the definition.
func Ryser(a [][]float64) float64 {
	n := len(a)
	if n == 0 {
		return 1
	}
	total := 0.0
	for s := uint(1); s < 1<<uint(n); s++ {
		prod := 1.0
		for i := 0; i < n && prod != 0; i++ {
			row := 0.0
			for j := 0; j < n; j++ {
				if s>>uint(j)&1 == 1 {
					row += a[i][j]
				}
			}
			prod *= row
		}
		if (n-bits.OnesCount(s))%2 == 1 {
			prod = -prod
		}
		total += prod
	}
	return total
}

// endregion

// RyserInt is Ryser for integer matrices. For a 0-1 matrix with n <= 12
// all partial sums stay below 2^63.
func RyserInt(a [][]int64) int64 {
	n := len(a)
	if n == 0 {
		return 1
	}
	var total int64
	for s := uint(1); s < 1<<uint(n); s++ {
		prod := int64(1)
		for i := 0; i < n && prod != 0; i++ {
			var row int64
			for j := 0; j < n; j++ {
				if s>>uint(j)&1 == 1 {
					row += a[i][j]
				}
			}
			prod *= row
		}
		if (n-bits.OnesCount(s))%2 == 1 {
			prod = -prod
		}
		total += prod
	}
	return total
}

// Brute returns the permanent as the sum over all permutations.
func Brute(a [][]float64) float64 {
	n := len(a)
	used := make([]bool, n)
	var rec func(i int) float64
	rec = func(i int) float64 {
		if i == n {
			return 1
		}
		s := 0.0
		for j := 0; j < n; j++ {
			if !used[j] && a[i][j] != 0 {
				used[j] = true
				s += a[i][j] * rec(i+1)
				used[j] = false
			}
		}
		return s
	}
	return rec(0)
}

// Derangements returns the number of permutations of n points without a
// fixed point, by D_n = (n-1)(D_{n-1} + D_{n-2}).
func Derangements(n int) int64 {
	if n == 0 {
		return 1
	}
	a, b := int64(1), int64(0) // D_0, D_1
	for k := 2; k <= n; k++ {
		a, b = b, int64(k-1)*(a+b)
	}
	return b
}

// Factorial returns n! as a float64.
func Factorial(n int) float64 {
	f := 1.0
	for k := 2; k <= n; k++ {
		f *= float64(k)
	}
	return f
}

// Fill returns the n by n matrix with all entries x.
func Fill(n int, x float64) [][]float64 {
	a := make([][]float64, n)
	for i := range a {
		a[i] = make([]float64, n)
		for j := range a[i] {
			a[i][j] = x
		}
	}
	return a
}

// JMinusI returns the matrix J - I of order n.
func JMinusI(n int) [][]float64 {
	a := Fill(n, 1)
	for i := range a {
		a[i][i] = 0
	}
	return a
}

// Minor returns a without the row u and the column v.
func Minor(a [][]float64, u, v int) [][]float64 {
	var m [][]float64
	for i, r := range a {
		if i == u {
			continue
		}
		var row []float64
		for j, x := range r {
			if j != v {
				row = append(row, x)
			}
		}
		m = append(m, row)
	}
	return m
}

// Copy returns a copy of the matrix a.
func Copy(a [][]float64) [][]float64 {
	b := make([][]float64, len(a))
	for i := range a {
		b[i] = append([]float64(nil), a[i]...)
	}
	return b
}
