// Package schubert lists the Schubert symbols of the Grassmannian of k-planes
// in F^N, counts its cells by dimension, and computes the reduced echelon
// basis of a plane, as in Chapter 1 of G11.
//
// A symbol is a list s[0] < s[1] < ... < s[k-1] of numbers in 1, ..., N. The
// cell of s has the real dimension Dim(s) times d, with d = 1, 2 for the real
// and the complex numbers. All counts here are for d = 1.
package schubert

import (
	"errors"
	"math/big"
	"slices"
)

// ErrRank is returned when the rows of a matrix are not independent.
var ErrRank = errors.New("schubert: the rows are not independent")

// Symbols returns the symbols for k-planes in F^n, in the order of the
// chapter: by the last entry, then by the entry before it, and so on.
func Symbols(k, n int) [][]int {
	var out [][]int
	var rec func(s []int, top int)
	rec = func(s []int, top int) { // choose the entries from the last one down
		if len(s) == k {
			t := slices.Clone(s)
			slices.Reverse(t)
			out = append(out, t)
			return
		}
		for v := k - len(s); v <= top; v++ {
			rec(append(s, v), v-1)
		}
	}
	rec(nil, n)
	slices.SortFunc(out, func(a, b []int) int {
		for i := len(a) - 1; i >= 0; i-- {
			if a[i] != b[i] {
				return a[i] - b[i]
			}
		}
		return 0
	})
	return out
}

// Dim returns n(s)/d, the sum of the numbers s_i - i with i from 1.
func Dim(s []int) int {
	m := 0
	for i, v := range s {
		m += v - (i + 1)
	}
	return m
}

// Below reports whether t <= s entry by entry.
func Below(t, s []int) bool {
	for i := range s {
		if t[i] > s[i] {
			return false
		}
	}
	return true
}

// region cells
// Pattern returns the pattern of the reduced echelon matrix of the cell of s
// in F^n: row i has '1' in the column s_i, '*' in each column l < s_i that is
// not in s, and '0' elsewhere.
func Pattern(s []int, n int) [][]byte {
	rows := make([][]byte, len(s))
	for i := range s {
		rows[i] = make([]byte, n)
		for l := 1; l <= n; l++ {
			switch {
			case l == s[i]:
				rows[i][l-1] = '1'
			case l < s[i] && !slices.Contains(s, l):
				rows[i][l-1] = '*'
			default:
				rows[i][l-1] = '0'
			}
		}
	}
	return rows
}

// CellCounts returns c_0, ..., c_top for the real Grassmannian of k-planes in
// R^n: c_r is the number of cells of dimension r, and top = k(n - k).
func CellCounts(k, n int) []int {
	c := make([]int, k*(n-k)+1)
	for _, s := range Symbols(k, n) {
		c[Dim(s)]++
	}
	return c
}

// endregion

// Partitions returns the number of partitions of r into at most k parts, each
// part at most m, by the recursion on the largest part.
func Partitions(r, k, m int) int {
	switch {
	case r == 0:
		return 1
	case k == 0 || m == 0 || r < 0:
		return 0
	}
	// either no part is m, or one part m is removed
	return Partitions(r, k, m-1) + Partitions(r-m, k-1, m)
}

// AltSum returns the sum of the numbers (-1)^r c_r, the value P(-1) of the
// cell count polynomial.
func AltSum(c []int) int {
	t := 0
	for r, v := range c {
		if r%2 == 0 {
			t += v
		} else {
			t -= v
		}
	}
	return t
}

// region echelon
// Echelon returns the symbol of the span P of the rows of a, and the basis
// w_1, ..., w_k of P with w_i in F^{s_i}, (w_i)_{s_i} = 1 and (w_i)_{s_j} = 0
// for j != i. It reduces the rows from the last column to the first, so each
// pivot is the last nonzero entry of its row.
func Echelon(a [][]*big.Rat) ([]int, [][]*big.Rat, error) {
	k := len(a)
	if k == 0 {
		return nil, nil, nil
	}
	n := len(a[0])
	w := make([][]*big.Rat, k)
	for i := range a {
		w[i] = make([]*big.Rat, n)
		for j := range a[i] {
			w[i][j] = new(big.Rat).Set(a[i][j])
		}
	}
	var piv []int // the pivot column of row i of w, 0-based
	for c := n - 1; c >= 0 && len(piv) < k; c-- {
		r := len(piv)
		p := r
		for p < k && w[p][c].Sign() == 0 {
			p++
		}
		if p == k {
			continue
		}
		w[r], w[p] = w[p], w[r]
		inv := new(big.Rat).Inv(w[r][c])
		for j := range w[r] {
			w[r][j].Mul(w[r][j], inv)
		}
		for i := range w {
			if i != r && w[i][c].Sign() != 0 {
				f := new(big.Rat).Set(w[i][c])
				for j := range w[i] {
					w[i][j].Sub(w[i][j], new(big.Rat).Mul(f, w[r][j]))
				}
			}
		}
		piv = append(piv, c)
	}
	if len(piv) < k {
		return nil, nil, ErrRank
	}
	s := make([]int, k)
	out := make([][]*big.Rat, k)
	for i := range piv { // the pivots go down, so the rows come in the reverse order
		s[k-1-i] = piv[i] + 1
		out[k-1-i] = w[i]
	}
	return s, out, nil
}

// endregion
