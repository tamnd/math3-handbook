package rref

// Subspaces holds a basis of each of the four subspaces of an m by n
// matrix: the column space C(A) and the left null space N(A^T) in R^m,
// the row space C(A^T) and the null space N(A) in R^n.
type Subspaces struct {
	Column, LeftNull, Row, Null [][]float64
}

// FourSubspaces finds a basis of each of the four subspaces of a by one
// reduction of the block matrix [a | I]. An entry with absolute value at
// most tol counts as zero.
func FourSubspaces(a Matrix, tol float64) Subspaces {
	m := len(a)
	n := 0
	if m > 0 {
		n = len(a[0])
	}
	// region four
	aug := make(Matrix, m) // the m by (n+m) matrix [a | I]
	for i := range a {
		aug[i] = make([]float64, n+m)
		copy(aug[i], a[i])
		aug[i][n+i] = 1
	}
	r, all := RREF(aug, tol)
	var s Subspaces
	var pivots []int // the pivot columns of a itself
	for _, p := range all {
		if p < n {
			pivots = append(pivots, p)
		}
	}
	rk := len(pivots)
	_, s.Column = PivotColumns(a, tol) // pivot columns of a
	for i := 0; i < rk; i++ {
		s.Row = append(s.Row, append([]float64(nil), r[i][:n]...)) // nonzero rows of R
	}
	rA := make(Matrix, m) // the left block R = rref(a)
	for i := range a {
		rA[i] = r[i][:n]
	}
	s.Null = SpecialSolutions(rA, pivots)
	for i := rk; i < m; i++ {
		s.LeftNull = append(s.LeftNull, append([]float64(nil), r[i][n:]...)) // last m-r rows of E
	}
	return s
	// endregion
}
