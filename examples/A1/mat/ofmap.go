package mat

// A1, Chapter 6: Linear maps. This file builds the matrix of a linear map
// from the images of a basis, as in Section 6.4.

import (
	"errors"
	"math"
)

// ErrBasis reports a list of vectors that is not a basis.
var ErrBasis = errors.New("mat: the vectors are not a basis")

// region standard
// MatrixOf returns the m by n matrix of a linear map t of R^n to R^m.
// Its column j is the image t(e_j) of the standard basis vector e_j.
func MatrixOf(t func(Vec) Vec, n, m int) (Matrix, error) {
	a := Zero(m, n)
	for j := 0; j < n; j++ {
		e := make(Vec, n)
		e[j] = 1
		col := t(e)
		if len(col) != m {
			return nil, ErrSize
		}
		for i := 0; i < m; i++ {
			a[i][j] = col[i]
		}
	}
	return a, nil
}

// endregion

// region bases
// MatrixIn returns the matrix of a linear map in two bases. The columns of
// c are the basis C of the target R^m, and the columns of images are the
// images T b_1, ..., T b_n of the basis B. Column j of the result holds the
// coordinates of T b_j in C: it solves C y = T b_j. The function reduces
// [C | images] to [I | M] and returns M.
func MatrixIn(c, images Matrix) (Matrix, error) {
	m, n := len(c), cols(images)
	if cols(c) != m || len(images) != m {
		return nil, ErrShape
	}
	w := Zero(m, m+n) // the augmented matrix [C | images]
	for i := 0; i < m; i++ {
		copy(w[i], c[i])
		copy(w[i][m:], images[i])
	}
	for k := 0; k < m; k++ {
		p := k // the row with the largest entry in column k
		for i := k + 1; i < m; i++ {
			if math.Abs(w[i][k]) > math.Abs(w[p][k]) {
				p = i
			}
		}
		if math.Abs(w[p][k]) < 1e-12 {
			return nil, ErrBasis // no pivot: the columns of c are dependent
		}
		w[k], w[p] = w[p], w[k]
		pivot := w[k][k]
		for j := k; j < m+n; j++ {
			w[k][j] /= pivot
		}
		for i := 0; i < m; i++ {
			if i != k && w[i][k] != 0 {
				f := w[i][k]
				for j := k; j < m+n; j++ {
					w[i][j] -= f * w[k][j]
				}
			}
		}
	}
	out := Zero(m, n)
	for i := 0; i < m; i++ {
		copy(out[i], w[i][m:])
	}
	return out, nil
}

// endregion
