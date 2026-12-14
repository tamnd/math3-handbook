package qr

// Reflector returns the vector v of the Householder reflection
// H = I - 2 v v^T / (v^T v) that sends x to alpha e_1, and the number alpha.
// It chooses alpha = -sign(x_1) |x|, so that x_1 - alpha adds two numbers of
// one sign and loses nothing to cancellation.
func Reflector(x []float64) (v []float64, alpha float64) {
	// region reflector
	alpha = Norm(x)
	if x[0] > 0 {
		alpha = -alpha // alpha has the sign opposite to x_1
	}
	v = append([]float64(nil), x...)
	v[0] -= alpha // v = x - alpha e_1, the normal of the mirror
	return v, alpha
	// endregion
}

// Householder returns an m by m orthogonal q and an m by n upper triangular r
// with a = qr, by Householder reflections. The diagonal of r may have
// negative entries.
func Householder(a Matrix) (q, r Matrix) {
	m, n := len(a), len(a[0])
	q, r = Identity(m), Clone(a)
	// region factor
	for k := 0; k < n && k < m-1; k++ {
		v, _ := Reflector(Column(r, k)[k:]) // the part of column k on and below the diagonal
		vv := Dot(v, v)
		if vv == 0 {
			continue // that part is already zero
		}
		for j := k; j < n; j++ { // r <- H r, one column at a time
			s := 0.0
			for i := k; i < m; i++ {
				s += v[i-k] * r[i][j]
			}
			for i := k; i < m; i++ {
				r[i][j] -= 2 * s / vv * v[i-k]
			}
		}
		for i := 0; i < m; i++ { // q <- q H, one row at a time
			s := 0.0
			for l := k; l < m; l++ {
				s += q[i][l] * v[l-k]
			}
			for l := k; l < m; l++ {
				q[i][l] -= 2 * s / vv * v[l-k]
			}
		}
	}
	// endregion
	return q, r
}
