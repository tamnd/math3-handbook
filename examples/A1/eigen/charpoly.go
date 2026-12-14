// Package eigen computes eigenvalues. It holds the listings of A1 Linear
// Algebra, Chapter 8 (Eigenvalues and eigenvectors): the characteristic
// polynomial of a small matrix in Section 8.2, and the power method, the
// Rayleigh quotient and inverse iteration in Section 8.8.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package eigen

import "github.com/tamnd/math3-handbook/examples/A1/det"

// Matrix is a dense square matrix of float64, stored by rows.
type Matrix = det.Matrix

// CharPoly2 returns the coefficients 1, -tr A, det A of the characteristic
// polynomial det(tI - A) of a 2 by 2 matrix, from the highest power down.
func CharPoly2(a Matrix) [3]float64 {
	// region two
	t := a[0][0] + a[1][1]                 // the trace
	d := a[0][0]*a[1][1] - a[0][1]*a[1][0] // the determinant
	return [3]float64{1, -t, d}
	// endregion
}

// CharPoly3 returns the coefficients 1, -tr A, M11 + M22 + M33, -det A of
// the characteristic polynomial det(tI - A) of a 3 by 3 matrix.
func CharPoly3(a Matrix) [4]float64 {
	// region three
	t := a[0][0] + a[1][1] + a[2][2]         // the trace
	m := a[1][1]*a[2][2] - a[1][2]*a[2][1] + // M11
		a[0][0]*a[2][2] - a[0][2]*a[2][0] + // M22
		a[0][0]*a[1][1] - a[0][1]*a[1][0] // M33
	d := a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1]) -
		a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0]) +
		a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]) // det A along row 1
	return [4]float64{1, -t, m, -d}
	// endregion
}

// Eval returns the value of the polynomial with the coefficients c, from
// the highest power down, at the point x, by Horner's rule.
func Eval(c []float64, x float64) float64 {
	s := 0.0
	for _, v := range c {
		s = s*x + v
	}
	return s
}
