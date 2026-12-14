package rref

// PivotColumns returns the indices of the pivot columns of a, and the
// columns of a at those indices. By the theorem of Chapter 5 these columns
// are a basis of the column space of a. An entry with absolute value at
// most tol counts as zero.
func PivotColumns(a Matrix, tol float64) ([]int, [][]float64) {
	// region pivotcols
	_, pivots := RREF(a, tol) // only the places of the pivots are needed
	basis := make([][]float64, len(pivots))
	for k, j := range pivots {
		col := make([]float64, len(a))
		for i := range a {
			col[i] = a[i][j] // column j of a itself, not of rref(a)
		}
		basis[k] = col
	}
	return pivots, basis
	// endregion
}

// Extend extends the independent vectors vs of R^m to a basis of R^m.
// It puts the vectors and then e_1, ..., e_m as the columns of an m by
// (k+m) matrix and keeps the pivot columns. The vectors vs come first, so
// they are all pivot columns when they are independent.
func Extend(vs [][]float64, m int, tol float64) [][]float64 {
	// region extend
	k := len(vs)
	a := make(Matrix, m) // the columns v_1, ..., v_k, e_1, ..., e_m
	for i := 0; i < m; i++ {
		a[i] = make([]float64, k+m)
		for j, v := range vs {
			a[i][j] = v[i]
		}
		a[i][k+i] = 1
	}
	_, basis := PivotColumns(a, tol)
	return basis
	// endregion
}
