// Package ecdf holds the empirical distribution function of a sample and its
// distance to a true distribution function, an example of P1 Chapter 3.
package ecdf

import (
	"math"
	"math/rand/v2"
	"slices"
	"sort"
)

// ECDF is the empirical distribution function of a sample: at x it gives the
// fraction of the sample points that are at most x.
type ECDF struct {
	xs []float64 // the sample, sorted
}

// New returns the empirical distribution function of a sample. It copies the
// sample, so the caller may change its slice afterwards.
func New(sample []float64) *ECDF {
	xs := slices.Clone(sample)
	slices.Sort(xs)
	return &ECDF{xs: xs}
}

// At returns F_n(x), the fraction of the sample points that are at most x.
func (e *ECDF) At(x float64) float64 {
	// the number of points <= x is the first index with a point > x
	k := sort.Search(len(e.xs), func(i int) bool { return e.xs[i] > x })
	return float64(k) / float64(len(e.xs))
}

// Distance returns the largest distance sup_x |F_n(x) - F(x)| between the
// empirical distribution function of a sample and a continuous distribution
// function F. The supremum is reached next to a sample point, so it is enough
// to look at each point from the left and from the right.
func Distance(sample []float64, F func(float64) float64) float64 {
	xs := slices.Clone(sample)
	slices.Sort(xs)
	n := float64(len(xs))
	d := 0.0
	// region distance
	for i, x := range xs {
		fx := F(x)
		above := float64(i+1)/n - fx // F_n jumps up to (i+1)/n at x
		below := fx - float64(i)/n   // just left of x, F_n is i/n
		d = max(d, above, below)
	}
	// endregion
	return d
}

// Quantile draws n points with the distribution function F by the quantile
// transform: X = Finv(U) with U uniform in (0, 1).
func Quantile(rng *rand.Rand, n int, Finv func(float64) float64) []float64 {
	out := make([]float64, n)
	// region quantile
	for i := range out {
		u := rng.Float64()
		for u == 0 { // Float64 lies in [0, 1); the quantile function needs (0, 1)
			u = rng.Float64()
		}
		out[i] = Finv(u)
	}
	// endregion
	return out
}

// ExpCDF is the distribution function 1 - e^{-x} of a waiting time with rate 1.
func ExpCDF(x float64) float64 {
	if x <= 0 {
		return 0
	}
	return 1 - math.Exp(-x)
}

// ExpQuantile is the quantile function -ln(1 - u) of the same waiting time.
func ExpQuantile(u float64) float64 {
	return -math.Log(1 - u)
}
