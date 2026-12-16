package rank

import (
	"math"
	"math/rand/v2"
	"slices"
)

// A TwoSample statistic maps two samples to a number. Large values speak
// against the hypothesis.
type TwoSample func(x, y []float64) float64

// AbsDiffMeans returns |mean(x) - mean(y)|.
func AbsDiffMeans(x, y []float64) float64 {
	return math.Abs(mean(x) - mean(y))
}

func mean(x []float64) float64 {
	s := 0.0
	for _, v := range x {
		s += v
	}
	return s / float64(len(x))
}

// PermutationTest returns the Monte Carlo p-value (1 + count)/(1 + B) of
// the two-sample permutation test, where count is the number of B random
// relabelings of the pooled sample whose statistic is at least the observed
// one.
func PermutationTest(rng *rand.Rand, x, y []float64, stat TwoSample, B int) float64 {
	// region monte-carlo
	t := stat(x, y)
	z := slices.Concat(x, y)
	m := len(x)
	count := 0
	for range B {
		rng.Shuffle(len(z), func(i, j int) { z[i], z[j] = z[j], z[i] })
		if stat(z[:m], z[m:]) >= t {
			count++
		}
	}
	return float64(1+count) / float64(1+B)
	// endregion
}

// SignFlipTest returns the exact one-sided p-value of the sign-flip test of
// Fisher: the share of the 2^n sign patterns s with sum s_i |d_i| at least
// sum d_i. It is meant for small n.
func SignFlipTest(d []float64) float64 {
	n := len(d)
	t := 0.0
	for _, v := range d {
		t += v
	}
	count := 0
	for mask := range 1 << n {
		s := 0.0
		for i, v := range d {
			if mask>>i&1 == 1 {
				s += math.Abs(v)
			} else {
				s -= math.Abs(v)
			}
		}
		if s >= t-1e-9 {
			count++
		}
	}
	return float64(count) / float64(int(1)<<n)
}
