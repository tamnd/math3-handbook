package cluster

import "math"

// SqDist returns the squared Euclidean distance of x and y.
func SqDist(x, y []float64) float64 {
	s := 0.0
	for l := range x {
		s += (x[l] - y[l]) * (x[l] - y[l])
	}
	return s
}

// Assign returns the label of the nearest centre of each point, the smallest index on a tie. When old is not nil, a
// point keeps its old label if that centre is as near as the nearest one.
func Assign(X, M [][]float64, old []int) []int {
	lab := make([]int, len(X))
	for i, x := range X {
		best, bd := 0, math.Inf(1)
		for j, m := range M {
			if d := SqDist(x, m); d < bd {
				best, bd = j, d
			}
		}
		if old != nil && SqDist(x, M[old[i]]) <= bd {
			best = old[i]
		}
		lab[i] = best
	}
	return lab
}

// Means returns the mean of each cluster. An empty cluster keeps its centre from M.
func Means(X [][]float64, lab []int, M [][]float64) [][]float64 {
	k, p := len(M), len(X[0])
	sum := make([][]float64, k)
	cnt := make([]int, k)
	for j := range sum {
		sum[j] = make([]float64, p)
	}
	for i, x := range X {
		cnt[lab[i]]++
		for l := range x {
			sum[lab[i]][l] += x[l]
		}
	}
	out := make([][]float64, k)
	for j := range out {
		out[j] = make([]float64, p)
		if cnt[j] == 0 {
			copy(out[j], M[j])
			continue
		}
		for l := range out[j] {
			out[j][l] = sum[j][l] / float64(cnt[j])
		}
	}
	return out
}

// WCSS returns the within-cluster sum of squares of the partition lab about the centres M.
func WCSS(X [][]float64, lab []int, M [][]float64) float64 {
	s := 0.0
	for i, x := range X {
		s += SqDist(x, M[lab[i]])
	}
	return s
}

// Lloyd runs Lloyd's algorithm from the centres M0 for at most iters steps. It returns the labels, the centres, the
// objective after each update of the centres and the number of steps.
func Lloyd(X, M0 [][]float64, iters int) (lab []int, M [][]float64, trace []float64, steps int) {
	// region kmc-lloyd
	M = M0
	lab = Assign(X, M, nil)
	for t := 1; t <= iters; t++ {
		M = Means(X, lab, M) // the update step
		trace = append(trace, WCSS(X, lab, M))
		next := Assign(X, M, lab) // the assignment step, which keeps a label on a tie
		same := true
		for i := range lab {
			if next[i] != lab[i] {
				same = false
			}
		}
		if same {
			return lab, M, trace, t
		}
		lab = next
	}
	// endregion
	return lab, M, trace, iters
}

// SeedRandom returns k distinct points of X chosen uniformly.
func SeedRandom(r *Rng, X [][]float64, k int) [][]float64 {
	var idx []int
	for len(idx) < k {
		i := r.Intn(len(X))
		dup := false
		for _, j := range idx {
			dup = dup || i == j
		}
		if !dup {
			idx = append(idx, i)
		}
	}
	M := make([][]float64, k)
	for j, i := range idx {
		M[j] = append([]float64(nil), X[i]...)
	}
	return M
}

// SeedPlusPlus returns k centres by k-means++: the first is a uniform point, and each next one is a point chosen
// with probability proportional to D(x)^2, its squared distance to the nearest centre chosen so far.
func SeedPlusPlus(r *Rng, X [][]float64, k int) [][]float64 {
	// region kmc-plusplus
	n := len(X)
	M := [][]float64{append([]float64(nil), X[r.Intn(n)]...)}
	d2 := make([]float64, n)
	for i, x := range X {
		d2[i] = SqDist(x, M[0])
	}
	cum := make([]float64, n)
	for len(M) < k {
		total := 0.0
		for i := range d2 {
			total += d2[i]
			cum[i] = total
		}
		u, c := r.Float()*total, 0
		for c < n-1 && cum[c] <= u { // the first point with cum[c] > u
			c++
		}
		M = append(M, append([]float64(nil), X[c]...))
		for i, x := range X {
			d2[i] = math.Min(d2[i], SqDist(x, X[c]))
		}
	}
	// endregion
	return M
}

// KMeans returns the best of runs runs of Lloyd's algorithm, each from k-means++ seeds or from random seeds: the
// labels, the centres and the within-cluster sum of squares.
func KMeans(r *Rng, X [][]float64, k, runs int, plusplus bool) ([]int, [][]float64, float64) {
	var bl []int
	var bm [][]float64
	bw := math.Inf(1)
	for range runs {
		var M0 [][]float64
		if plusplus {
			M0 = SeedPlusPlus(r, X, k)
		} else {
			M0 = SeedRandom(r, X, k)
		}
		lab, M, trace, _ := Lloyd(X, M0, 1000)
		if w := trace[len(trace)-1]; w < bw {
			bl, bm, bw = lab, M, w
		}
	}
	return bl, bm, bw
}
