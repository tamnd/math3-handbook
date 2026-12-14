package svd

// Pinv returns the pseudoinverse V Σ^+ U^T of a. Singular values at most tol
// times the largest one count as zero.
func Pinv(a Matrix, tol float64) Matrix {
	// region pinv
	u, sigma, v, _ := SVD(a)
	m, n := len(a), len(a[0])
	x := zeros(n, m)
	for k, s := range sigma {
		if s <= tol*sigma[0] {
			break // the values are sorted, so the rest count as zero too
		}
		for i := 0; i < n; i++ { // add v_k u_k^T / σ_k
			for j := 0; j < m; j++ {
				x[i][j] += v[i][k] * u[j][k] / s
			}
		}
	}
	return x
	// endregion
}
