package spectral

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C5/cluster"
)

// Embed returns the spectral embedding of Algorithm alg:spc-njw: row i of the n-by-k matrix U of eigenvectors,
// scaled to unit length. A zero row stays zero.
func Embed(U [][]float64, k int) [][]float64 {
	T := make([][]float64, len(U))
	for i := range U {
		T[i] = append([]float64(nil), U[i][:k]...)
		if r := norm(T[i]); r > 0 {
			scale(T[i], 1/r)
		}
	}
	return T
}

// NJW clusters the vertices of g into k groups: it takes the k smallest eigenvectors of L_sym, scales the rows
// to unit length, and runs k-means with k-means++ seeding and the given number of runs on the rows. U may hold
// eigenvectors computed in advance; when it is nil, NJW finds them with the dense solver Smallest.
func NJW(r *cluster.Rng, g *Graph, U [][]float64, k, runs int) ([]int, [][]float64) {
	// region spc-njw
	if U == nil {
		_, U = Smallest(SymLaplacian(g)) // eigenvectors of L_sym, smallest eigenvalue first
	}
	T := Embed(U, k)                                 // the first k entries of each row, scaled to length 1
	lab, _, _ := cluster.KMeans(r, T, k, runs, true) // k-means++ seeding, best of the runs
	// endregion
	return lab, T
}

// Misplaced returns the least number of points whose label differs from the truth, over all ways to match the
// clusters to distinct classes, by dynamic programming over the sets of classes already used. Unmatched
// clusters count as misplaced. It suits up to about 20 classes.
func Misplaced(lab, truth []int) int {
	kc, kt := 0, 0
	for i := range lab {
		kc = max(kc, lab[i]+1)
		kt = max(kt, truth[i]+1)
	}
	C := make([][]int, kc)
	for c := range C {
		C[c] = make([]int, kt)
	}
	for i := range lab {
		C[lab[i]][truth[i]]++
	}
	best := make([]int, 1<<kt)
	for m := 1; m < len(best); m++ {
		best[m] = math.MinInt / 2
	}
	for c := 0; c < kc; c++ {
		next := append([]int(nil), best...)
		for m := range best {
			if best[m] < 0 {
				continue
			}
			for t := 0; t < kt; t++ {
				if m>>t&1 == 0 {
					next[m|1<<t] = max(next[m|1<<t], best[m]+C[c][t])
				}
			}
		}
		best = next
	}
	top := 0
	for _, b := range best {
		top = max(top, b)
	}
	return len(lab) - top
}

// Contingency returns the table whose entry (c, t) counts the points in cluster c of class t.
func Contingency(lab, truth []int, kc, kt int) [][]int {
	C := make([][]int, kc)
	for c := range C {
		C[c] = make([]int, kt)
	}
	for i := range lab {
		C[lab[i]][truth[i]]++
	}
	return C
}
