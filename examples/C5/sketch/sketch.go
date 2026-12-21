// Package sketch has the programs of Chapter 10 of C5: the row bound of the Johnson-Lindenstrauss lemma, Gaussian
// and sign projections, the distortion over all pairs of points, the tail of the chi-squared mean, sketched least
// squares, the recall of the nearest neighbours after a projection and the randomized range finder. It reads the
// bitmaps and the red wines of examples/C5/data with the loader of examples/C5/dataset.
//
// Random numbers come from the generator SplitMix64 of examples/C5/cluster, which figs/C5/_jll.py implements bit
// for bit, so that the Go tests and the figure programs draw the same matrices. Points are rows of a [][]float64.
package sketch

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C5/cluster"
)

// Gap returns eps^2/2 - eps^3/3, the rate in the tail bound of the chi-squared mean.
func Gap(eps float64) float64 { return eps*eps/2 - eps*eps*eps/3 }

// Bound returns 4 ln n / (eps^2/2 - eps^3/3), the number of rows that the Johnson-Lindenstrauss lemma asks for
// n points and the distortion eps.
func Bound(n int, eps float64) float64 { return 4 * math.Log(float64(n)) / Gap(eps) }

// MinRows returns the smallest whole number at least Bound(n, eps).
func MinRows(n int, eps float64) int { return int(math.Ceil(Bound(n, eps))) }

// EpsFor returns the eps in (0, 1] with Bound(n, eps) = k, by bisection. It returns NaN when k < Bound(n, 1), as
// the lemma then gives no eps below 1.
func EpsFor(n, k int) float64 {
	if float64(k) < Bound(n, 1) {
		return math.NaN()
	}
	lo, hi := 0.0, 1.0
	for range 200 {
		mid := (lo + hi) / 2
		if Bound(n, mid) > float64(k) {
			lo = mid
		} else {
			hi = mid
		}
	}
	return hi
}

// TailBound returns 2 exp(-k (eps^2/2 - eps^3/3) / 2), the bound on P(|Q/k - 1| >= eps) for Q chi-squared with k
// degrees of freedom.
func TailBound(k int, eps float64) float64 { return 2 * math.Exp(-float64(k)*Gap(eps)/2) }

// ChiTail returns the exact P(Q >= k(1+eps)) + P(Q <= k(1-eps)) for Q chi-squared with an even number k of degrees
// of freedom. It uses P(Q > x) = exp(-x/2) times the sum of (x/2)^j / j! over j < k/2, and the rest of the
// Poisson series for the lower tail, so that no small number comes from a difference.
func ChiTail(k int, eps float64) float64 {
	return chiUpper(k, float64(k)*(1+eps)) + chiLower(k, float64(k)*(1-eps))
}

func chiUpper(k int, x float64) float64 {
	h := x / 2
	t, s := math.Exp(-h), 0.0
	for j := 0; j < k/2; j++ {
		if j > 0 {
			t *= h / float64(j)
		}
		s += t
	}
	return s
}

func chiLower(k int, x float64) float64 {
	h := x / 2
	t := math.Exp(-h)
	for j := 1; j <= k/2; j++ {
		t *= h / float64(j)
	}
	s := 0.0
	for j := k / 2; t > 1e-300 && (s == 0 || t > 1e-18*s); j++ {
		s += t
		t *= h / float64(j+1)
	}
	return s
}

// region jll-gaussian
// Gaussian returns a k by d matrix of independent standard normal numbers, drawn row by row.
func Gaussian(r *cluster.Rng, k, d int) [][]float64 {
	G := make([][]float64, k)
	for i := range G {
		G[i] = make([]float64, d)
		for j := range G[i] {
			G[i][j] = r.Normal()
		}
	}
	return G
}

// Project returns the rows of X G^T, the images G x of the points x without the factor 1/sqrt(k).
func Project(X, G [][]float64) [][]float64 {
	Z := make([][]float64, len(X))
	for i, x := range X {
		Z[i] = make([]float64, len(G))
		for r, g := range G {
			s := 0.0
			for j, v := range x {
				s += g[j] * v
			}
			Z[i][r] = s
		}
	}
	return Z
}

// endregion

// region jll-signs
// Signs returns a k by d matrix of independent signs +1 and -1, row by row. Each call to the generator gives 64
// signs, from the highest bit down, and a set bit gives +1.
func Signs(r *cluster.Rng, k, d int) [][]float64 {
	S := make([][]float64, k)
	var w uint64
	left := 0
	for i := range S {
		S[i] = make([]float64, d)
		for j := range S[i] {
			if left == 0 {
				w, left = r.Next(), 64
			}
			left--
			if w>>uint(left)&1 == 1 {
				S[i][j] = 1
			} else {
				S[i][j] = -1
			}
		}
	}
	return S
}

// endregion

// SubspaceRows returns the number of rows that the subspace embedding theorem asks for a subspace of dimension d,
// the distortion eps and the failure probability delta: the smallest whole number at least
// (24/eps^2)(d ln 9 + ln(2/delta)).
func SubspaceRows(d int, eps, delta float64) int {
	return int(math.Ceil(24 / (eps * eps) * (float64(d)*math.Log(9) + math.Log(2/delta))))
}

// CircleNet returns the largest number of equally spaced points on the unit circle whose distances are all at
// least eps, for 0 < eps < 2, starting at the point (1, 0).
func CircleNet(eps float64) [][2]float64 {
	m := int(math.Floor(math.Pi / math.Asin(eps/2)))
	P := make([][2]float64, m)
	for t := range P {
		a := 2 * math.Pi * float64(t) / float64(m)
		P[t] = [2]float64{math.Cos(a), math.Sin(a)}
	}
	return P
}
