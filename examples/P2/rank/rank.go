// Package rank computes rank and permutation tests, an example of P2
// Chapter 8 (rank and permutation tests).
//
// Ranks gives midranks. The sign test, the Wilcoxon signed-rank test and the
// rank-sum test come with their exact null laws, computed by dynamic
// programming, and with normal approximations from the package dist. The
// package also has the Hodges-Lehmann estimator, Spearman's and Kendall's
// rank correlations, the Kruskal-Wallis statistic, a Monte Carlo permutation
// test with a generator that the caller seeds, and the Kolmogorov-Smirnov
// statistics with Kolmogorov's limit law.
package rank

import (
	"math"
	"slices"
	"sort"

	"github.com/tamnd/math3-handbook/examples/P2/dist"
)

// Ranks returns the ranks of x in increasing order, from 1 to len(x). Tied
// values get the mean of the ranks they occupy (midranks).
func Ranks(x []float64) []float64 {
	// region ranks
	n := len(x)
	idx := make([]int, n)
	for i := range idx {
		idx[i] = i
	}
	sort.SliceStable(idx, func(a, b int) bool { return x[idx[a]] < x[idx[b]] })
	r := make([]float64, n)
	for i := 0; i < n; {
		j := i
		for j+1 < n && x[idx[j+1]] == x[idx[i]] {
			j++
		}
		mid := float64(i+j)/2 + 1 // positions i..j hold ranks i+1..j+1
		for k := i; k <= j; k++ {
			r[idx[k]] = mid
		}
		i = j + 1
	}
	return r
	// endregion
}

// binomCDF returns P(K <= k) for K binomial with n trials and p = 1/2.
func binomCDF(k, n int) float64 {
	s, c := 0.0, 1.0
	for i := 0; i <= k && i <= n; i++ {
		s += c
		c = c * float64(n-i) / float64(i+1)
	}
	return s / math.Pow(2, float64(n))
}

// SignTest returns the number of values above m0, the number of values that
// differ from m0, and the exact two-sided p-value of the sign test of the
// median m0.
func SignTest(x []float64, m0 float64) (pos, n int, p float64) {
	for _, v := range x {
		if v > m0 {
			pos++
		}
		if v != m0 {
			n++
		}
	}
	p = 2 * binomCDF(min(pos, n-pos), n)
	return pos, n, min(p, 1)
}

// SignedRank returns the Wilcoxon signed-rank statistic W+, the sum of the
// ranks of |x_i| over the positive x_i. Zeros are dropped and ties get
// midranks.
func SignedRank(x []float64) float64 {
	var abs []float64
	var pos []bool
	for _, v := range x {
		if v != 0 {
			abs = append(abs, math.Abs(v))
			pos = append(pos, v > 0)
		}
	}
	w := 0.0
	for i, r := range Ranks(abs) {
		if pos[i] {
			w += r
		}
	}
	return w
}

// SignedRankNull returns the exact null law of W+ for n values with no ties
// and no zeros: p[w] = P(W+ = w) for w = 0, ..., n(n+1)/2.
func SignedRankNull(n int) []float64 {
	// region signed-rank-null
	c := make([]float64, n*(n+1)/2+1) // c[w] = number of sign patterns with W+ = w
	c[0] = 1
	for k := 1; k <= n; k++ { // give rank k a sign
		for w := k * (k + 1) / 2; w >= k; w-- {
			c[w] += c[w-k] // rank k positive adds k to W+
		}
	}
	scale := math.Pow(2, -float64(n))
	for w := range c {
		c[w] *= scale
	}
	return c
	// endregion
}

// SignedRankZ returns the normal approximation to P(W+ <= w) for n values,
// with the continuity correction.
func SignedRankZ(w float64, n int) float64 {
	nf := float64(n)
	mean := nf * (nf + 1) / 4
	sd := math.Sqrt(nf * (nf + 1) * (2*nf + 1) / 24)
	return dist.NormalCDF((w + 0.5 - mean) / sd)
}

// RankSum returns the sum W of the ranks of the y values in the pooled
// sample of x and y.
func RankSum(x, y []float64) float64 {
	r := Ranks(slices.Concat(x, y))
	w := 0.0
	for _, v := range r[len(x):] {
		w += v
	}
	return w
}

