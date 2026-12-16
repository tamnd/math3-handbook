// Package estimate measures estimators by simulation, an example of P2
// Chapter 3 (point estimation: bias, variance and consistency).
//
// An estimator is a function of a sample. MonteCarlo draws many samples from
// a sampler with a fixed seed, applies the estimator to each, and reports the
// bias, the variance and the mean squared error with their standard errors.
// The package also has the estimators of the variance and of the maximum of
// a uniform law, and the estimators of the serial-number problem.
package estimate

import (
	"math"
	"math/rand/v2"
	"slices"
)

// A Sampler draws one sample of size n.
type Sampler func(rng *rand.Rand, n int) []float64

// An Estimator maps a sample to an estimate.
type Estimator func(x []float64) float64

// Result holds the Monte Carlo summary of an estimator at one value of the
// parameter: the bias and the mean squared error with their standard
// errors, the variance of the estimates, and their mean.
type Result struct {
	Mean, Bias, BiasSE, Var, MSE, MSESE float64
}

// MonteCarlo applies est to reps samples of size n from sample, and compares
// the estimates with the true value theta.
func MonteCarlo(rng *rand.Rand, sample Sampler, est Estimator, n, reps int, theta float64) Result {
	// region mse
	e := make([]float64, reps)  // the estimates
	sq := make([]float64, reps) // the squared errors
	for k := range reps {
		e[k] = est(sample(rng, n))
		sq[k] = (e[k] - theta) * (e[k] - theta)
	}
	m, v := MeanVar(e)
	mse, vsq := MeanVar(sq)
	r := float64(reps)
	return Result{Mean: m, Bias: m - theta, BiasSE: math.Sqrt(v / r), Var: v,
		MSE: mse, MSESE: math.Sqrt(vsq / r)}
	// endregion
}

// MeanVar gives the mean and the sample variance (divisor n-1) of x, by
// Welford's update, which keeps the rounding error small.
func MeanVar(x []float64) (mean, variance float64) {
	var m2 float64
	for i, xi := range x {
		d := xi - mean
		mean += d / float64(i+1)
		m2 += d * (xi - mean)
	}
	if len(x) > 1 {
		variance = m2 / float64(len(x)-1)
	}
	return mean, variance
}

// Normal gives a sampler of the normal law with mean mu and standard
// deviation sigma.
func Normal(mu, sigma float64) Sampler {
	return func(rng *rand.Rand, n int) []float64 {
		x := make([]float64, n)
		for i := range x {
			x[i] = mu + sigma*rng.NormFloat64()
		}
		return x
	}
}

// Uniform gives a sampler of the uniform law on (0, theta).
func Uniform(theta float64) Sampler {
	return func(rng *rand.Rand, n int) []float64 {
		x := make([]float64, n)
		for i := range x {
			x[i] = theta * rng.Float64()
		}
		return x
	}
}

// Serial gives a sampler of n distinct serial numbers drawn at random,
// without replacement, from 1, ..., N. It needs n <= N.
func Serial(N int) Sampler {
	return func(rng *rand.Rand, n int) []float64 {
		// the first n steps of a Fisher-Yates shuffle of 1, ..., N
		p := make([]int, N)
		for i := range p {
			p[i] = i + 1
		}
		x := make([]float64, n)
		for i := range n {
			j := i + rng.IntN(N-i)
			p[i], p[j] = p[j], p[i]
			x[i] = float64(p[i])
		}
		return x
	}
}

// Mean is the sample mean.
func Mean(x []float64) float64 {
	m, _ := MeanVar(x)
	return m
}

// S2 is the sample variance, with the divisor n-1.
func S2(x []float64) float64 {
	_, v := MeanVar(x)
	return v
}

// VarDivisor gives the variance estimator with the divisor d, the sum of the
// squared deviations from the mean divided by d (d = n-1 gives S2).
func VarDivisor(d func(n int) float64) Estimator {
	return func(x []float64) float64 {
		_, v := MeanVar(x)
		return v * float64(len(x)-1) / d(len(x))
	}
}

// SigmaHat2 is the variance with the divisor n.
var SigmaHat2 = VarDivisor(func(n int) float64 { return float64(n) })

// Median is the sample median: the middle value, or the mean of the two
// middle values when n is even.
func Median(x []float64) float64 {
	y := slices.Clone(x)
	slices.Sort(y)
	n := len(y)
	if n%2 == 1 {
		return y[n/2]
	}
	return (y[n/2-1] + y[n/2]) / 2
}

// Max is the largest value of the sample.
func Max(x []float64) float64 {
	return slices.Max(x)
}

// UniformMax is (n+1)/n times the maximum, the unbiased multiple of the
// maximum for the uniform law on (0, theta).
func UniformMax(x []float64) float64 {
	n := float64(len(x))
	return (n + 1) / n * slices.Max(x)
}

// region serial
// SerialMax is (1 + 1/n) M - 1, with M the largest of n serial numbers drawn
// without replacement from 1, ..., N: an unbiased estimator of N.
func SerialMax(x []float64) float64 {
	n := float64(len(x))
	return (1+1/n)*slices.Max(x) - 1
}

// SerialMean is 2 times the mean minus 1, the method of moments estimator
// of N, which is also unbiased.
func SerialMean(x []float64) float64 {
	return 2*Mean(x) - 1
}

// endregion
