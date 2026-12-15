// Package secretary holds the secretary problem of P1 Chapter 2: the exact
// probability that the rule "reject the first r candidates, then accept the
// first candidate better than each earlier one" picks the best of n
// candidates, and a simulation of the same rule.
package secretary

import "math/rand/v2"

// Exact returns the probability that the rule with cutoff r picks the best of
// n candidates in a uniformly random order: 1/n for r = 0, and
// (r/n) * sum_{i=r+1}^{n} 1/(i-1) for 1 <= r < n.
func Exact(n, r int) float64 {
	if r == 0 {
		return 1 / float64(n)
	}
	s := 0.0
	for i := r + 1; i <= n; i++ {
		s += 1 / float64(i-1)
	}
	return float64(r) / float64(n) * s
}

// Best returns the cutoff r in 0, ..., n-1 with the largest exact probability,
// and that probability.
func Best(n int) (int, float64) {
	br, bp := 0, Exact(n, 0)
	for r := 1; r < n; r++ {
		if p := Exact(n, r); p > bp {
			br, bp = r, p
		}
	}
	return br, bp
}

// Simulate plays the rule with cutoff r on trials random orders of n
// candidates and returns the share of the orders in which it picks the best.
func Simulate(n, r, trials int, rng *rand.Rand) float64 {
	// region simulate
	wins := 0
	perm := make([]int, n)
	for t := 0; t < trials; t++ {
		for i := range perm {
			perm[i] = i // the ranks 0, ..., n-1; n-1 is the best candidate
		}
		rng.Shuffle(n, func(i, j int) { perm[i], perm[j] = perm[j], perm[i] })
		best := -1 // the best rank among the first r candidates
		for i := 0; i < r; i++ {
			best = max(best, perm[i])
		}
		for i := r; i < n; i++ {
			if perm[i] > best { // the first candidate better than each earlier one
				if perm[i] == n-1 {
					wins++
				}
				break
			}
		}
	}
	return float64(wins) / float64(trials)
	// endregion
}
