package qr

// Classical returns q with orthonormal columns and an upper triangular r with
// positive diagonal such that a = qr, by classical Gram-Schmidt. The m by n
// matrix a must have independent columns; otherwise it returns ErrDependent.
func Classical(a Matrix) (q, r Matrix, err error) {
	m, n := len(a), len(a[0])
	q, r = Zero(m, n), Zero(n, n)
	// region classical
	for j := 0; j < n; j++ {
		aj := Column(a, j)
		v := Column(a, j)
		for i := 0; i < j; i++ {
			qi := Column(q, i)
			r[i][j] = Dot(qi, aj) // the coordinate of a_j along q_i
			for k := range v {
				v[k] -= r[i][j] * qi[k]
			}
		}
		r[j][j] = Norm(v) // what is left of a_j is orthogonal to q_1, ..., q_{j-1}
		if r[j][j] == 0 {
			return nil, nil, ErrDependent
		}
		for k := range v {
			q[k][j] = v[k] / r[j][j]
		}
	}
	// endregion
	return q, r, nil
}

// Modified does the same as Classical by modified Gram-Schmidt: each
// coordinate is taken from the vector that is left after the steps before
// it, not from the column of a. In exact arithmetic the two agree.
func Modified(a Matrix) (q, r Matrix, err error) {
	m, n := len(a), len(a[0])
	q, r = Zero(m, n), Zero(n, n)
	for j := 0; j < n; j++ {
		v := Column(a, j)
		for i := 0; i < j; i++ {
			qi := Column(q, i)
			// region modified
			r[i][j] = Dot(qi, v) // v, not a_j: the part along q_1, ..., q_{i-1} is gone
			for k := range v {
				v[k] -= r[i][j] * qi[k]
			}
			// endregion
		}
		r[j][j] = Norm(v)
		if r[j][j] == 0 {
			return nil, nil, ErrDependent
		}
		for k := range v {
			q[k][j] = v[k] / r[j][j]
		}
	}
	return q, r, nil
}
