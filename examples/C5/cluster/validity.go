package cluster

import "math"

// count returns the number of clusters of a partition, one more than its largest label.
func count(lab []int) int {
	k := 0
	for _, l := range lab {
		k = max(k, l+1)
	}
	return k
}

// Silhouette returns the silhouette s(i) of each point of X in the partition lab. A point alone in its cluster has
// s(i) = 0.
func Silhouette(X [][]float64, lab []int) []float64 {
	// region kmc-silhouette
	n, k := len(X), count(lab)
	s := make([]float64, n)
	for i := range n {
		sum := make([]float64, k) // the sum of the distances from point i to each cluster
		cnt := make([]int, k)
		for j := range n {
			sum[lab[j]] += math.Sqrt(SqDist(X[i], X[j]))
			cnt[lab[j]]++
		}
		own := lab[i]
		if cnt[own] == 1 {
			continue
		}
		a, b := sum[own]/float64(cnt[own]-1), math.Inf(1)
		for c := range k {
			if c != own && cnt[c] > 0 {
				b = math.Min(b, sum[c]/float64(cnt[c]))
			}
		}
		s[i] = (b - a) / math.Max(a, b)
	}
	// endregion
	return s
}

// ARI returns the adjusted Rand index of the partitions u and v of the same points. When both partitions have one
// cluster, or both have only singletons, the index is 0/0 and ARI returns 1.
func ARI(u, v []int) float64 {
	// region kmc-ari
	n, ku, kv := len(u), count(u), count(v)
	T := make([][]float64, ku) // the contingency table
	for a := range T {
		T[a] = make([]float64, kv)
	}
	for i := range n {
		T[u[i]][v[i]]++
	}
	pairs := func(x float64) float64 { return x * (x - 1) / 2 }
	index, rows, cols := 0.0, 0.0, 0.0
	for a := range ku {
		r := 0.0
		for b := range kv {
			index += pairs(T[a][b])
			r += T[a][b]
		}
		rows += pairs(r)
	}
	for b := range kv {
		c := 0.0
		for a := range ku {
			c += T[a][b]
		}
		cols += pairs(c)
	}
	expected := rows * cols / pairs(float64(n))
	if top := (rows+cols)/2 - expected; top != 0 {
		return (index - expected) / top
	}
	// endregion
	return 1
}

// Misplaced returns the least number of points whose cluster does not match their class, over the matchings of
// the clusters to the classes.
func Misplaced(lab, truth []int) int {
	k := max(count(lab), count(truth))
	perm := make([]int, k)
	used := make([]bool, k)
	best := len(lab)
	var try func(j int)
	try = func(j int) {
		if j == k {
			bad := 0
			for i, l := range lab {
				if perm[l] != truth[i] {
					bad++
				}
			}
			best = min(best, bad)
			return
		}
		for c := range k {
			if !used[c] {
				used[c], perm[j] = true, c
				try(j + 1)
				used[c] = false
			}
		}
	}
	try(0)
	return best
}

// Gap returns log W_k, the gap Gap(k) and its standard error s_k for k = 1, ..., kmax, after Tibshirani, Walther
// and Hastie. W_k is the least within-cluster sum of squares of runs runs of k-means++, and the B reference sets
// are uniform in the bounding box of X.
func Gap(r *Rng, X [][]float64, kmax, B, runs int) (logw, gap, se []float64) {
	n, p := len(X), len(X[0])
	lo := append([]float64(nil), X[0]...)
	hi := append([]float64(nil), X[0]...)
	for _, x := range X {
		for l := range x {
			lo[l], hi[l] = math.Min(lo[l], x[l]), math.Max(hi[l], x[l])
		}
	}
	for k := 1; k <= kmax; k++ {
		_, _, w := KMeans(r, X, k, runs, true)
		logw = append(logw, math.Log(w))
	}
	ref := make([][]float64, B)
	for b := range B {
		R := make([][]float64, n)
		for i := range R {
			R[i] = make([]float64, p)
			for l := range p {
				R[i][l] = lo[l] + (hi[l]-lo[l])*r.Float()
			}
		}
		for k := 1; k <= kmax; k++ {
			_, _, w := KMeans(r, R, k, runs, true)
			ref[b] = append(ref[b], math.Log(w))
		}
	}
	for k := range kmax {
		mean := 0.0
		for b := range B {
			mean += ref[b][k]
		}
		mean /= float64(B)
		v := 0.0
		for b := range B {
			v += (ref[b][k] - mean) * (ref[b][k] - mean)
		}
		gap = append(gap, mean-logw[k])
		se = append(se, math.Sqrt(v/float64(B))*math.Sqrt(1+1/float64(B)))
	}
	return logw, gap, se
}

// ChooseGap returns the least k with Gap(k) >= Gap(k+1) - s_{k+1}, or kmax when there is none.
func ChooseGap(gap, se []float64) int {
	for k := 0; k+1 < len(gap); k++ {
		if gap[k] >= gap[k+1]-se[k+1] {
			return k + 1
		}
	}
	return len(gap)
}
