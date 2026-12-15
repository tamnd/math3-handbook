// Package condmean estimates a conditional expectation by binning simulated
// pairs, an example of P1 Chapter 8.
//
// The model: a point (X, Z) is uniform in the unit disc, and Y = |Z| is its
// distance to the horizontal axis. Given X = x, the variable Y is uniform on
// [0, sqrt(1 - x^2)], so E[Y | X = x] = sqrt(1 - x^2) / 2. The program cuts
// [-1, 1] into bins, averages the values of Y in each bin, and compares the
// averages with the exact values.
package condmean

import (
	"math"
	"math/rand/v2"
)

// Sample returns one pair (X, Y): a point (X, Z) uniform in the unit disc,
// drawn by rejection from the square [-1, 1]^2, and Y = |Z|.
func Sample(rng *rand.Rand) (x, y float64) {
	for {
		x = 2*rng.Float64() - 1
		z := 2*rng.Float64() - 1
		if x*x+z*z <= 1 {
			return x, math.Abs(z)
		}
	}
}

// Exact returns E[Y | X = x] = sqrt(1 - x^2) / 2 for x in [-1, 1].
func Exact(x float64) float64 {
	return math.Sqrt(1-x*x) / 2
}

// halfDisc returns the integral of sqrt(1 - t^2) from 0 to x.
func halfDisc(x float64) float64 {
	return (x*math.Sqrt(1-x*x) + math.Asin(x)) / 2
}

// BinExact returns E[Y | a <= X < b] for -1 <= a < b <= 1. The pair (X, Y)
// has the density 2/pi on the upper half disc, so
// E[Y; a <= X < b] = (1/pi) * integral of (1 - x^2) over [a, b] and
// P(a <= X < b) = (2/pi) * integral of sqrt(1 - x^2) over [a, b].
func BinExact(a, b float64) float64 {
	num := (b - b*b*b/3) - (a - a*a*a/3)
	den := 2 * (halfDisc(b) - halfDisc(a))
	return num / den
}

// Bin is one bin [Lo, Hi) of the values of X, with the number of samples in
// it and the mean of their values of Y.
type Bin struct {
	Lo, Hi float64
	Count  int
	Mean   float64
}

// Estimate draws n pairs and returns k bins of equal width on [-1, 1], each
// with the mean of the values of Y whose X falls in it.
func Estimate(rng *rand.Rand, n, k int) []Bin {
	// region binning
	sum := make([]float64, k)
	cnt := make([]int, k)
	for i := 0; i < n; i++ {
		x, y := Sample(rng)
		j := int((x + 1) / 2 * float64(k)) // the bin of x
		if j == k {
			j = k - 1 // x = 1 goes to the last bin
		}
		sum[j] += y
		cnt[j]++
	}
	// endregion
	bins := make([]Bin, k)
	for j := range bins {
		lo := -1 + 2*float64(j)/float64(k)
		bins[j] = Bin{Lo: lo, Hi: lo + 2/float64(k), Count: cnt[j]}
		if cnt[j] > 0 {
			bins[j].Mean = sum[j] / float64(cnt[j])
		}
	}
	return bins
}

// Overall returns the mean of all values of Y from the bins: the means of
// the bins weighted by their counts. This is the tower rule for the data.
func Overall(bins []Bin) float64 {
	s, n := 0.0, 0
	for _, b := range bins {
		s += b.Mean * float64(b.Count)
		n += b.Count
	}
	return s / float64(n)
}
