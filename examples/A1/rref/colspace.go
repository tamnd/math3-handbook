package rref

// InColumnSpace reports whether b is in the column space of a, that is,
// whether a x = b has a solution. If it has, InColumnSpace also returns
// the solution with each free variable 0. An entry with absolute value at
// most tol counts as zero.
func InColumnSpace(a Matrix, b []float64, tol float64) (bool, []float64) {
	m := len(a)
	n := 0
	if m > 0 {
		n = len(a[0])
	}
	// region member
	aug := make(Matrix, m) // the m by (n+1) matrix [a | b]
	for i := range a {
		aug[i] = append(append([]float64(nil), a[i]...), b[i])
	}
	r, pivots := RREF(aug, tol)
	if len(pivots) > 0 && pivots[len(pivots)-1] == n {
		return false, nil // a pivot in the last column: 0 = 1
	}
	x := make([]float64, n) // free variables 0
	for i, p := range pivots {
		x[p] = r[i][n] // row i reads x_p + (free terms) = r[i][n]
	}
	return true, x
	// endregion
}
