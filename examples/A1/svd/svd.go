// Package svd computes the singular value decomposition A = U Σ V^T of a real
// matrix by the one-sided Jacobi method, the pseudoinverse, and the best
// approximations of low rank of a grey picture. It holds the listings of A1
// Linear Algebra, Chapter 13 (The singular value decomposition), Sections
// 13.2, 13.5 and 13.7.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package svd

import "math"

// Matrix is a dense matrix stored by rows.
type Matrix [][]float64

func zeros(m, n int) Matrix {
	a := make(Matrix, m)
	for i := range a {
		a[i] = make([]float64, n)
	}
	return a
}

func clone(a Matrix) Matrix {
	b := zeros(len(a), len(a[0]))
	for i := range a {
		copy(b[i], a[i])
	}
	return b
}

// Transpose returns a^T.
func Transpose(a Matrix) Matrix {
	b := zeros(len(a[0]), len(a))
	for i := range a {
		for j := range a[i] {
			b[j][i] = a[i][j]
		}
	}
	return b
}

// rotate makes columns p and q of u orthogonal with a plane rotation, and
// applies the same rotation to columns p and q of v. It reports whether it
// rotated. Columns that are orthogonal to the relative tolerance tol stay as
// they are, and so do columns whose dot product is below floor: these are
// columns at the level of the rounding errors.
func rotate(u, v Matrix, p, q int, tol, floor float64) bool {
	// region rotate
	alpha, beta, gamma := 0.0, 0.0, 0.0 // the entries pp, qq, pq of U^T U
	for i := range u {
		alpha += u[i][p] * u[i][p]
		beta += u[i][q] * u[i][q]
		gamma += u[i][p] * u[i][q]
	}
	if math.Abs(gamma) <= tol*math.Sqrt(alpha*beta) || math.Abs(gamma) <= floor {
		return false
	}
	zeta := (beta - alpha) / (2 * gamma)
	t := 1 / (math.Abs(zeta) + math.Sqrt(zeta*zeta+1))
	if zeta < 0 {
		t = -t
	}
	c := 1 / math.Sqrt(t*t+1)
	s := t * c
	for i := range u {
		uip, uiq := u[i][p], u[i][q]
		u[i][p], u[i][q] = c*uip-s*uiq, s*uip+c*uiq
	}
	for i := range v {
		vip, viq := v[i][p], v[i][q]
		v[i][p], v[i][q] = c*vip-s*viq, s*vip+c*viq
	}
	return true
	// endregion
}

// SVD returns the singular value decomposition of the m x n matrix a in its
// thin form: with k = min(m, n), the k singular values, largest first, the
// m x k matrix u and the n x k matrix v with orthonormal columns, and the
// number of sweeps. Then a = u diag(sigma) v^T. A column of u whose singular
// value is 0 is left 0.
func SVD(a Matrix) (u Matrix, sigma []float64, v Matrix, sweeps int) {
	if len(a) < len(a[0]) { // a wide matrix: a^T = v Σ u^T
		v, sigma, u, sweeps = SVD(Transpose(a))
		return u, sigma, v, sweeps
	}
	// region sweep
	m, n := len(a), len(a[0])
	u, v = clone(a), zeros(n, n)
	for i := range v {
		v[i][i] = 1
	}
	tol := float64(m) * 1e-16
	floor := 0.0 // (tol times the Frobenius norm of a), squared
	for i := range a {
		for j := range a[i] {
			floor += a[i][j] * a[i][j]
		}
	}
	floor *= tol * tol
	for sweeps = 1; sweeps <= 40; sweeps++ {
		rotated := false
		for p := 0; p < n-1; p++ { // one sweep: every pair p < q once
			for q := p + 1; q < n; q++ {
				if rotate(u, v, p, q, tol, floor) {
					rotated = true
				}
			}
		}
		if !rotated {
			break
		}
	}
	sigma = make([]float64, n)
	for j := range sigma { // the lengths of the columns are the singular values
		for i := 0; i < m; i++ {
			sigma[j] += u[i][j] * u[i][j]
		}
		sigma[j] = math.Sqrt(sigma[j])
		for i := 0; i < m && sigma[j] > 0; i++ {
			u[i][j] /= sigma[j]
		}
	}
	sortColumns(u, sigma, v)
	return u, sigma, v, sweeps
	// endregion
}

// sortColumns puts the singular values in decreasing order and moves the
// columns of u and v with them.
func sortColumns(u Matrix, sigma []float64, v Matrix) {
	for j := range sigma {
		k := j
		for l := j + 1; l < len(sigma); l++ {
			if sigma[l] > sigma[k] {
				k = l
			}
		}
		if k == j {
			continue
		}
		sigma[j], sigma[k] = sigma[k], sigma[j]
		for _, w := range []Matrix{u, v} {
			for i := range w {
				w[i][j], w[i][k] = w[i][k], w[i][j]
			}
		}
	}
}
