package mat

// A1, Chapter 3: Matrices. This file has the matrix product of
// Section 3.2 and the tiled product of Section 3.6.

import "errors"

// Matrix is a dense matrix of float64, stored by rows.
type Matrix [][]float64

// ErrShape reports two matrices whose sizes do not fit the operation.
var ErrShape = errors.New("mat: the sizes of the matrices do not fit")

// Zero returns the m by n zero matrix.
func Zero(m, n int) Matrix {
	c := make(Matrix, m)
	for i := range c {
		c[i] = make([]float64, n)
	}
	return c
}

// Identity returns the n by n identity matrix.
func Identity(n int) Matrix {
	c := Zero(n, n)
	for i := range c {
		c[i][i] = 1
	}
	return c
}

// cols returns the number of columns of a, or 0 for a matrix with no rows.
func cols(a Matrix) int {
	if len(a) == 0 {
		return 0
	}
	return len(a[0])
}

// region ijk
// Mul returns the product ab of an m by n matrix a and an n by p
// matrix b. The loop order i, k, j reads b and c row by row.
func Mul(a, b Matrix) (Matrix, error) {
	m, n, p := len(a), len(b), cols(b)
	if cols(a) != n {
		return nil, ErrShape
	}
	c := Zero(m, p)
	for i := 0; i < m; i++ {
		ci := c[i]
		for k := 0; k < n; k++ {
			aik := a[i][k]
			bk := b[k]
			for j := 0; j < p; j++ {
				ci[j] += aik * bk[j]
			}
		}
	}
	return c, nil
}

// endregion

// MulEntries returns ab by the entry formula, with the loop order i, j, k.
// It gives the same numbers as Mul and serves as the slow baseline.
func MulEntries(a, b Matrix) (Matrix, error) {
	m, n, p := len(a), len(b), cols(b)
	if cols(a) != n {
		return nil, ErrShape
	}
	c := Zero(m, p)
	for i := 0; i < m; i++ {
		for j := 0; j < p; j++ {
			s := 0.0
			for k := 0; k < n; k++ {
				s += a[i][k] * b[k][j]
			}
			c[i][j] = s
		}
	}
	return c, nil
}

// region blocked
// MulBlocked returns ab, computed tile by tile. A tile is a t by t
// block; three tiles, one of each matrix, fit in the cache together.
func MulBlocked(a, b Matrix, t int) (Matrix, error) {
	m, n, p := len(a), len(b), cols(b)
	if cols(a) != n || t < 1 {
		return nil, ErrShape
	}
	c := Zero(m, p)
	for i0 := 0; i0 < m; i0 += t {
		for k0 := 0; k0 < n; k0 += t {
			for j0 := 0; j0 < p; j0 += t {
				// C[I, J] += A[I, K] B[K, J] for the tiles I, K, J.
				for i := i0; i < min(i0+t, m); i++ {
					ci := c[i]
					for k := k0; k < min(k0+t, n); k++ {
						aik := a[i][k]
						bk := b[k]
						for j := j0; j < min(j0+t, p); j++ {
							ci[j] += aik * bk[j]
						}
					}
				}
			}
		}
	}
	return c, nil
}

// endregion

// Transpose returns the n by m transpose of an m by n matrix a.
func Transpose(a Matrix) Matrix {
	m, n := len(a), cols(a)
	c := Zero(n, m)
	for i := 0; i < m; i++ {
		for j := 0; j < n; j++ {
			c[j][i] = a[i][j]
		}
	}
	return c
}
