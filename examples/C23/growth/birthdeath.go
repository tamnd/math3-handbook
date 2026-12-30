package growth

import (
	"math"
	"math/rand/v2"
)

// region extinction
// ExtinctBy returns q(t), the probability that the line of one individual
// has died out by the time t, in the birth-death process with the rates
// lambda and mu per individual. It solves q' = mu - (lambda+mu)q + lambda q^2.
func ExtinctBy(lambda, mu, t float64) float64 {
	if lambda == mu {
		return lambda * t / (1 + lambda*t)
	}
	e := math.Exp((lambda - mu) * t)
	return mu * (e - 1) / (lambda*e - mu)
}

// endregion

// Extinction returns min(1, mu/lambda)^m, the probability that the line of m individuals dies out.
func Extinction(lambda, mu float64, m int) float64 {
	return math.Pow(math.Min(1, mu/lambda), float64(m))
}

// MeanExtinctionTime returns (1/lambda) ln(mu/(mu - lambda)) for lambda < mu, the mean time
// to extinction from one individual.
func MeanExtinctionTime(lambda, mu float64) float64 {
	return math.Log(mu/(mu-lambda)) / lambda
}

// Ruin solves the first-step equations r_i = p r_{i+1} + (1-p) r_{i-1}, r_0 = 1, r_n = 0, of the
// jump chain on {0, ..., n}, by elimination. It returns r_0, ..., r_n.
func Ruin(p float64, n int) []float64 {
	// r_i = a_i r_{i+1} + b_i for i < n, from the left.
	a := make([]float64, n+1)
	b := make([]float64, n+1)
	a[0], b[0] = 0, 1
	for i := 1; i < n; i++ {
		den := 1 - (1-p)*a[i-1]
		a[i] = p / den
		b[i] = (1 - p) * b[i-1] / den
	}
	r := make([]float64, n+1)
	for i := n - 1; i >= 0; i-- {
		r[i] = a[i]*r[i+1] + b[i]
	}
	return r
}

// region gillespie
// Path simulates the birth-death process from m individuals up to the time
// tmax, or until the population is 0 or above limit. It returns the jump
// times and the sizes after each jump.
func Path(lambda, mu float64, m int, tmax float64, limit int, rng *rand.Rand) (ts []float64, ns []int) {
	t, n := 0.0, m
	ts, ns = []float64{0}, []int{m}
	for n > 0 && n <= limit {
		t += rng.ExpFloat64() / ((lambda + mu) * float64(n))
		if t > tmax {
			break
		}
		if rng.Float64() < lambda/(lambda+mu) {
			n++
		} else {
			n--
		}
		ts, ns = append(ts, t), append(ns, n)
	}
	return ts, ns
}

// endregion
