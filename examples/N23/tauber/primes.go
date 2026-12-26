// Package tauber has the programs of Chapter 4 of N23: the sums over primes
// psi(x) and pi(x), and the kernel in the proof of the prime number theorem.
package tauber

import "math"

// Counts returns pi(n) and psi(n) for n = 0, ..., N, where pi(n) is the
// number of primes up to n and psi(n) is the sum of Lambda(m) for m <= n.
func Counts(N int) (pi []int, psi []float64) {
	// region counts
	lambda := make([]float64, N+1)
	composite := make([]bool, N+1)
	pi, psi = make([]int, N+1), make([]float64, N+1)
	for n := 2; n <= N; n++ {
		pi[n] = pi[n-1]
		if !composite[n] {
			pi[n]++
			for m := n * n; m <= N; m += n {
				composite[m] = true
			}
			for q := n; q <= N; q *= n {
				lambda[q] = math.Log(float64(n))
			}
		}
		psi[n] = psi[n-1] + lambda[n]
	}
	// endregion
	return pi, psi
}

// Mobius returns mu(n) for n = 0, ..., N, with mu(0) = 0.
func Mobius(N int) []int {
	mu, composite := make([]int, N+1), make([]bool, N+1)
	for n := 1; n <= N; n++ {
		mu[n] = 1
	}
	for p := 2; p <= N; p++ {
		if composite[p] {
			continue
		}
		for m := p; m <= N; m += p {
			composite[m] = m > p
			mu[m] = -mu[m]
		}
		for m := p * p; m <= N; m += p * p {
			mu[m] = 0
		}
	}
	return mu
}
