// Package renewal computes the examples of P4 Chapter 7 on renewal theory.
//
// It solves renewal equations on a grid, simulates renewal processes with their ages and residual lives, simulates
// the M/G/1 queue, and computes the renewal probabilities of a law on the whole numbers and the variance in the
// central limit theorem for a two-state chain.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a fixed seed prints the same numbers each
// time.
package renewal

import (
	"math"
	"math/rand/v2"
)

// Law draws one positive random number, such as a lifetime or a service time.
type Law func(rng *rand.Rand) float64

// Gamma is the gamma law with the whole shape k and the rate r, the sum of k exponential times.
func Gamma(k int, r float64) Law {
	return func(rng *rand.Rand) float64 {
		s := 0.0
		for range k {
			s += rng.ExpFloat64()
		}
		return s / r
	}
}

// Uniform is the uniform law on (0, c].
func Uniform(c float64) Law {
	return func(rng *rand.Rand) float64 { return c * (1 - rng.Float64()) }
}

// Constant is the law of the fixed time c.
func Constant(c float64) Law {
	return func(*rand.Rand) float64 { return c }
}

// HalfGamma is the gamma law with the shape 1/2 and the mean 1, the square of a standard normal variable.
func HalfGamma(rng *rand.Rand) float64 {
	z := rng.NormFloat64()
	return z * z
}

// region equation
// Equation solves Z(t) = z(t) + (integral of Z(t-s) f(s) over 0 < s < t) at the times 0, h, ..., nh, where f is the
// density of the gaps.
func Equation(z, f func(float64) float64, h float64, n int) []float64 {
	Z, d := make([]float64, n+1), make([]float64, n+1)
	for j := range d {
		d[j] = f(float64(j) * h)
	}
	Z[0] = z(0)
	for m := 1; m <= n; m++ {
		sum := Z[0] * d[m] / 2
		for j := 1; j < m; j++ {
			sum += Z[m-j] * d[j]
		}
		Z[m] = (z(float64(m)*h) + h*sum) / (1 - h*d[0]/2)
	}
	return Z
}

// endregion

// region simulate
// Simulate returns the renewal times in (0, t], and the age and the residual life at the time t.
func Simulate(rng *rand.Rand, gap Law, t float64) (times []float64, age, residual float64) {
	last := 0.0
	for {
		next := last + gap(rng)
		if next > t {
			return times, t - last, next - t
		}
		times = append(times, next)
		last = next
	}
}

// endregion

// Means returns the means of N_t, of the age and of the residual life at the time t over runs independent paths.
func Means(rng *rand.Rand, gap Law, t float64, runs int) (count, age, residual float64) {
	for range runs {
		n, last := 0, 0.0
		next := gap(rng)
		for next <= t {
			n, last, next = n+1, next, next+gap(rng)
		}
		count += float64(n)
		age += t - last
		residual += next - t
	}
	r := float64(runs)
	return count / r, age / r, residual / r
}

// region mg1
// MG1 returns the mean number L in the system up to the arrival of customer n, and the mean time W in the system of
// the n customers. The arrivals have the rate lambda.
func MG1(rng *rand.Rand, lambda float64, service Law, n int) (L, W float64) {
	arrival, free, area := 0.0, 0.0, 0.0
	var leave []float64 // the departure times of the customers in the system, in order
	for range n {
		next := arrival + rng.ExpFloat64()/lambda
		area += float64(len(leave)) * (next - arrival)
		for len(leave) > 0 && leave[0] <= next {
			area -= next - leave[0]
			leave = leave[1:]
		}
		arrival = next
		free = max(free, arrival) + service(rng) // the server is free again
		leave = append(leave, free)
		W += free - arrival
	}
	return area / arrival, W / float64(n)
}

// endregion

// MeanLength is the mean number in the system of an M/G/1 queue with the arrival rate lambda and a service time with
// the mean m and the second moment m2, by the Pollaczek-Khinchine formula.
func MeanLength(lambda, m, m2 float64) float64 {
	rho := lambda * m
	return rho + lambda*lambda*m2/(2*(1-rho))
}

// Hits returns u[0], ..., u[n], where u[m] is the probability that m is a renewal time for gaps with the whole values
// k = 1, 2, ... and the probabilities p[k].
func Hits(p []float64, n int) []float64 {
	u := make([]float64, n+1)
	u[0] = 1
	for m := 1; m <= n; m++ {
		for k := 1; k <= m && k < len(p); k++ {
			u[m] += p[k] * u[m-k]
		}
	}
	return u
}

// AgeCost is the long-run cost per time when a bulb with a gamma lifetime of shape 2 and rate 1 is replaced at the
// age c or at its failure, whichever is first. A planned replacement costs 1 and a failure costs fail.
func AgeCost(c, fail float64) float64 {
	q := math.Exp(-c)
	alive := (1 + c) * q
	return (alive + fail*(1-alive)) / (2 - (2+c)*q)
}

// ChainVariance is the variance per step in the central limit theorem for the number of visits to 1 of the chain on
// {0, 1} that goes from 0 to 1 with the probability a and from 1 to 0 with the probability b.
func ChainVariance(a, b float64) float64 {
	return a * b / ((a + b) * (a + b)) * (2 - a - b) / (a + b)
}
