// Package entropy computes the examples of P8 Chapter 5 on logarithmic
// Sobolev inequalities and the entropy method.
//
// It finds the variance, the entropy and the sum of squared differences of a
// function on the cube {-1, 1}^n by a full enumeration. It also has the
// relative entropy of two laws on a finite set, the tilted law that attains
// the dual formula, the rate function of the Poisson law, and samplers for two
// functions that bound themselves: the length of a longest increasing chain
// of random points and the number of different values in a sample.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package entropy

import (
	"math"
	"math/bits"
	"math/rand/v2"
	"sort"
)

// XLogX returns x log x for x >= 0, with the value 0 at x = 0.
func XLogX(x float64) float64 {
	if x == 0 {
		return 0
	}
	return x * math.Log(x)
}

// region: cube

// Cube takes the table of a function f on {-1, 1}^n. The bit i of an index x
// is 1 if the sign i is +1, so f has 2^n entries. It returns the variance of
// f, the entropy Ent(f^2), and the sum over i of the means of
// (f(x) - f(x with the sign i flipped))^2, all for the uniform law.
func Cube(f []float64) (variance, ent, energy float64) {
	size := float64(len(f))
	n := bits.Len(uint(len(f))) - 1
	var m1, m2, mlog float64
	for x, y := range f {
		m1 += y
		m2 += y * y
		mlog += XLogX(y * y)
		for i := 0; i < n; i++ {
			d := y - f[x^(1<<i)]
			energy += d * d
		}
	}
	m1, m2 = m1/size, m2/size
	return m2 - m1*m1, mlog/size - XLogX(m2), energy / size
}

// endregion: cube

// Tabulate returns the table of f on {-1, 1}^n in the order that Cube uses.
func Tabulate(n int, f func(x []int) float64) []float64 {
	t := make([]float64, 1<<n)
	x := make([]int, n)
	for k := range t {
		for i := range x {
			x[i] = 2*(k>>i&1) - 1
		}
		t[k] = f(x)
	}
	return t
}

// Relative returns the relative entropy D(nu | mu) of two laws on a finite
// set, and +Inf if nu charges a point that mu does not charge.
func Relative(nu, mu []float64) float64 {
	d := 0.0
	for i, p := range nu {
		if p == 0 {
			continue
		}
		if mu[i] == 0 {
			return math.Inf(1)
		}
		d += p * math.Log(p/mu[i])
	}
	return d
}

// Tilt returns the law with masses proportional to mu_i e^(f_i), and the
// logarithm of the mean of e^f under mu.
func Tilt(mu, f []float64) (nu []float64, logMean float64) {
	nu = make([]float64, len(mu))
	z := 0.0
	for i := range mu {
		nu[i] = mu[i] * math.Exp(f[i])
		z += nu[i]
	}
	for i := range nu {
		nu[i] /= z
	}
	return nu, math.Log(z)
}

// TotalVariation returns the total variation distance of two laws.
func TotalVariation(nu, mu []float64) float64 {
	s := 0.0
	for i := range nu {
		s += math.Abs(nu[i] - mu[i])
	}
	return s / 2
}

// Rate returns h(u) = (1+u) log(1+u) - u for u >= -1.
func Rate(u float64) float64 { return XLogX(1+u) - u }

// Chain returns the largest size of an increasing chain of the points
// (i, y_i), by patience sorting. The values y_i are different.
func Chain(y []float64) int {
	var tops []float64
	for _, v := range y {
		j := sort.SearchFloat64s(tops, v)
		if j == len(tops) {
			tops = append(tops, v)
		} else {
			tops[j] = v
		}
	}
	return len(tops)
}

// SampleChain returns the lengths of longest chains of n uniform points of the
// square, in the given number of runs.
func SampleChain(rng *rand.Rand, n, runs int) []float64 {
	out := make([]float64, runs)
	y := make([]float64, n)
	for r := range out {
		for i := range y {
			y[i] = rng.Float64()
		}
		out[r] = float64(Chain(y))
	}
	return out
}

// Different returns the exact mean and variance of the number of different
// values in n independent draws from m equally likely values, and the mean
// number of the values that occur once.
func Different(m, n int) (mean, variance, once float64) {
	M, N := float64(m), float64(n)
	missOne := math.Pow(1-1/M, N)
	missTwo := math.Pow(1-2/M, N)
	mean = M * (1 - missOne)
	variance = M*missOne + M*(M-1)*missTwo - M*M*missOne*missOne
	once = N * math.Pow(1-1/M, N-1)
	return mean, variance, once
}

// MeanVar returns the mean and the variance of a list of numbers.
func MeanVar(x []float64) (mean, variance float64) {
	for _, v := range x {
		mean += v
	}
	mean /= float64(len(x))
	for _, v := range x {
		variance += (v - mean) * (v - mean)
	}
	return mean, variance / float64(len(x))
}
