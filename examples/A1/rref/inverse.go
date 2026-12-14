package rref

// A1, Chapter 3: Matrices. Inversion by Gauss-Jordan, Section 3.3.

import "math"

// Inverse returns the inverse of the square matrix a. It row-reduces
// the block matrix [a | I] and reads the inverse from the right half.
// It returns ErrSingular when the reduced form of a is not I, with
// entries at most tol in absolute value taken as zero.
func Inverse(a Matrix, tol float64) (Matrix, error) {
	// region gaussjordan
	n := len(a)
	aug := make(Matrix, n) // the n by 2n matrix [a | I]
	for i := range a {
		aug[i] = make([]float64, 2*n)
		copy(aug[i], a[i])
		aug[i][n+i] = 1
	}
	r, pivots := RREF(aug, tol)
	if len(pivots) < n || pivots[n-1] != n-1 {
		return nil, ErrSingular // a pivot is missing on the left
	}
	inv := make(Matrix, n)
	for i := range r {
		inv[i] = r[i][n:] // the left half is I, the right half is the inverse
	}
	return inv, nil
	// endregion
}

// Residual returns the largest entry of |a b - I| in absolute value.
func Residual(a, b Matrix) float64 {
	worst := 0.0
	for i := range a {
		for j := range b[0] {
			s := 0.0
			for k := range b {
				s += a[i][k] * b[k][j]
			}
			if i == j {
				s--
			}
			worst = math.Max(worst, math.Abs(s))
		}
	}
	return worst
}
