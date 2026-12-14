package rref

// BackSubstitute solves u x = c, where u is square and upper triangular.
// It returns ErrSingular if a diagonal entry of u is zero.
func BackSubstitute(u Matrix, c []float64) ([]float64, error) {
	// region backsub
	n := len(u)
	x := make([]float64, n)
	for i := n - 1; i >= 0; i-- { // from the last equation up
		if u[i][i] == 0 {
			return nil, ErrSingular
		}
		s := c[i]
		for j := i + 1; j < n; j++ {
			s -= u[i][j] * x[j] // move the known terms to the right
		}
		x[i] = s / u[i][i]
	}
	return x, nil
	// endregion
}
