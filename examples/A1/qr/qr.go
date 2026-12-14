// Package qr makes the columns of a matrix orthonormal. It holds the listings
// of A1 Linear Algebra, Chapter 10 (Inner products and orthogonality):
// projections in Section 10.4, Gram-Schmidt in Section 10.5 and Householder
// reflections in Section 10.7. Chapter 11 uses it for least squares.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package qr

import (
	"errors"
	"math"
)

// Matrix is a dense matrix of float64, stored by rows.
type Matrix [][]float64

// ErrDependent reports a column that is a combination of the columns before it.
var ErrDependent = errors.New("qr: the columns are dependent")

// Zero returns the m by n zero matrix.
func Zero(m, n int) Matrix {
	a := make(Matrix, m)
	for i := range a {
		a[i] = make([]float64, n)
	}
	return a
}

// Identity returns the n by n identity matrix.
func Identity(n int) Matrix {
	a := Zero(n, n)
	for i := range a {
		a[i][i] = 1
	}
	return a
}

// Clone returns a copy of a.
func Clone(a Matrix) Matrix {
	c := make(Matrix, len(a))
	for i := range a {
		c[i] = append([]float64(nil), a[i]...)
	}
	return c
}

// Column returns a copy of column j of a.
func Column(a Matrix, j int) []float64 {
	v := make([]float64, len(a))
	for i := range a {
		v[i] = a[i][j]
	}
	return v
}

// Dot returns the dot product of u and v.
func Dot(u, v []float64) float64 {
	s := 0.0
	for i := range u {
		s += u[i] * v[i]
	}
	return s
}

// Norm returns the length of v.
func Norm(v []float64) float64 {
	return math.Sqrt(Dot(v, v))
}

// Mul returns the product ab.
func Mul(a, b Matrix) Matrix {
	c := Zero(len(a), len(b[0]))
	for i := range a {
		for k := range b {
			for j := range b[0] {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

// Transpose returns the transpose of a.
func Transpose(a Matrix) Matrix {
	t := Zero(len(a[0]), len(a))
	for i := range a {
		for j := range a[i] {
			t[j][i] = a[i][j]
		}
	}
	return t
}

// LossOfOrthogonality returns the size of Q^T Q - I for the first n columns
// of q: the square root of the sum of the squares of its entries. It is 0
// exactly when these columns are orthonormal.
func LossOfOrthogonality(q Matrix, n int) float64 {
	s := 0.0
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			d := 0.0
			for k := range q {
				d += q[k][i] * q[k][j]
			}
			if i == j {
				d--
			}
			s += d * d
		}
	}
	return math.Sqrt(s)
}
