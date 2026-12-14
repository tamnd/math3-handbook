package svd

import (
	"math"
	"math/rand"
)

// Randomized returns approximations of the k largest singular values of a
// by the randomized method of Halko, Martinsson and Tropp: multiply a by a
// random n x (k+p) matrix, run q power steps, make the columns orthonormal
// and take the singular values of the small matrix Q^T a.
func Randomized(a Matrix, k, p, q int, rng *rand.Rand) []float64 {
	n := len(a[0])
	l := k + p
	omega := zeros(n, l)
	for i := range omega {
		for j := range omega[i] {
			omega[i][j] = rng.NormFloat64()
		}
	}
	y := orthonormal(mul(a, omega))
	at := Transpose(a)
	for step := 0; step < q; step++ { // power steps: y = a a^T y
		y = orthonormal(mul(a, orthonormal(mul(at, y))))
	}
	b := mul(Transpose(y), a) // l x n, small
	_, sigma, _, _ := SVD(b)
	if k > len(sigma) {
		k = len(sigma)
	}
	return sigma[:k]
}

func mul(a, b Matrix) Matrix {
	c := zeros(len(a), len(b[0]))
	for i := range a {
		for t, ait := range a[i] {
			for j := range b[t] {
				c[i][j] += ait * b[t][j]
			}
		}
	}
	return c
}

// orthonormal returns a matrix whose columns are an orthonormal basis of the
// column space of y, by modified Gram-Schmidt run twice.
func orthonormal(y Matrix) Matrix {
	q := clone(y)
	m, l := len(q), len(q[0])
	for pass := 0; pass < 2; pass++ {
		for j := 0; j < l; j++ {
			for i := 0; i < j; i++ {
				d := 0.0
				for r := 0; r < m; r++ {
					d += q[r][i] * q[r][j]
				}
				for r := 0; r < m; r++ {
					q[r][j] -= d * q[r][i]
				}
			}
			norm := 0.0
			for r := 0; r < m; r++ {
				norm += q[r][j] * q[r][j]
			}
			if norm > 0 {
				norm = 1 / math.Sqrt(norm)
			}
			for r := 0; r < m; r++ {
				q[r][j] *= norm
			}
		}
	}
	return q
}
