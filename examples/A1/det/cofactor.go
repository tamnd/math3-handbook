package det

// minor returns the matrix a without row 0 and column j.
func minor(a Matrix, j int) Matrix {
	n := len(a)
	m := make(Matrix, n-1)
	for i := 1; i < n; i++ {
		row := make([]float64, 0, n-1)
		row = append(row, a[i][:j]...)
		m[i-1] = append(row, a[i][j+1:]...)
	}
	return m
}

// Cofactor returns the determinant of a by expansion along the first row,
// with each minor expanded again in the same way. It makes about e n!
// multiplications, so it is useful only for small n.
func Cofactor(a Matrix) float64 {
	// region recursive
	n := len(a)
	if n == 0 {
		return 1 // the empty product
	}
	d, sign := 0.0, 1.0
	for j := 0; j < n; j++ {
		if a[0][j] != 0 {
			d += sign * a[0][j] * Cofactor(minor(a, j)) // a_1j times C_1j
		}
		sign = -sign // the signs alternate along the row
	}
	return d
	// endregion
}
