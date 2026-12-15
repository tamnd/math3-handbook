package rsvd

// A2, Chapter 14: Numerical linear algebra. This file finds an orthonormal
// basis Q of the approximate range of a matrix by random sampling, and the
// error |A - Q Q^T A| that it leaves (Section 14.5). The singular values
// come from the Jacobi SVD of A1, Chapter 13.

import (
	"math"
	"math/rand"

	"github.com/tamnd/math3-handbook/examples/A1/svd"
)

func mul(a, b svd.Matrix) svd.Matrix {
	c := make(svd.Matrix, len(a))
	for i := range a {
		c[i] = make([]float64, len(b[0]))
		for t, ait := range a[i] {
			for j := range b[t] {
				c[i][j] += ait * b[t][j]
			}
		}
	}
	return c
}

// orth makes the columns of y orthonormal by modified Gram-Schmidt, run
// twice. A column that falls to 0 stays 0.
func orth(y svd.Matrix) svd.Matrix {
	m, l := len(y), len(y[0])
	for pass := 0; pass < 2; pass++ {
		for j := 0; j < l; j++ {
			for i := 0; i < j; i++ {
				d := 0.0
				for r := 0; r < m; r++ {
					d += y[r][i] * y[r][j]
				}
				for r := 0; r < m; r++ {
					y[r][j] -= d * y[r][i]
				}
			}
			s := 0.0
			for r := 0; r < m; r++ {
				s += y[r][j] * y[r][j]
			}
			if s > 0 {
				s = 1 / math.Sqrt(s)
			}
			for r := 0; r < m; r++ {
				y[r][j] *= s
			}
		}
	}
	return y
}

// RangeFinder returns an m x l matrix Q with orthonormal columns whose span
// holds most of the range of a, from l Gaussian samples and q power steps.
func RangeFinder(a svd.Matrix, l, q int, rng *rand.Rand) svd.Matrix {
	// region range
	n := len(a[0])
	omega := make(svd.Matrix, n) // n x l, independent N(0, 1) entries
	for i := range omega {
		omega[i] = make([]float64, l)
		for j := range omega[i] {
			omega[i][j] = rng.NormFloat64()
		}
	}
	y := orth(mul(a, omega)) // l samples of the range of a
	at := svd.Transpose(a)
	for step := 0; step < q; step++ { // y = orth(a a^T y)
		y = orth(mul(a, orth(mul(at, y))))
	}
	// endregion
	return y
}

// Error returns the spectral norm of a - Q Q^T a.
func Error(a, q svd.Matrix) float64 {
	b := mul(q, mul(svd.Transpose(q), a))
	for i := range b {
		for j := range b[i] {
			b[i][j] = a[i][j] - b[i][j]
		}
	}
	_, sigma, _, _ := svd.SVD(b)
	return sigma[0]
}

// Test returns a matrix U diag(sigma) V^T with random orthonormal U (m x r)
// and V (n x r), r = len(sigma), for the experiments.
func Test(m, n int, sigma []float64, rng *rand.Rand) svd.Matrix {
	r := len(sigma)
	u := make(svd.Matrix, m)
	for i := range u {
		u[i] = make([]float64, r)
		for j := range u[i] {
			u[i][j] = rng.NormFloat64()
		}
	}
	v := make(svd.Matrix, n)
	for i := range v {
		v[i] = make([]float64, r)
		for j := range v[i] {
			v[i][j] = rng.NormFloat64()
		}
	}
	u, v = orth(u), orth(v)
	for i := range u {
		for j := range u[i] {
			u[i][j] *= sigma[j]
		}
	}
	return mul(u, svd.Transpose(v))
}
