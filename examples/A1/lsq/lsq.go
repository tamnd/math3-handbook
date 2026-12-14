// Package lsq finds least squares solutions. It holds the listings of A1
// Linear Algebra, Chapter 11 (Least squares): the normal equations and QR in
// Section 11.4 and the polynomial fit in Section 11.3. It uses the package qr
// of Chapter 10 for the matrices and the Householder factorization.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package lsq

import (
	"errors"
	"math"

	"github.com/tamnd/math3-handbook/examples/A1/qr"
)

// ErrSingular reports a square system whose matrix is singular in floating
// point: elimination meets a column with no nonzero pivot.
var ErrSingular = errors.New("lsq: the matrix is singular in floating point")

// Normal returns the least squares solution of a x = b by the normal
// equations A^T A x = A^T b, solved by elimination.
func Normal(a qr.Matrix, b []float64) ([]float64, error) {
	// region normal
	at := qr.Transpose(a)
	g := qr.Mul(at, a) // the n by n matrix A^T A
	c := make([]float64, len(at))
	for i := range at {
		c[i] = qr.Dot(at[i], b) // entry i of A^T b
	}
	return Solve(g, c)
	// endregion
}

// QR returns the least squares solution of a x = b by the Householder
// factorization a = QR: it solves R x = (the first n entries of Q^T b).
func QR(a qr.Matrix, b []float64) ([]float64, error) {
	n := len(a[0])
	q, r := qr.Householder(a)
	// region qr
	c := make([]float64, n)
	for i := 0; i < n; i++ {
		c[i] = qr.Dot(qr.Column(q, i), b) // entry i of Q^T b
	}
	return BackSubstitute(r, c) // R x = c, with the top n rows of R
	// endregion
}

// Solve returns the solution of the square system g x = c by elimination with
// partial pivoting. It does not change g or c.
func Solve(g qr.Matrix, c []float64) ([]float64, error) {
	n := len(g)
	u := qr.Clone(g)
	y := append([]float64(nil), c...)
	for k := 0; k < n; k++ {
		p := k
		for i := k + 1; i < n; i++ {
			if math.Abs(u[i][k]) > math.Abs(u[p][k]) {
				p = i
			}
		}
		if u[p][k] == 0 {
			return nil, ErrSingular
		}
		u[k], u[p] = u[p], u[k]
		y[k], y[p] = y[p], y[k]
		for i := k + 1; i < n; i++ {
			l := u[i][k] / u[k][k]
			for j := k; j < n; j++ {
				u[i][j] -= l * u[k][j]
			}
			y[i] -= l * y[k]
		}
	}
	return BackSubstitute(u, y)
}

// BackSubstitute solves r x = c for the n unknowns, where n = len(c) and the
// top n by n block of r is upper triangular.
func BackSubstitute(r qr.Matrix, c []float64) ([]float64, error) {
	n := len(c)
	x := make([]float64, n)
	for i := n - 1; i >= 0; i-- {
		if r[i][i] == 0 {
			return nil, ErrSingular
		}
		s := c[i]
		for j := i + 1; j < n; j++ {
			s -= r[i][j] * x[j]
		}
		x[i] = s / r[i][i]
	}
	return x, nil
}

// Residual returns b - a x.
func Residual(a qr.Matrix, x, b []float64) []float64 {
	r := append([]float64(nil), b...)
	for i := range a {
		r[i] -= qr.Dot(a[i], x)
	}
	return r
}
