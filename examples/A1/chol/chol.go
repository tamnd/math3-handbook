// Package chol computes the Cholesky factorization A = L L^T of a symmetric
// positive definite matrix and solves A x = b with it. It holds the listings
// of A1 Linear Algebra, Chapter 12 (Symmetric matrices), Section 12.5.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package chol

import (
	"errors"
	"math"
)

// Matrix is a dense square matrix of float64, stored by rows.
type Matrix [][]float64

// ErrNotPositive says that a pivot was zero or negative: the matrix is not
// positive definite.
var ErrNotPositive = errors.New("chol: the matrix is not positive definite")

// Cholesky returns the lower triangular L with a positive diagonal and
// A = L L^T. It reads only the lower triangle of a and does not change a.
// It costs about n^3/3 multiplications.
func Cholesky(a Matrix) (Matrix, error) {
	// region cholesky
	n := len(a)
	l := make(Matrix, n)
	for i := range l {
		l[i] = make([]float64, n)
	}
	for j := 0; j < n; j++ {
		d := a[j][j] // the pivot: a_jj less the squares in row j of L
		for k := 0; k < j; k++ {
			d -= l[j][k] * l[j][k]
		}
		if d <= 0 {
			return nil, ErrNotPositive
		}
		l[j][j] = math.Sqrt(d)
		for i := j + 1; i < n; i++ { // column j of L below the diagonal
			s := a[i][j]
			for k := 0; k < j; k++ {
				s -= l[i][k] * l[j][k]
			}
			l[i][j] = s / l[j][j]
		}
	}
	return l, nil
	// endregion
}

// Solve returns the x with L L^T x = b: first L y = b from the top, then
// L^T x = y from the bottom.
func Solve(l Matrix, b []float64) []float64 {
	// region solve
	n := len(l)
	y := make([]float64, n)
	for i := 0; i < n; i++ { // L y = b
		s := b[i]
		for k := 0; k < i; k++ {
			s -= l[i][k] * y[k]
		}
		y[i] = s / l[i][i]
	}
	x := make([]float64, n)
	for i := n - 1; i >= 0; i-- { // L^T x = y: column i of L is row i of L^T
		s := y[i]
		for k := i + 1; k < n; k++ {
			s -= l[k][i] * x[k]
		}
		x[i] = s / l[i][i]
	}
	return x
	// endregion
}
