// Package paths simulates Brownian and Poisson paths on a grid and adds up
// the squared and the absolute increments along partitions of the grid. It
// also gives the mean of 1/|B_t| for a Brownian motion in R^3 in closed form.
package paths

import (
	"math"
	"math/rand/v2"
)

// Brownian returns a Brownian path at the times kT/n for k = 0, ..., n. The
// steps are independent with the law N(0, T/n).
func Brownian(rng *rand.Rand, n int, T float64) []float64 {
	sd := math.Sqrt(T / float64(n))
	b := make([]float64, n+1)
	for k := 1; k <= n; k++ {
		b[k] = b[k-1] + sd*rng.NormFloat64()
	}
	return b
}

// region sums

// Sums takes a path on a grid and the partition that keeps every step-th
// point of the grid. It returns the sum of the squared increments and the sum
// of the absolute increments along that partition.
func Sums(x []float64, step int) (square, absolute float64) {
	for k := step; k < len(x); k += step {
		d := x[k] - x[k-step]
		square += d * d
		absolute += math.Abs(d)
	}
	return square, absolute
}

// endregion

// MeanAbsolute returns sqrt(2n/pi), the mean of the sum of the absolute
// increments of a Brownian path on [0, 1] along n equal pieces.
func MeanAbsolute(n int) float64 { return math.Sqrt(2 * float64(n) / math.Pi) }

// Poisson returns the jump times in [0, T] of a Poisson process with the
// rate lambda, in increasing order. The gaps are exponential with the mean
// 1/lambda.
func Poisson(rng *rand.Rand, lambda, T float64) []float64 {
	var jumps []float64
	for t := rng.ExpFloat64() / lambda; t <= T; t += rng.ExpFloat64() / lambda {
		jumps = append(jumps, t)
	}
	return jumps
}

// Compensated returns M_t = N_t - lambda t at the times kT/n for
// k = 0, ..., n, where N counts the given jump times.
func Compensated(jumps []float64, lambda, T float64, n int) []float64 {
	m := make([]float64, n+1)
	j := 0
	for k := 0; k <= n; k++ {
		t := T * float64(k) / float64(n)
		for j < len(jumps) && jumps[j] <= t {
			j++
		}
		m[k] = float64(j) - lambda*t
	}
	return m
}

// region strict

// Phi is the standard normal distribution function.
func Phi(x float64) float64 { return 0.5 * math.Erfc(-x/math.Sqrt2) }

// InverseNormMean returns the mean of 1/|B_t| for a Brownian motion in R^3
// that starts at the distance r from 0, which is (2 Phi(r/sqrt(t)) - 1)/r.
func InverseNormMean(t, r float64) float64 {
	return (2*Phi(r/math.Sqrt(t)) - 1) / r
}

// endregion

// InverseNorm returns one sample of 1/|B_t| for a Brownian motion in R^3
// that starts at the point (1, 0, 0).
func InverseNorm(rng *rand.Rand, t float64) float64 {
	sd := math.Sqrt(t)
	x := 1 + sd*rng.NormFloat64()
	y := sd * rng.NormFloat64()
	z := sd * rng.NormFloat64()
	return 1 / math.Sqrt(x*x+y*y+z*z)
}
