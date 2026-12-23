package haar

import "math/rand"

// RandomOrthogonal returns a random element of O(n) with the invariant law.
// It works in the lower right corner of the matrix, in the sizes 1 to n.
//
// region orthogonal
func RandomOrthogonal(r *rand.Rand, n int) [][]float64 {
	q := identity(n)
	if r.Intn(2) == 0 {
		q[n-1][n-1] = -1
	}
	for s := n - 2; s >= 0; s-- { // the size is k = n - s
		w, l := make([]float64, n), 0.0
		for l == 0 { // a zero vector has no direction
			for i := s; i < n; i++ {
				w[i] = r.NormFloat64()
			}
			l = norm(w)
		}
		for i := range w {
			w[i] = -w[i] / l
		}
		w[s]++ // now w = e - v
		reflect(q, w, s)
	}
	return q
}

// endregion

// reflect replaces q by (I - 2ww^T/|w|^2) q. Only the rows and the columns
// from s on are used, because the others do not change.
func reflect(q [][]float64, w []float64, s int) {
	l := norm(w)
	if l == 0 {
		return
	}
	for j := s; j < len(q); j++ {
		var p float64
		for i := s; i < len(q); i++ {
			p += w[i] * q[i][j]
		}
		p *= 2 / (l * l)
		for i := s; i < len(q); i++ {
			q[i][j] -= p * w[i]
		}
	}
}
