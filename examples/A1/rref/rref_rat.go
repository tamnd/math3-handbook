package rref

import "math/big"

// RatMatrix is a dense matrix of exact rational numbers, stored by rows.
type RatMatrix [][]*big.Rat

// NewRat converts a matrix of integers to a RatMatrix.
func NewRat(a [][]int64) RatMatrix {
	r := make(RatMatrix, len(a))
	for i, row := range a {
		r[i] = make([]*big.Rat, len(row))
		for j, v := range row {
			r[i][j] = new(big.Rat).SetInt64(v)
		}
	}
	return r
}

// CloneRat returns a copy of a that shares no memory with a.
func CloneRat(a RatMatrix) RatMatrix {
	c := make(RatMatrix, len(a))
	for i, row := range a {
		c[i] = make([]*big.Rat, len(row))
		for j, v := range row {
			c[i][j] = new(big.Rat).Set(v)
		}
	}
	return c
}

// RREFRat returns the reduced row echelon form of a in exact arithmetic,
// and the columns of its pivots. It does not change a.
func RREFRat(a RatMatrix) (RatMatrix, []int) {
	r := CloneRat(a)
	m := len(r)
	if m == 0 {
		return r, nil
	}
	n := len(r[0])
	var pivots []int
	row := 0
	t := new(big.Rat)
	// region rat
	for col := 0; col < n && row < m; col++ {
		p := row
		for p < m && r[p][col].Sign() == 0 {
			p++ // exact zeros: any nonzero entry can be the pivot
		}
		if p == m {
			continue
		}
		r[row], r[p] = r[p], r[row]
		inv := new(big.Rat).Inv(r[row][col])
		for j := col; j < n; j++ {
			r[row][j].Mul(r[row][j], inv)
		}
		for i := 0; i < m; i++ {
			if i == row || r[i][col].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Set(r[i][col])
			for j := col; j < n; j++ {
				r[i][j].Sub(r[i][j], t.Mul(f, r[row][j]))
			}
		}
		pivots = append(pivots, col)
		row++
	}
	// endregion
	return r, pivots
}
