package handles

import "math/big"

// region slides
// Slide says that the handle From slides over the handle Over, M times with
// the sign of M. Upper tells which side of the matrix moves: the handles of
// the columns if it is true, the handles of the rows if it is false.
type Slide struct {
	Upper      bool
	From, Over int
	M          *big.Int
}

// Do changes the matrix as the slide does. For a column handle the column
// From changes. For a row handle the row Over changes, with the other sign.
func (s Slide) Do(d *Matrix) {
	if s.Upper {
		d.addCol(s.From, s.Over, s.M)
	} else {
		d.addRow(s.Over, s.From, new(big.Int).Neg(s.M))
	}
}

// Reduce finds slides after which each row and each column of d has at most
// one entry that is not 0. It returns the new matrix and the slides in order.
func Reduce(d *Matrix) (*Matrix, []Slide) {
	d = d.Copy()
	var list []Slide
	do := func(s Slide) {
		if s.M.Sign() != 0 {
			s.Do(d)
			list = append(list, s)
		}
	}
	rowDone, colDone := make([]bool, d.Rows), make([]bool, d.Cols)
	for {
		r, c := d.least(0, rowDone, colDone)
		if r < 0 {
			return d, list
		}
		zero := true
		for j := 0; j < d.Cols; j++ {
			if j != c {
				do(Slide{true, j, c, minus(d.A[r][j], d.A[r][c])})
				zero = zero && d.A[r][j].Sign() == 0
			}
		}
		for i := 0; i < d.Rows; i++ {
			if i != r {
				do(Slide{false, r, i, new(big.Int).Quo(d.A[i][c], d.A[r][c])})
				zero = zero && d.A[i][c].Sign() == 0
			}
		}
		rowDone[r], colDone[c] = zero, zero
	}
}

// endregion

// Apply changes all matrices of a complex by a slide of handles of index k:
// the matrix d[k] by its columns and the matrix d[k+1] by its rows.
func Apply(d []*Matrix, k, from, over int, m *big.Int) {
	Slide{true, from, over, m}.Do(d[k])
	if k+1 < len(d) {
		Slide{false, from, over, m}.Do(d[k+1])
	}
}

// Determinant returns the determinant of a square matrix, by the algorithm of
// Bareiss: each division has no remainder.
func Determinant(d *Matrix) *big.Int {
	d = d.Copy()
	last, sign := big.NewInt(1), int64(1)
	for k := 0; k < d.Rows; k++ {
		r := k
		for r < d.Rows && d.A[r][k].Sign() == 0 {
			r++
		}
		if r == d.Rows {
			return new(big.Int)
		}
		if r != k {
			d.swapRows(r, k)
			sign = -sign
		}
		for i := k + 1; i < d.Rows; i++ {
			for j := k + 1; j < d.Rows; j++ {
				a := new(big.Int).Mul(d.A[i][j], d.A[k][k])
				b := new(big.Int).Mul(d.A[i][k], d.A[k][j])
				d.A[i][j].Quo(a.Sub(a, b), last)
			}
		}
		last = d.A[k][k]
	}
	return last.Mul(last, big.NewInt(sign))
}
