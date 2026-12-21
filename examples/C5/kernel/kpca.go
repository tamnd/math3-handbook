package kernel

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C5/describe"
)

// KPCA returns the first k eigenvalues of the centred Gram matrix JKJ, with J = I - 11^T/n, in decreasing order,
// their sum over all n eigenvalues, and the scores: row i holds sqrt(mu_j) u_j(i) for j = 1, ..., k. The sign of
// u_j makes its entry of largest size positive.
func KPCA(K [][]float64, k int) (mu []float64, total float64, scores [][]float64) {
	n := len(K)
	// region krn-kpca
	row := make([]float64, n) // row means; K is symmetric, so they are also the column means
	all := 0.0
	for i := range K {
		for j := range K[i] {
			row[i] += K[i][j] / float64(n)
		}
		all += row[i] / float64(n)
	}
	Kc := make([][]float64, n)
	for i := range K {
		Kc[i] = make([]float64, n)
		for j := range K[i] {
			Kc[i][j] = K[i][j] - row[i] - row[j] + all
		}
		total += Kc[i][i]
	}
	ev, U := describe.Eigen(Kc)
	scores = make([][]float64, n)
	for i := range scores {
		scores[i] = make([]float64, k)
	}
	for j := 0; j < k; j++ {
		big := 0
		for i := range U {
			if math.Abs(U[i][j]) > math.Abs(U[big][j]) {
				big = i
			}
		}
		sign := math.Copysign(1, U[big][j])
		for i := range U {
			scores[i][j] = sign * math.Sqrt(ev[j]) * U[i][j]
		}
	}
	// endregion
	return ev[:k], total, scores
}
