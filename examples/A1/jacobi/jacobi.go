// Package jacobi finds the eigenvalues and eigenvectors of a symmetric
// matrix by the cyclic Jacobi method. It holds the listings of A1 Linear
// Algebra, Chapter 12 (Symmetric matrices), Section 12.6.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package jacobi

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

// Off returns the size of the part of a off the diagonal: the square root
// of the sum of the squares of the entries a[i][j] with i != j.
func Off(a Matrix) float64 {
	s := 0.0
	for i := range a {
		for j := range a[i] {
			if i != j {
				s += a[i][j] * a[i][j]
			}
		}
	}
	return math.Sqrt(s)
}

// rotate replaces a by J^T a J and v by v J, where J is the rotation in the
// plane of the coordinates p and q that makes the new a[p][q] zero.
func rotate(a, v Matrix, p, q int) {
	// region rotation
	if a[p][q] == 0 {
		return
	}
	theta := (a[q][q] - a[p][p]) / (2 * a[p][q])
	t := 1 / (math.Abs(theta) + math.Sqrt(theta*theta+1)) // tan of the angle
	if theta < 0 {
		t = -t
	}
	c := 1 / math.Sqrt(t*t+1)
	s := t * c
	for k := range a { // columns p and q of a J
		akp, akq := a[k][p], a[k][q]
		a[k][p], a[k][q] = c*akp-s*akq, s*akp+c*akq
	}
	for k := range a { // rows p and q of J^T (a J)
		apk, aqk := a[p][k], a[q][k]
		a[p][k], a[q][k] = c*apk-s*aqk, s*apk+c*aqk
	}
	a[p][q], a[q][p] = 0, 0 // zero in exact arithmetic
	for k := range v {      // the eigenvectors collect the rotations
		vkp, vkq := v[k][p], v[k][q]
		v[k][p], v[k][q] = c*vkp-s*vkq, s*vkp+c*vkq
	}
	// endregion
}

// Eigen returns the eigenvalues of the symmetric matrix a0 and an
// orthogonal V whose columns are eigenvectors, with a0 = V diag(vals) V^T,
// and the number of sweeps it took. It sweeps until Off is at most tol times
// the size of a0. It does not change a0.
func Eigen(a0 Matrix, tol float64) (vals []float64, v Matrix, sweeps int) {
	// region sweep
	n := len(a0)
	a := clone(a0)
	v = make(Matrix, n)
	for i := range v {
		v[i] = make([]float64, n)
		v[i][i] = 1
	}
	size := 0.0
	for i := range a {
		for j := range a[i] {
			size += a[i][j] * a[i][j]
		}
	}
	size = math.Sqrt(size)
	for sweeps = 0; sweeps < 30 && Off(a) > tol*size; sweeps++ {
		for p := 0; p < n-1; p++ { // one sweep: every pair p < q once
			for q := p + 1; q < n; q++ {
				rotate(a, v, p, q)
			}
		}
	}
	vals = make([]float64, n)
	for i := range vals {
		vals[i] = a[i][i]
	}
	return vals, v, sweeps
	// endregion
}
