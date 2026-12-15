// Package proj computes projections along a complement and the
// triangular form of a square matrix, for A2, Chapter 4.
package proj

import (
	"errors"
	"math"
)

// ErrNotComplement reports that the vectors of U and W together are not a
// basis of R^n, so that R^n is not the direct sum of U and W.
var ErrNotComplement = errors.New("proj: U and W are not complements")

// Matrix is a real matrix, stored as a slice of rows.
type Matrix [][]float64

// Oblique returns the matrix of the projection of R^n onto U along W. The
// vectors us are a basis of U and the vectors ws a basis of W, and together
// they must be n vectors of R^n. The projection is P = M D M^-1, where the
// columns of M are us and then ws, and D keeps the first k coordinates.
func Oblique(us, ws [][]float64) (Matrix, error) {
	k := len(us)
	n := k + len(ws)
	m := make(Matrix, n)
	for i := range m {
		m[i] = make([]float64, n)
	}
	for j, v := range append(append([][]float64{}, us...), ws...) {
		if len(v) != n {
			return nil, ErrNotComplement
		}
		for i := 0; i < n; i++ {
			m[i][j] = v[i]
		}
	}
	inv, err := Inverse(m)
	if err != nil {
		return nil, ErrNotComplement
	}
	// region oblique
	p := make(Matrix, n)
	for i := 0; i < n; i++ {
		p[i] = make([]float64, n)
		for j := 0; j < n; j++ {
			s := 0.0
			for l := 0; l < k; l++ { // only the coordinates along U survive
				s += m[i][l] * inv[l][j]
			}
			p[i][j] = s
		}
	}
	return p, nil
	// endregion
}

// Inverse returns the inverse of the square matrix a by Gauss-Jordan
// elimination with partial pivoting. It returns an error when a pivot is
// zero up to round-off.
func Inverse(a Matrix) (Matrix, error) {
	n := len(a)
	w := make(Matrix, n)
	for i := range a {
		w[i] = make([]float64, 2*n)
		copy(w[i], a[i])
		w[i][n+i] = 1
	}
	scale := 0.0
	for i := range a {
		for _, x := range a[i] {
			scale = math.Max(scale, math.Abs(x))
		}
	}
	for c := 0; c < n; c++ {
		r := c
		for i := c + 1; i < n; i++ {
			if math.Abs(w[i][c]) > math.Abs(w[r][c]) {
				r = i
			}
		}
		if math.Abs(w[r][c]) <= 1e-12*scale {
			return nil, errors.New("proj: singular matrix")
		}
		w[c], w[r] = w[r], w[c]
		piv := w[c][c]
		for j := range w[c] {
			w[c][j] /= piv
		}
		for i := 0; i < n; i++ {
			if i != c && w[i][c] != 0 {
				f := w[i][c]
				for j := range w[i] {
					w[i][j] -= f * w[c][j]
				}
			}
		}
	}
	inv := make(Matrix, n)
	for i := range w {
		inv[i] = w[i][n:]
	}
	return inv, nil
}

// Mul returns the product ab.
func Mul(a, b Matrix) Matrix {
	p := make(Matrix, len(a))
	for i := range a {
		p[i] = make([]float64, len(b[0]))
		for j := range b[0] {
			for l := range b {
				p[i][j] += a[i][l] * b[l][j]
			}
		}
	}
	return p
}
