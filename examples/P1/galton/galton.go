// Package galton simulates the Galton board and measures how close the
// distribution of a standardized sum is to the normal law, an example of P1
// Chapter 11.
//
// A ball that falls through n rows of pins goes right at each pin with
// probability 1/2, so its bin is a binomial variable with the parameters n and
// 1/2. By the theorem of de Moivre and Laplace, the heights of the bins follow
// the normal curve when n is large. The central limit theorem says the same for
// the standardized sum of any independent copies of a variable with a finite
// variance.
package galton

import (
	"math"
	"math/rand/v2"
	"slices"
)

// Board drops balls through rows of pins and returns the counts of the bins:
// counts[k] is the number of balls that went right k times, for k = 0, ..., rows.
func Board(rng *rand.Rand, rows, balls int) []int {
	// region board
	counts := make([]int, rows+1)
	for b := 0; b < balls; b++ {
		k := 0 // the number of steps to the right
		for r := 0; r < rows; r++ {
			if rng.IntN(2) == 1 {
				k++
			}
		}
		counts[k]++
	}
	return counts
	// endregion
}

// BinomialPMF returns the probabilities P(S = k), k = 0, ..., n, of the
// binomial law with the parameters n and p, by the ratio of consecutive terms.
func BinomialPMF(n int, p float64) []float64 {
	q := 1 - p
	pmf := make([]float64, n+1)
	pmf[0] = math.Pow(q, float64(n))
	for k := 1; k <= n; k++ {
		pmf[k] = pmf[k-1] * float64(n-k+1) / float64(k) * p / q
	}
	return pmf
}

// Phi is the distribution function of the standard normal law.
func Phi(x float64) float64 {
	return 0.5 * math.Erfc(-x/math.Sqrt2)
}

// StandardizedSums returns reps independent samples of
// (X_1 + ... + X_n - n mu) / (sigma sqrt(n)), where the X_i come from draw and
// have the mean mu and the standard deviation sigma.
func StandardizedSums(rng *rand.Rand, n, reps int, draw func(*rand.Rand) float64, mu, sigma float64) []float64 {
	// region standardize
	z := make([]float64, reps)
	scale := sigma * math.Sqrt(float64(n))
	for j := range z {
		s := 0.0
		for i := 0; i < n; i++ {
			s += draw(rng)
		}
		z[j] = (s - float64(n)*mu) / scale
	}
	return z
	// endregion
}

// SupDistance returns the largest distance between the empirical distribution
// function of the samples and the distribution function F. The samples are
// not changed.
func SupDistance(samples []float64, F func(float64) float64) float64 {
	// region sup
	xs := slices.Clone(samples)
	slices.Sort(xs)
	m := float64(len(xs))
	d := 0.0
	for i, x := range xs {
		// The empirical function jumps at x from i/m (or less, at ties) to (i+1)/m.
		d = max(d, float64(i+1)/m-F(x), F(x)-float64(i)/m)
	}
	return d
	// endregion
}

// Coverage runs the experiment "draw n samples and form the interval
// mean +- 1.96 s / sqrt(n)" runs times, where s is the sample standard
// deviation, and returns the fraction of the intervals that contain mu.
func Coverage(rng *rand.Rand, runs, n int, draw func(*rand.Rand) float64, mu float64) float64 {
	// region interval
	hits := 0
	for r := 0; r < runs; r++ {
		sum, sumsq := 0.0, 0.0
		for i := 0; i < n; i++ {
			x := draw(rng)
			sum += x
			sumsq += x * x
		}
		mean := sum / float64(n)
		s := math.Sqrt((sumsq - float64(n)*mean*mean) / float64(n-1))
		if math.Abs(mean-mu) <= 1.96*s/math.Sqrt(float64(n)) {
			hits++
		}
	}
	return float64(hits) / float64(runs)
	// endregion
}