// MannWhitneyU returns the number of pairs (x_i, y_j) with x_i < y_j, where
// a tie counts one half.
func MannWhitneyU(x, y []float64) float64 {
	u := 0.0
	for _, a := range x {
		for _, b := range y {
			switch {
			case a < b:
				u++
			case a == b:
				u += 0.5
			}
		}
	}
	return u
}

// RankSumNull returns the exact null law of U for samples of sizes m and n
// with no ties: p[u] = P(U = u) for u = 0, ..., mn. The rank sum of the y
// sample is W = U + n(n+1)/2.
func RankSumNull(m, n int) []float64 {
	// region rank-sum-null
	// c[i][j][u] counts the orders of i x's and j y's with u pairs x < y.
	// The largest value is a y, which beats all i x's, or an x, which beats none.
	c := make([][][]float64, m+1)
	for i := range c {
		c[i] = make([][]float64, n+1)
		for j := range c[i] {
			c[i][j] = make([]float64, i*j+1)
			if i == 0 || j == 0 {
				c[i][j][0] = 1
				continue
			}
			for u := range c[i][j] {
				if u >= i {
					c[i][j][u] += c[i][j-1][u-i]
				}
				if u < len(c[i-1][j]) {
					c[i][j][u] += c[i-1][j][u]
				}
			}
		}
	}
	total := 0.0
	for _, v := range c[m][n] {
		total += v
	}
	p := c[m][n]
	for u := range p {
		p[u] /= total
	}
	return p
	// endregion
}

// RankSumZ returns the normal approximation to P(W <= w) for the rank sum W
// of the n values of y among N = m + n, with the continuity correction.
func RankSumZ(w float64, m, n int) float64 {
	mf, nf := float64(m), float64(n)
	mean := nf * (mf + nf + 1) / 2
	sd := math.Sqrt(mf * nf * (mf + nf + 1) / 12)
	return dist.NormalCDF((w + 0.5 - mean) / sd)
}

// median returns the median of x, which it sorts.
func median(x []float64) float64 {
	slices.Sort(x)
	n := len(x)
	if n%2 == 1 {
		return x[n/2]
	}
	return (x[n/2-1] + x[n/2]) / 2
}

// HodgesLehmann returns the median of the Walsh averages (x_i + x_j)/2 for
// i <= j.
func HodgesLehmann(x []float64) float64 {
	var w []float64
	for i := range x {
		for j := i; j < len(x); j++ {
			w = append(w, (x[i]+x[j])/2)
		}
	}
	return median(w)
}

// pearson returns the correlation of x and y.
func pearson(x, y []float64) float64 {
	n := float64(len(x))
	var mx, my float64
	for i := range x {
		mx += x[i] / n
		my += y[i] / n
	}
	var sxy, sxx, syy float64
	for i := range x {
		sxy += (x[i] - mx) * (y[i] - my)
		sxx += (x[i] - mx) * (x[i] - mx)
		syy += (y[i] - my) * (y[i] - my)
	}
	return sxy / math.Sqrt(sxx*syy)
}

// Spearman returns Spearman's rank correlation, the correlation of the ranks.
func Spearman(x, y []float64) float64 { return pearson(Ranks(x), Ranks(y)) }

// KendallTau returns Kendall's tau for pairs with no ties: the concordant
// pairs minus the discordant pairs, over n(n-1)/2.
func KendallTau(x, y []float64) float64 {
	s, n := 0.0, len(x)
	for i := range n {
		for j := i + 1; j < n; j++ {
			d := (x[i] - x[j]) * (y[i] - y[j])
			if d > 0 {
				s++
			} else if d < 0 {
				s--
			}
		}
	}
	return s / float64(n*(n-1)/2)
}

// KruskalWallis returns the Kruskal-Wallis statistic
// H = 12/(N(N+1)) sum n_i (Rbar_i - (N+1)/2)^2, with midranks and no
// correction for ties.
func KruskalWallis(groups [][]float64) float64 {
	r := Ranks(slices.Concat(groups...))
	N := float64(len(r))
	h, k := 0.0, 0
	for _, g := range groups {
		s := 0.0
		for range g {
			s += r[k]
			k++
		}
		ni := float64(len(g))
		d := s/ni - (N+1)/2
		h += ni * d * d
	}
	return 12 / (N * (N + 1)) * h
}
