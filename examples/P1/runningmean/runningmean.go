// Package runningmean compares the running means of Cauchy and normal samples,
// an example of P1 Chapter 4.
//
// The standard normal law has the mean 0, and the running mean of its samples
// settles near 0. The standard Cauchy law has no mean: the running mean of its
// samples keeps jumping, because a rare huge sample moves it again and again.
package runningmean

import (
	"math"
	"math/rand/v2"
)

// Cauchy returns a sample of the standard Cauchy law, tan(pi (U - 1/2)) for a
// uniform U in [0, 1).
func Cauchy(rng *rand.Rand) float64 {
	return math.Tan(math.Pi * (rng.Float64() - 0.5))
}

// Normal returns a sample of the standard normal law.
func Normal(rng *rand.Rand) float64 {
	return rng.NormFloat64()
}

// Means draws n samples with draw and returns the running means
// m[k-1] = (x_1 + ... + x_k) / k for k = 1, ..., n.
func Means(rng *rand.Rand, n int, draw func(*rand.Rand) float64) []float64 {
	m := make([]float64, n)
	// region means
	s := 0.0
	for k := 1; k <= n; k++ {
		s += draw(rng)          // the sum of the first k samples
		m[k-1] = s / float64(k) // their mean
	}
	// endregion
	return m
}

// FarFraction runs r independent runs of n samples each and returns the
// fraction of runs whose final mean lies outside [-1, 1].
func FarFraction(rng *rand.Rand, r, n int, draw func(*rand.Rand) float64) float64 {
	far := 0
	for i := 0; i < r; i++ {
		m := Means(rng, n, draw)
		if math.Abs(m[n-1]) > 1 {
			far++
		}
	}
	return float64(far) / float64(r)
}
