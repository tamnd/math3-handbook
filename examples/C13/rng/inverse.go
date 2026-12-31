package rng

import "math"

// region inversion
// Exponential returns -log(1 - U), a sample of the exponential law with
// mean 1. Since 1 - U >= 2^-53, the value is at most 53 log 2 < 36.74.
func Exponential(s Source) float64 {
	return -math.Log(1 - Uniform(s))
}

// Cauchy returns tan(pi (U - 1/2)), a sample of the standard Cauchy law.
func Cauchy(s Source) float64 {
	return math.Tan(math.Pi * (Uniform(s) - 0.5))
}

// endregion

// Weibull returns (-log(1 - U))^(1/k), a sample of the Weibull law with
// the distribution function 1 - exp(-x^k).
func Weibull(s Source, k float64) float64 {
	return math.Pow(Exponential(s), 1/k)
}

// Geometric returns the number of trials up to and with the first success
// in trials of success probability p, as ceil(log(1 - U) / log(1 - p)),
// at least 1.
func Geometric(s Source, p float64) int {
	k := int(math.Ceil(math.Log(1-Uniform(s)) / math.Log1p(-p)))
	if k < 1 {
		k = 1
	}
	return k
}

// region search
// SequentialSearch returns the least k >= 0 with u <= p(0) + ... + p(k),
// and the number of comparisons of u with a partial sum, which is k + 1.
func SequentialSearch(u float64, p func(int) float64) (k, comparisons int) {
	sum := p(0)
	comparisons = 1
	for u > sum {
		k++
		sum += p(k)
		comparisons++
	}
	return k, comparisons
}

// endregion

// PoissonPMF returns the probabilities of the values 0, ..., n-1 of the
// Poisson law with mean mu, from p(k) = p(k-1) mu / k.
func PoissonPMF(mu float64, n int) []float64 {
	p := make([]float64, n)
	p[0] = math.Exp(-mu)
	for k := 1; k < n; k++ {
		p[k] = p[k-1] * mu / float64(k)
	}
	return p
}

// PoissonSequential samples the Poisson law with mean mu (mu < 700) by
// sequential search, and returns the comparisons as well.
func PoissonSequential(s Source, mu float64) (int, int) {
	u := Uniform(s)
	p := math.Exp(-mu)
	sum, k, c := p, 0, 1
	for u > sum {
		k++
		p *= mu / float64(k)
		sum += p
		c++
		if p == 0 && sum < u { // u beyond the rounded total mass
			return k, c
		}
	}
	return k, c
}

// Guide is a guide table for a law on {0, ..., n-1}: g[j] is the least k
// with F(k) >= j/len(g).
type Guide struct {
	F []float64
	G []int
}

// NewGuide builds the table with cells cells from the probabilities p.
// The last value of the distribution function is set to 1.
func NewGuide(p []float64, cells int) *Guide {
	n := len(p)
	F := make([]float64, n)
	sum := 0.0
	for k, pk := range p {
		sum += pk
		F[k] = sum
	}
	F[n-1] = 1
	G := make([]int, cells)
	k := 0
	for j := 0; j < cells; j++ {
		t := float64(j) / float64(cells)
		for F[k] < t {
			k++
		}
		G[j] = k
	}
	return &Guide{F: F, G: G}
}

// Sample returns the least k with u <= F(k), starting at the guide of the
// cell of u, and the number of comparisons.
func (g *Guide) Sample(u float64) (k, comparisons int) {
	k = g.G[int(u*float64(len(g.G)))]
	comparisons = 1
	for u > g.F[k] {
		k++
		comparisons++
	}
	return k, comparisons
}

// QuantileBisect returns a point within tol of the least x in [lo, hi]
// with F(x) >= u, by bisection, and the number of steps. It needs
// F(lo) < u <= F(hi) for a nondecreasing F.
func QuantileBisect(F func(float64) float64, u, lo, hi, tol float64) (float64, int) {
	steps := 0
	for hi-lo > tol {
		mid := lo + (hi-lo)/2
		if F(mid) >= u {
			hi = mid
		} else {
			lo = mid
		}
		steps++
	}
	return hi, steps
}
