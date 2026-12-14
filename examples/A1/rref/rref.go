// Package rref row-reduces matrices. It holds the listings of
// A1 Linear Algebra, Chapter 2 (Systems of linear equations).
//
// The text prints the parts of these files between a line
// "// region <name>" and the next line "// endregion".
package rref

import (
	"errors"
	"math"
)

// Matrix is a dense matrix of float64, stored by rows.
type Matrix [][]float64

// ErrSingular reports a zero pivot where the method needs a nonzero one.
var ErrSingular = errors.New("rref: zero pivot")

// Clone returns a copy of a that shares no memory with a.
func Clone(a Matrix) Matrix {
	c := make(Matrix, len(a))
	for i := range a {
		c[i] = append([]float64(nil), a[i]...)
	}
	return c
}

// RREF returns the reduced row echelon form of a and the columns of
// its pivots, in order. An entry with absolute value at most tol counts
// as zero. RREF does not change a.
func RREF(a Matrix, tol float64) (Matrix, []int) {
	r := Clone(a)
	m := len(r)
	if m == 0 {
		return r, nil
	}
	n := len(r[0])
	var pivots []int
	row := 0
	for col := 0; col < n && row < m; col++ {
		// region pivot
		p := row // the row with the largest entry in this column
		for i := row + 1; i < m; i++ {
			if math.Abs(r[i][col]) > math.Abs(r[p][col]) {
				p = i
			}
		}
		if math.Abs(r[p][col]) <= tol {
			for i := row; i < m; i++ {
				r[i][col] = 0 // treat round-off as an exact zero
			}
			continue // no pivot: this column has a free variable
		}
		r[row], r[p] = r[p], r[row] // swap rows
		// endregion
		// region eliminate
		pv := r[row][col]
		for j := col; j < n; j++ {
			r[row][j] /= pv // scale the pivot row: the pivot becomes 1
		}
		for i := 0; i < m; i++ {
			if i == row || r[i][col] == 0 {
				continue
			}
			f := r[i][col]
			for j := col; j < n; j++ {
				r[i][j] -= f * r[row][j] // row i minus f times the pivot row
			}
			r[i][col] = 0
		}
		pivots = append(pivots, col)
		row++
		// endregion
	}
	return r, pivots
}

// Solve solves the square system a x = b by forward elimination and
// back substitution. With pivoting set, it swaps up the row with the
// largest entry in each column (partial pivoting). Solve does not
// change a or b.
func Solve(a Matrix, b []float64, pivoting bool) ([]float64, error) {
	n := len(a)
	u := Clone(a)
	c := append([]float64(nil), b...)
	// region forward
	for k := 0; k < n-1; k++ {
		if pivoting {
			p := k
			for i := k + 1; i < n; i++ {
				if math.Abs(u[i][k]) > math.Abs(u[p][k]) {
					p = i
				}
			}
			u[k], u[p] = u[p], u[k]
			c[k], c[p] = c[p], c[k]
		}
		if u[k][k] == 0 {
			return nil, ErrSingular
		}
		for i := k + 1; i < n; i++ {
			f := u[i][k] / u[k][k] // the multiplier
			for j := k + 1; j < n; j++ {
				u[i][j] -= f * u[k][j]
			}
			c[i] -= f * c[k]
			u[i][k] = 0
		}
	}
	// endregion
	return BackSubstitute(u, c)
}
