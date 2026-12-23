package decompositions

import "math/big"

// Permutation returns the w with g in BwB, where B is the group of the upper
// triangular matrices: w[j] is the row that belongs to the column j, both counted
// from 0. The matrix g must be invertible. The arithmetic is exact.
//
// region permutation
func Permutation(g [][]int64) []int {
	n := len(g)
	r := func(i, j int) int { return rank(g, i, j) } // rows i, i+1, ..., the first j columns
	w := make([]int, n)
	for j := range n {
		for i := range n {
			if r(i, j+1)-r(i+1, j+1)-r(i, j)+r(i+1, j) == 1 {
				w[j] = i
			}
		}
	}
	return w
}

// endregion

// rank returns the rank of the corner of g with the rows from i on and the first
// j columns.
func rank(g [][]int64, i, j int) int {
	var rows [][]*big.Rat
	for _, r := range g[i:] {
		q := make([]*big.Rat, j)
		for l := range q {
			q[l] = big.NewRat(r[l], 1)
		}
		rows = append(rows, q)
	}
	k := 0
	for c := 0; c < j && k < len(rows); c++ {
		p := k
		for p < len(rows) && rows[p][c].Sign() == 0 {
			p++
		}
		if p == len(rows) {
			continue
		}
		rows[k], rows[p] = rows[p], rows[k]
		for _, r := range rows[k+1:] {
			f := new(big.Rat).Quo(r[c], rows[k][c])
			for l := c; l < j; l++ {
				r[l].Sub(r[l], new(big.Rat).Mul(f, rows[k][l]))
			}
		}
		k++
	}
	return k
}

// Inversions returns the number of the pairs i < j with w[i] > w[j].
func Inversions(w []int) int {
	c := 0
	for i := range w {
		for _, x := range w[i+1:] {
			if w[i] > x {
				c++
			}
		}
	}
	return c
}
