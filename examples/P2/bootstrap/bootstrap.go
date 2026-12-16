// Package bootstrap resamples data, an example of P2 Chapter 9 (the
// bootstrap).
//
// A statistic is a function of a sample. Resample draws a bootstrap sample,
// n values with replacement from the data, and Replicates applies the
// statistic to B such samples. From the replicates the package computes the
// bootstrap standard error, the percentile interval and the bootstrap-t
// interval. Jackknife gives the leave-one-out estimates of bias and variance,
// and Enumerate lists all the distinct resamples of a small sample with their
// probabilities. All randomness comes from a generator that the caller seeds.
package bootstrap

import (
	"math"
	"math/rand/v2"
	"slices"
)

// A Statistic maps a sample to a number.
type Statistic func(x []float64) float64

// Resample draws a bootstrap sample: len(x) values drawn independently and
// uniformly from x, with replacement.
func Resample(rng *rand.Rand, x []float64) []float64 {
	// region resample
	n := len(x)
	xs := make([]float64, n)
	for i := range xs {
		xs[i] = x[rng.IntN(n)]
	}
	return xs
	// endregion
}

// Replicates gives the values of stat on B bootstrap samples of x.
func Replicates(rng *rand.Rand, x []float64, stat Statistic, B int) []float64 {
	t := make([]float64, B)
	for b := range t {
		t[b] = stat(Resample(rng, x))
	}
	return t
}

// StandardError is the bootstrap standard error: the standard deviation of
// the replicates, with the divisor B-1.
func StandardError(t []float64) float64 {
	_, v := MeanVar(t)
	return math.Sqrt(v)
}

// Bias is the bootstrap estimate of the bias of stat at x: the mean of the
// replicates minus stat(x).
func Bias(t []float64, x []float64, stat Statistic) float64 {
	m, _ := MeanVar(t)
	return m - stat(x)
}

// Quantile gives the empirical quantile of order p of t: the smallest value
// v of t with at least a fraction p of the values at most v.
func Quantile(t []float64, p float64) float64 {
	s := slices.Clone(t)
	slices.Sort(s)
	k := int(math.Ceil(p*float64(len(s)))) - 1
	return s[max(0, min(k, len(s)-1))]
}

// Percentile gives the percentile interval of level 1-alpha from B
// replicates of stat.
func Percentile(rng *rand.Rand, x []float64, stat Statistic, B int, alpha float64) (lo, hi float64) {
	// region percentile
	t := Replicates(rng, x, stat, B)
	return Quantile(t, alpha/2), Quantile(t, 1-alpha/2)
	// endregion
}

// BootstrapT gives the bootstrap-t interval of level 1-alpha for the
// statistic stat with the standard error se, from B resamples.
func BootstrapT(rng *rand.Rand, x []float64, stat, se Statistic, B int, alpha float64) (lo, hi float64) {
	// region bootstrap-t
	theta, s := stat(x), se(x)
	z := make([]float64, 0, B)
	for range B {
		xs := Resample(rng, x)
		if sb := se(xs); sb > 0 {
			z = append(z, (stat(xs)-theta)/sb)
		}
	}
	return theta - Quantile(z, 1-alpha/2)*s, theta - Quantile(z, alpha/2)*s
	// endregion
}

// Jackknife gives the leave-one-out values of stat, the jackknife estimate
// of the bias and the jackknife standard error.
func Jackknife(x []float64, stat Statistic) (loo []float64, bias, se float64) {
	// region jackknife
	n := len(x)
	loo = make([]float64, n)
	rest := make([]float64, n-1)
	for i := range x {
		copy(rest, x[:i])
		copy(rest[i:], x[i+1:])
		loo[i] = stat(rest)
	}
	m, v := MeanVar(loo)
	nf := float64(n)
	bias = (nf - 1) * (m - stat(x))
	se = math.Sqrt((nf - 1) * (nf - 1) / nf * v) // (n-1)/n times the sum of squares
	return loo, bias, se
	// endregion
}

// A Multiset is a resample of n points given by counts: Counts[i] is the number of copies of
// the i-th point, and Prob is the probability of these counts.
type Multiset struct {
	Counts []int
	Prob   float64
}

// Enumerate lists the distinct resamples of n distinct points, as counts
// with their multinomial probabilities n!/(m_1! ... m_n! n^n).
func Enumerate(n int) []Multiset {
	var out []Multiset
	c := make([]int, n)
	var rec func(i, left int)
	rec = func(i, left int) {
		if i == n-1 {
			c[i] = left
			p := math.Exp(lgamma(n+1) - float64(n)*math.Log(float64(n)))
			for _, m := range c {
				p /= math.Exp(lgamma(m + 1))
			}
			out = append(out, Multiset{slices.Clone(c), p})
			return
		}
		for m := left; m >= 0; m-- {
			c[i] = m
			rec(i+1, left-m)
		}
	}
	rec(0, n)
	return out
}

func lgamma(k int) float64 {
	v, _ := math.Lgamma(float64(k))
	return v
}

// MeanVar gives the mean and the sample variance (divisor n-1) of x.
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

// Mean is the sample mean.
func Mean(x []float64) float64 {
	m, _ := MeanVar(x)
	return m
}

// MeanSE is the estimated standard error s/sqrt(n) of the mean.
func MeanSE(x []float64) float64 {
	_, v := MeanVar(x)
	return math.Sqrt(v / float64(len(x)))
}

// Median is the sample median, the mean of the two middle values when n is
// even.
func Median(x []float64) float64 {
	s := slices.Clone(x)
	slices.Sort(s)
	n := len(s)
	if n%2 == 1 {
		return s[n/2]
	}
	return (s[n/2-1] + s[n/2]) / 2
}

// PlugInVariance is the variance of the empirical law, with the divisor n.
func PlugInVariance(x []float64) float64 {
	_, v := MeanVar(x)
	n := float64(len(x))
	return v * (n - 1) / n
}

// Max is the largest value of the sample.
func Max(x []float64) float64 { return slices.Max(x) }
