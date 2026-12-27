// Package empproc computes the examples of P7 Chapter 7 on empirical
// processes.
//
// It has the exact laws of the largest distance between two samples with big
// integers, Kolmogorov's distribution function with two series, bands for a
// distribution function, a table for a test of normality by simulation, and
// the center of the interval of length 2 with the most observations.
package empproc

import (
	"math"
	"math/big"
	"math/rand/v2"
	"slices"
)

// region two-samples

// TwoSamples returns the exact chance that the largest distance of the two
// empirical distribution functions is at least k/n, for two samples of the
// size n from one continuous law.
func TwoSamples(n, k int64) *big.Rat {
	sum := new(big.Int)
	for j := int64(1); j*k <= n; j++ {
		c := new(big.Int).Binomial(2*n, n+j*k)
		if j%2 == 0 {
			c.Neg(c)
		}
		sum.Add(sum, c)
	}
	sum.Lsh(sum, 1)
	return new(big.Rat).SetFrac(sum, new(big.Int).Binomial(2*n, n))
}

// endregion

// OneSide returns the exact chance that the first empirical distribution
// function is somewhere above the second one by at least k/n.
func OneSide(n, k int64) *big.Rat {
	return new(big.Rat).SetFrac(new(big.Int).Binomial(2*n, n+k), new(big.Int).Binomial(2*n, n))
}

// large and small are the two series of K with the given number of terms.
func large(x float64, terms int) float64 {
	s := 1.0
	for j := 1; j <= terms; j++ {
		s -= 2 * sign(j) * math.Exp(-2*float64(j*j)*x*x)
	}
	return s
}

func small(x float64, terms int) float64 {
	s := 0.0
	for j := 1; j <= terms; j++ {
		m := float64(2*j-1) * math.Pi / x
		s += math.Exp(-m * m / 8)
	}
	return s * math.Sqrt(2*math.Pi) / x
}

func sign(j int) float64 {
	if j%2 == 1 {
		return 1
	}
	return -1
}

// K is Kolmogorov's distribution function.
func K(x float64) float64 {
	switch {
	case x <= 0:
		return 0
	case x < 1:
		return small(x, 4)
	}
	return large(x, 4)
}

// Point returns the x with 1 - K(x) = alpha.
func Point(alpha float64) float64 {
	lo, hi := 0.1, 6.0
	for range 80 {
		mid := (lo + hi) / 2
		if 1-K(mid) > alpha {
			lo = mid
		} else {
			hi = mid
		}
	}
	return lo
}

// HalfWidth returns the half width of a band for a distribution function that
// holds for every n with the chance 1 - alpha at least.
func HalfWidth(n int, alpha float64) float64 {
	return math.Sqrt(math.Log(2/alpha) / (2 * float64(n)))
}

// Phi is the distribution function of the standard normal law, and Density
// its density.
func Phi(x float64) float64 { return math.Erfc(-x/math.Sqrt2) / 2 }

// Density is the density of the standard normal law.
func Density(x float64) float64 { return math.Exp(-x*x/2) / math.Sqrt(2*math.Pi) }

// Distance returns the largest distance between the empirical distribution
// function of the sorted data x and the continuous distribution function f.
func Distance(x []float64, f func(float64) float64) float64 {
	d, n := 0.0, float64(len(x))
	for i, v := range x {
		u := f(v)
		d = max(d, float64(i+1)/n-u, u-float64(i)/n)
	}
	return d
}

// Fitted returns the distance of the data from the normal law whose mean and
// standard deviation are those of the data.
func Fitted(x []float64) float64 {
	n, m, s := float64(len(x)), 0.0, 0.0
	for _, v := range x {
		m += v / n
	}
	for _, v := range x {
		s += (v - m) * (v - m)
	}
	s = math.Sqrt(s / (n - 1))
	return Distance(x, func(v float64) float64 { return Phi((v - m) / s) })
}

// Normal returns n sorted values from N(0, 1).
func Normal(r *rand.Rand, n int) []float64 {
	x := make([]float64, n)
	for i := range x {
		x[i] = r.NormFloat64()
	}
	slices.Sort(x)
	return x
}

// region center

// Center returns the middle of the first range of the points c for which the
// interval (c-1, c+1] has the most values of the sorted data x.
func Center(x []float64) float64 {
	best, left, right, j := 0, 0.0, 0.0, 0
	for i, v := range x {
		for j < len(x) && x[j]-v < 2 {
			j++
		}
		if j-i > best { // the values x[i], ..., x[j-1] lie in one interval
			best, left, right = j-i, x[j-1]-1, v+1
			// The two values next to them stay outside.
			if i > 0 {
				left = max(left, x[i-1]+1)
			}
			if j < len(x) {
				right = min(right, x[j]-1)
			}
		}
	}
	return (left + right) / 2
}

// endregion

// Cut returns the maximum of -sum min(|x-c|, cut) over the data points and a
// grid between the quartiles of the sorted data.
func Cut(x []float64, cut float64) float64 {
	n := len(x)
	best, at := math.Inf(1), 0.0
	for i := 0; i <= 400; i++ {
		c := x[n/4] + (x[3*n/4]-x[n/4])*float64(i)/400
		s := 0.0
		for _, v := range x {
			s += min(math.Abs(v-c), cut)
		}
		if s < best {
			best, at = s, c
		}
	}
	return at
}
