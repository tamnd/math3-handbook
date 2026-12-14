// Package lu factors square matrices as A = LU and PA = LU. It holds
// the listings of A1 Linear Algebra, Chapter 3 (Matrices), Section 3.7.
//
// The text prints the parts of this file between a line
// "// region <name>" and the next line "// endregion".
package lu

import (
	"errors"
	"math"
)

// Matrix is a dense matrix of float64, stored by rows.
type Matrix [][]float64

// ErrZeroPivot reports a zero pivot where the method needs a nonzero one.
var ErrZeroPivot = errors.New("lu: zero pivot")

func clone(a Matrix) Matrix {
	c := make(Matrix, len(a))
	for i := range a {
		c[i] = append([]float64(nil), a[i]...)
	}
	return c
}

// Factor returns L and U with A = LU, for elimination with no row
// exchange. L is unit lower triangular and holds the multipliers.
// Factor returns ErrZeroPivot if a pivot is zero. It does not change a.
func Factor(a Matrix) (l, u Matrix, err error) {
	// region factor
	n := len(a)
	u = clone(a)
	l = make(Matrix, n)
	for i := range l {
		l[i] = make([]float64, n)
		l[i][i] = 1
	}
	for k := 0; k < n; k++ { // column k: clear the entries below the pivot
		if u[k][k] == 0 {
			return nil, nil, ErrZeroPivot
		}
		for i := k + 1; i < n; i++ {
			f := u[i][k] / u[k][k] // the multiplier l_ik
			l[i][k] = f
			u[i][k] = 0 // the aim of the step, without round-off
			for j := k + 1; j < n; j++ {
				u[i][j] -= f * u[k][j] // row i minus f times row k
			}
		}
	}
	return l, u, nil
	// endregion
}

// Solve solves LUx = b: first Lc = b from the top down, then Ux = c
// from the bottom up. It does not change its arguments.
func Solve(l, u Matrix, b []float64) ([]float64, error) {
	// region solve
	n := len(l)
	c := make([]float64, n)
	for i := 0; i < n; i++ { // forward: L c = b, and l_ii = 1
		s := b[i]
		for j := 0; j < i; j++ {
			s -= l[i][j] * c[j]
		}
		c[i] = s
	}
	x := make([]float64, n)
	for i := n - 1; i >= 0; i-- { // backward: U x = c
		if u[i][i] == 0 {
			return nil, ErrZeroPivot
		}
		s := c[i]
		for j := i + 1; j < n; j++ {
			s -= u[i][j] * x[j]
		}
		x[i] = s / u[i][i]
	}
	return x, nil
	// endregion
}

// FactorPivot returns perm, L and U with PA = LU, where row i of PA is
// row perm[i] of A. In each column it takes as pivot the entry of
// largest absolute value on or below the diagonal (partial pivoting).
// It returns ErrZeroPivot when a whole column below the diagonal is zero,
// which happens exactly when a is singular.
func FactorPivot(a Matrix) (perm []int, l, u Matrix, err error) {
	n := len(a)
	u = clone(a)
	l = make(Matrix, n)
	perm = make([]int, n)
	for i := range l {
		l[i] = make([]float64, n)
		perm[i] = i
	}
	for k := 0; k < n; k++ {
		// region pivot
		p := k // the row with the largest entry in column k
		for i := k + 1; i < n; i++ {
			if math.Abs(u[i][k]) > math.Abs(u[p][k]) {
				p = i
			}
		}
		if u[p][k] == 0 {
			return nil, nil, nil, ErrZeroPivot
		}
		u[k], u[p] = u[p], u[k]             // exchange the rows of U,
		l[k], l[p] = l[p], l[k]             // the multipliers found so far,
		perm[k], perm[p] = perm[p], perm[k] // and the record of P
		// endregion
		for i := k + 1; i < n; i++ {
			f := u[i][k] / u[k][k]
			l[i][k] = f
			u[i][k] = 0
			for j := k + 1; j < n; j++ {
				u[i][j] -= f * u[k][j]
			}
		}
	}
	for i := range l {
		l[i][i] = 1
	}
	return perm, l, u, nil
}

// SolvePivot solves Ax = b from PA = LU: it solves LUx = Pb.
func SolvePivot(perm []int, l, u Matrix, b []float64) ([]float64, error) {
	pb := make([]float64, len(b))
	for i, p := range perm {
		pb[i] = b[p]
	}
	return Solve(l, u, pb)
}
