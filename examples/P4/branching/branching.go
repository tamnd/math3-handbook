// Package branching computes the examples of P4 Chapter 8 on branching processes.
//
// It finds the extinction probability by iterating the generating function, simulates the sizes of the generations,
// computes the law of the total progeny, and simulates the epidemic of Reed and Frost. The random parts take a
// generator of Go's math/rand/v2, so that a run with a fixed seed prints the same numbers each time.
package branching

import (
	"math"
	"math/rand/v2"
	"sort"
)

// Law is an offspring law with finitely many values: Law[k] is the probability of k children.
type Law []float64

// Counts turns a table of counts into a law: it divides by the sum.
func Counts(c []int) Law {
	sum := 0
	for _, x := range c {
		sum += x
	}
	p := make(Law, len(c))
	for k, x := range c {
		p[k] = float64(x) / float64(sum)
	}
	return p
}

// GF returns f(s), the sum of p_k s^k.
func (p Law) GF(s float64) float64 {
	v := 0.0
	for k := len(p) - 1; k >= 0; k-- {
		v = v*s + p[k]
	}
	return v
}

// Slope returns f'(s).
func (p Law) Slope(s float64) float64 {
	v := 0.0
	for k := len(p) - 1; k >= 1; k-- {
		v = v*s + float64(k)*p[k]
	}
	return v
}

// Moments returns the mean and the variance.
func (p Law) Moments() (m, v float64) {
	for k, x := range p {
		m += float64(k) * x
		v += float64(k*k) * x
	}
	return m, v - m*m
}

// Sampler returns a function that draws from the law, by a search in the table of its distribution function.
func (p Law) Sampler(rng *rand.Rand) func() int {
	cdf := make([]float64, len(p))
	sum := 0.0
	for k, x := range p {
		sum += x
		cdf[k] = sum
	}
	return func() int { return min(sort.SearchFloat64s(cdf, rng.Float64()), len(p)-1) }
}

// PoissonGF returns the generating function of the Poisson law with mean a.
func PoissonGF(a float64) func(float64) float64 {
	return func(s float64) float64 { return math.Exp(-a * (1 - s)) }
}

// Poisson draws from the Poisson law with mean a, by multiplication of uniform numbers.
func Poisson(a float64, rng *rand.Rand) func() int {
	floor := math.Exp(-a)
	return func() int {
		k, u := 0, rng.Float64()
		for u > floor {
			u *= rng.Float64()
			k++
		}
		return k
	}
}

// region extinction
// Extinction iterates s = f(s) from 0 until a step is below tol.
// It returns the last value and the number of steps.
func Extinction(f func(float64) float64, tol float64) (float64, int) {
	s := 0.0
	for n := 1; ; n++ {
		t := f(s)
		if t-s < tol {
			return t, n
		}
		s = t
	}
}

// endregion

// region simulate
// Generations simulates Z_0 = 1, Z_1, ..., Z_n. It stops early when the
// line dies out or when a generation has more than limit members.
func Generations(draw func() int, n, limit int) []int {
	z := []int{1}
	for len(z) <= n && z[len(z)-1] > 0 && z[len(z)-1] <= limit {
		next := 0
		for range z[len(z)-1] {
			next += draw()
		}
		z = append(z, next)
	}
	return z
}

// endregion

// Total simulates the total progeny. It returns limit+1 when the total is above limit.
func Total(draw func() int, limit int) int {
	born, done := 1, 0
	for done < born && born <= limit {
		born += draw()
		done++
	}
	return min(born, limit+1)
}

// Progeny returns the probabilities that the total progeny is 0, 1, ..., n, by the formula of Dwass.
func (p Law) Progeny(n int) []float64 {
	out := make([]float64, n+1)
	sum := []float64{1} // the law of S_j, cut at n-1
	for j := 1; j <= n; j++ {
		next := make([]float64, min(len(sum)+len(p)-1, n))
		for a, x := range sum {
			for k, y := range p {
				if a+k < len(next) {
					next[a+k] += x * y
				}
			}
		}
		sum = next
		if j-1 < len(sum) {
			out[j] = sum[j-1] / float64(j)
		}
	}
	return out
}

// Borel returns e^{-an} (an)^{n-1} / n!, the probability that the total progeny is n for Poisson offspring with mean a.
func Borel(a float64, n int) float64 {
	x := float64(n)
	lg, _ := math.Lgamma(x + 1)
	return math.Exp(-a*x + (x-1)*math.Log(a*x) - lg)
}

// region reedfrost
// ReedFrost simulates an epidemic from one infective and n susceptibles.
// It returns the final size, which counts the first infective.
func ReedFrost(n int, p float64, rng *rand.Rand) int {
	susceptible, infective := n, 1
	for infective > 0 {
		hit := 1 - math.Pow(1-p, float64(infective))
		infective = 0
		for range susceptible {
			if rng.Float64() < hit {
				infective++
			}
		}
		susceptible -= infective
	}
	return n + 1 - susceptible
}

// endregion

// Types iterates the generating functions of several types with independent Poisson numbers of children from 0:
// M[i][j] is the mean number of children of type j of a parent of type i. It returns the extinction probabilities.
func Types(M [][]float64, tol float64) []float64 {
	q := make([]float64, len(M))
	for {
		step, next := 0.0, make([]float64, len(M))
		for i := range M {
			e := 0.0
			for j, a := range M[i] {
				e += a * (1 - q[j])
			}
			next[i] = math.Exp(-e)
			step = max(step, next[i]-q[i])
		}
		q = next
		if step < tol {
			return q
		}
	}
}
