// Package branching simulates a branching process (a Galton-Watson process)
// and computes its extinction probability, an example of P1 Chapter 9.
//
// Each member of a generation has a random number of children with a fixed
// offspring law p_0, p_1, ..., p_m, independently of the others. The
// extinction probability q is the smallest fixed point of the generating
// function G(s) = p_0 + p_1 s + ... + p_m s^m in [0, 1]. The package finds q
// by the iteration q_{k+1} = G(q_k) from q_0 = 0, and compares it with the
// fraction of simulated runs that die out.
package branching

import "math/rand/v2"

// Law is an offspring law: Law[k] is the probability of k children.
type Law []float64

// G returns the generating function p_0 + p_1 s + ... + p_m s^m, by Horner's rule.
func (p Law) G(s float64) float64 {
	g := 0.0
	for k := len(p) - 1; k >= 0; k-- {
		g = g*s + p[k]
	}
	return g
}

// Mean returns the mean number of children, the sum of k p_k.
func (p Law) Mean() float64 {
	m := 0.0
	for k, pk := range p {
		m += float64(k) * pk
	}
	return m
}

// Extinction returns the limit of q_{k+1} = G(q_k) from q_0 = 0, and the
// number of steps. It stops when a step changes q by at most tol, or after
// maxSteps steps. For a mean of 1 the convergence is slow, like 1/k.
func (p Law) Extinction(tol float64, maxSteps int) (q float64, steps int) {
	for steps = 1; steps <= maxSteps; steps++ {
		next := p.G(q)
		if next-q <= tol {
			return next, steps
		}
		q = next
	}
	return q, maxSteps
}

// Draw returns a number of children with the law p, by inversion: the first k
// at which the partial sum p_0 + ... + p_k exceeds a uniform number.
func (p Law) Draw(rng *rand.Rand) int {
	u := rng.Float64()
	c := 0.0
	for k, pk := range p {
		c += pk
		if u < c {
			return k
		}
	}
	return len(p) - 1 // the partial sums may miss 1 by rounding
}

// Frequency simulates runs of the branching process from one member, each for
// at most gens generations, and returns the fraction of runs that die out. A
// run stops early when its generation reaches the size maxSize; such a run counts
// as a survivor.
func (p Law) Frequency(rng *rand.Rand, gens, maxSize, runs int) float64 {
	extinct := 0
	for r := 0; r < runs; r++ {
		// region simulate
		z := 1
		for g := 1; g <= gens && z > 0 && z < maxSize; g++ {
			next := 0
			for i := 0; i < z; i++ {
				next += p.Draw(rng) // the children of member i
			}
			z = next
		}
		if z == 0 {
			extinct++
		}
		// endregion
	}
	return float64(extinct) / float64(runs)
}
