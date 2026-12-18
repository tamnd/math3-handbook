// Package fubini adds up a double array in both orders with exact
// rationals, and builds independent uniform numbers from the binary digits
// of one uniform number, as in N6 Chapter 7 (alg:fub-double-series and
// alg:fub-digits).
//
// IteratedSums adds the array a(m, n), m, n >= 1, by rows and by columns.
// Row m is cut at the column K and column n at the row K, so the sums are
// exact for an array whose rows and columns vanish beyond K. The first M
// row sums and the first M column sums are then added up.
//
// Split takes the digits d_1, d_2, ... of one number in [0, 1) and deals
// them out: the digit d_r with r = 2^i (2j + 1) becomes the digit j + 1 of
// the number U_i. Each r >= 1 has exactly one such form, so the numbers
// U_0, U_1, ... use disjoint sets of digits.
package fubini

import (
	"math/big"
	"math/rand/v2"
)

// Array is a double array of rationals, indexed from 1.
type Array func(m, n int) *big.Rat

// IteratedSums returns the sum of the first M row sums and the sum of the
// first M column sums of a, with each row and each column cut at K.
func IteratedSums(a Array, M, K int) (byRows, byCols *big.Rat) {
	// region series
	byRows, byCols = new(big.Rat), new(big.Rat)
	for i := 1; i <= M; i++ {
		row, col := new(big.Rat), new(big.Rat)
		for j := 1; j <= K; j++ {
			row.Add(row, a(i, j)) // row i, column j
			col.Add(col, a(j, i)) // row j, column i
		}
		byRows.Add(byRows, row)
		byCols.Add(byCols, col)
	}
	return byRows, byCols
	// endregion
}

// Staircase is the array of Section 7.5: 1 on the diagonal, -1 just below
// it, and 0 elsewhere.
func Staircase(m, n int) *big.Rat {
	switch m - n {
	case 0:
		return big.NewRat(1, 1)
	case 1:
		return big.NewRat(-1, 1)
	}
	return new(big.Rat)
}

// Digits returns n binary digits of a uniform number, drawn with a seeded
// generator so that runs repeat.
func Digits(n int, seed uint64) []uint8 {
	r := rand.New(rand.NewPCG(seed, 0x9e3779b97f4a7c15))
	d := make([]uint8, n)
	for i := range d {
		d[i] = uint8(r.Uint64() >> 63)
	}
	return d
}

// Split deals the digits d[0] = d_1, d[1] = d_2, ... out to k numbers with
// b digits each. It needs len(d) >= 2^(k-1) (2b - 1).
func Split(d []uint8, k, b int) []float64 {
	// region digits
	u := make([]float64, k)
	for i := 0; i < k; i++ {
		w := 0.5
		for j := 0; j < b; j++ {
			r := (1 << i) * (2*j + 1) // the digit d_r goes to U_i
			u[i] += float64(d[r-1]) * w
			w /= 2
		}
	}
	return u
	// endregion
}

// RunningMeans returns the means (x_1 + ... + x_n)/n for n = 1, ..., len(x).
func RunningMeans(x []float64) []float64 {
	out := make([]float64, len(x))
	s := 0.0
	for i, v := range x {
		s += v
		out[i] = s / float64(i+1)
	}
	return out
}
