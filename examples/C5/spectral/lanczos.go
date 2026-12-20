package spectral

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C5/cluster"
)

// Lanczos runs at most m steps of the Lanczos method on the symmetric operator mul of size n, from the start
// vector q, with full reorthogonalization: each new vector is made orthogonal to all the earlier ones twice, so
// the basis stays orthonormal to rounding error. It returns the Ritz values in increasing order, the Ritz vectors
// as the columns of an n-by-s matrix, and the residual norms |beta_s e_s^T y|, where s <= m is the number of
// steps taken. The method stops early when the Krylov space becomes invariant.
func Lanczos(n, m int, mul func(x, y []float64), q []float64) (theta []float64, Y [][]float64, res []float64) {
	Q := [][]float64{}
	v := append([]float64(nil), q...)
	scale(v, 1/norm(v))
	var alpha, beta []float64
	w := make([]float64, n)
	for step := 0; step < m; step++ {
		Q = append(Q, v)
		mul(v, w)
		alpha = append(alpha, dot(v, w))
		for pass := 0; pass < 2; pass++ {
			for _, u := range Q {
				c := dot(u, w)
				for i := range w {
					w[i] -= c * u[i]
				}
			}
		}
		b := norm(w)
		beta = append(beta, b)
		if b < 1e-12 {
			break
		}
		v = append([]float64(nil), w...)
		scale(v, 1/b)
	}
	s := len(alpha)
	T := make([][]float64, s)
	for i := range T {
		T[i] = make([]float64, s)
		T[i][i] = alpha[i]
		if i+1 < s {
			T[i][i+1] = beta[i]
		}
	}
	for i := 0; i+1 < s; i++ {
		T[i+1][i] = beta[i]
	}
	theta, S := Smallest(T)
	Y = make([][]float64, n)
	for i := range Y {
		Y[i] = make([]float64, s)
		for k := 0; k < s; k++ {
			for j := 0; j < s; j++ {
				Y[i][k] += Q[j][i] * S[j][k]
			}
		}
	}
	res = make([]float64, s)
	for k := range res {
		res[k] = math.Abs(beta[s-1] * S[s-1][k])
	}
	return theta, Y, res
}

// SmallestSym returns the k smallest eigenvalues of L_sym and unit eigenvectors as the columns of an n-by-k
// matrix, by m steps of Lanczos from a normal start vector drawn with the given seed. The graph must have no
// isolated vertex.
func SmallestSym(g *Graph, k, m int, seed uint64) ([]float64, [][]float64, []float64) {
	s := g.InvSqrtDegrees()
	r := cluster.NewRng(seed)
	q := make([]float64, g.N)
	for i := range q {
		q[i] = r.Normal()
	}
	theta, Y, res := Lanczos(g.N, m, func(x, y []float64) { g.MulSym(s, x, y) }, q)
	U := make([][]float64, g.N)
	for i := range U {
		U[i] = Y[i][:k]
	}
	return theta[:k], U, res[:k]
}

func dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

func norm(x []float64) float64 { return math.Sqrt(dot(x, x)) }

func scale(x []float64, c float64) {
	for i := range x {
		x[i] *= c
	}
}
