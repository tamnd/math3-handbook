package sketch

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C5/cluster"
)

// SqDists returns the matrix of the squared distances between the rows of X.
func SqDists(X [][]float64) [][]float64 {
	n := len(X)
	D := make([][]float64, n)
	for i := range D {
		D[i] = make([]float64, n)
	}
	for i := range n {
		for j := i + 1; j < n; j++ {
			s := sqd(X[i], X[j])
			D[i][j], D[j][i] = s, s
		}
	}
	return D
}

// RandomPairs returns m pairs (i, j) of distinct indices below n. Each pair takes i uniform and then j uniform
// among the other n - 1 indices.
func RandomPairs(r *cluster.Rng, n, m int) [][2]int {
	P := make([][2]int, m)
	for t := range P {
		i := r.Intn(n)
		j := r.Intn(n - 1)
		if j >= i {
			j++
		}
		P[t] = [2]int{i, j}
	}
	return P
}

// Ratios returns scale ||z_i - z_j||^2 / D2[i][j] for the given pairs, with the first k columns of Z.
func Ratios(Z, D2 [][]float64, pairs [][2]int, k int, scale float64) []float64 {
	out := make([]float64, len(pairs))
	for t, p := range pairs {
		out[t] = scale * sqd(Z[p[0]][:k], Z[p[1]][:k]) / D2[p[0]][p[1]]
	}
	return out
}

func sqd(x, y []float64) float64 {
	y = y[:len(x)]
	s := 0.0
	for l, v := range x {
		t := v - y[l]
		s += t * t
	}
	return s
}

// Extremes returns, for each checkpoint ks[c], the smallest and the largest of scale[c] ||z_i - z_j||^2 / D2[i][j]
// over all pairs i < j, where the distance uses the first ks[c] columns of Z. The checkpoints increase, and one pass
// over the columns serves them all.
func Extremes(Z, D2 [][]float64, ks []int, scale []float64) (lo, hi []float64) {
	lo, hi = make([]float64, len(ks)), make([]float64, len(ks))
	for c := range ks {
		lo[c], hi[c] = math.Inf(1), math.Inf(-1)
	}
	n := len(Z)
	for i := range n {
		for j := i + 1; j < n; j++ {
			zi, zj, s, r := Z[i], Z[j], 0.0, 0
			for c, k := range ks {
				for ; r < k; r++ {
					t := zi[r] - zj[r]
					s += t * t
				}
				q := scale[c] * s / D2[i][j]
				lo[c] = math.Min(lo[c], q)
				hi[c] = math.Max(hi[c], q)
			}
		}
	}
	return lo, hi
}

// Centre returns X minus the mean of its rows.
func Centre(X [][]float64) [][]float64 {
	n, d := len(X), len(X[0])
	m := make([]float64, d)
	for _, x := range X {
		for l, v := range x {
			m[l] += v
		}
	}
	for l := range m {
		m[l] /= float64(n)
	}
	C := make([][]float64, n)
	for i, x := range X {
		C[i] = make([]float64, d)
		for l, v := range x {
			C[i][l] = v - m[l]
		}
	}
	return C
}

// Scatter returns X^T X.
func Scatter(X [][]float64) [][]float64 {
	d := len(X[0])
	S := make([][]float64, d)
	for a := range S {
		S[a] = make([]float64, d)
	}
	for _, x := range X {
		for a, u := range x {
			if u == 0 {
				continue
			}
			row := S[a]
			for b := a; b < d; b++ {
				row[b] += u * x[b]
			}
		}
	}
	for a := range d {
		for b := a + 1; b < d; b++ {
			S[b][a] = S[a][b]
		}
	}
	return S
}

// Scores returns the rows of X V^T for the first k rows of V, the coordinates of the rows of X along k unit
// vectors.
func Scores(X, V [][]float64, k int) [][]float64 { return Project(X, V[:k]) }

// region jll-knn-recall
// Recall returns, for each checkpoint ks[c], the mean over the points of the share of the m nearest neighbours in
// the first ks[c] columns of Z that are true neighbours. A point j counts as a true neighbour of i when D2[i][j] is
// at most the m-th smallest true squared distance from i, so ties in D2 do no harm.
func Recall(Z, D2 [][]float64, ks []int, m int) []float64 {
	n := len(Z)
	thr := make([]float64, n)
	for i := range n {
		thr[i] = D2[i][nearest(D2[i], i, m)[m-1]]
	}
	P := make([][]float64, n)
	for i := range P {
		P[i] = make([]float64, n)
	}
	out := make([]float64, len(ks))
	r := 0
	for c, k := range ks {
		for i := range n {
			for j := i + 1; j < n; j++ {
				s := 0.0
				for l := r; l < k; l++ {
					t := Z[i][l] - Z[j][l]
					s += t * t
				}
				P[i][j] += s
				P[j][i] = P[i][j]
			}
		}
		r = k
		hit := 0
		for i := range n {
			for _, j := range nearest(P[i], i, m) {
				if D2[i][j] <= thr[i] {
					hit++
				}
			}
		}
		out[c] = float64(hit) / float64(n*m)
	}
	return out
}

// endregion

// nearest returns the indices of the m smallest entries of row, other than self, in increasing order, with the
// smaller index first on a tie.
func nearest(row []float64, self, m int) []int {
	best := make([]int, 0, m+1)
	for j, v := range row {
		if j == self || (len(best) == m && v >= row[best[m-1]]) {
			continue
		}
		p := len(best)
		for p > 0 && v < row[best[p-1]] {
			p--
		}
		best = append(best, 0)
		copy(best[p+1:], best[p:])
		best[p] = j
		if len(best) > m {
			best = best[:m]
		}
	}
	return best
}
