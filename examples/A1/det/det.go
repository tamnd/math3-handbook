// Package det computes determinants. It holds the listings of A1 Linear
// Algebra, Chapter 7 (Determinants): elimination in Section 7.3,
// cofactor expansion in Section 7.5 and Cramer's rule in Section 7.7.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package det

import "math"

// Matrix is a dense square matrix of float64, stored by rows.
type Matrix [][]float64

func clone(a Matrix) Matrix {
	c := make(Matrix, len(a))
	for i := range a {
		c[i] = append([]float64(nil), a[i]...)
	}
	return c
}

// Det returns the determinant of the square matrix a by elimination with
// partial pivoting: the product of the pivots, with a minus sign for each
// row exchange. It does not change a. It costs about 2n^3/3 operations.
func Det(a Matrix) float64 {
	// region pivots
	n := len(a)
	u := clone(a)
	d := 1.0
	for k := 0; k < n; k++ {
		p := k // the row with the largest entry in column k
		for i := k + 1; i < n; i++ {
			if math.Abs(u[i][k]) > math.Abs(u[p][k]) {
				p = i
			}
		}
		if u[p][k] == 0 {
			return 0 // no pivot in column k: the matrix is singular
		}
		if p != k {
			u[k], u[p] = u[p], u[k] // a row exchange changes the sign
			d = -d
		}
		d *= u[k][k] // the pivot is a factor of det A
		for i := k + 1; i < n; i++ {
			f := u[i][k] / u[k][k]
			for j := k + 1; j < n; j++ {
				u[i][j] -= f * u[k][j] // adding a multiple of a row changes nothing
			}
		}
	}
	return d
	// endregion
}
