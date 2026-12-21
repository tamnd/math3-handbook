package classify

import (
	"sort"

	"github.com/tamnd/math3-handbook/examples/C5/cluster"
)

// Neighbours returns the indices of the k rows of X nearest to x in the Euclidean distance, nearest first, with
// ties broken by the smaller index.
func Neighbours(X [][]float64, x []float64, k int) []int {
	d := make([]float64, len(X))
	idx := make([]int, len(X))
	for i, z := range X {
		d[i], idx[i] = cluster.SqDist(x, z), i
	}
	sort.SliceStable(idx, func(a, b int) bool { return d[idx[a]] < d[idx[b]] })
	return idx[:k]
}

// KNN classifies each row of Q by alg:clf-knn: the class most frequent among its k nearest training points, with a
// tie broken by the class of the nearest point among the tied classes. It also returns the fraction of the k
// neighbours in class 1, the score of the ROC curve for two classes.
func KNN(X [][]float64, y []int, K int, Q [][]float64, k int) ([]int, []float64) {
	pred := make([]int, len(Q))
	frac := make([]float64, len(Q))
	for i, x := range Q {
		nb := Neighbours(X, x, k)
		votes := make([]int, K)
		for _, j := range nb {
			votes[y[j]]++
		}
		best := 0
		for c := range votes {
			if votes[c] > votes[best] {
				best = c
			}
		}
		for _, j := range nb { // the nearest point whose class has the most votes
			if votes[y[j]] == votes[best] {
				best = y[j]
				break
			}
		}
		pred[i] = best
		if K == 2 {
			frac[i] = float64(votes[1]) / float64(k)
		}
	}
	return pred, frac
}
