// Package progressions counts primes by their classes modulo q: the counts, the changes of the leader, the sums over the
// primes of one class with their constants, and the sums of the lower bound for L(1, χ). Section 5.9 of the handbook
// explains the methods. The sieve comes from the package arith and the characters from the package characters.
package progressions

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/T3/arith"
	"github.com/tamnd/math3-handbook/examples/T3/characters"
)

// region count

// EachPrime calls f for the primes up to x in increasing order.
func EachPrime(x int, f func(p int)) {
	arith.Blocks(x, 1<<16, func(b *arith.Block) {
		for i, tau := range b.Tau {
			if tau == 2 { // a prime has two divisors
				f(b.Lo + i)
			}
		}
	})
}

// ClassCount returns the counts π(x; q, a) for a = 0, ..., q-1.
func ClassCount(x, q int) []int {
	count := make([]int, q)
	EachPrime(x, func(p int) { count[p%q]++ })
	return count
}

// endregion

// Units returns the numbers a with 1 <= a <= q and (a, q) = 1.
func Units(q int) []int {
	var units []int
	for a := 1; a <= q; a++ {
		if characters.GCD(a, q) == 1 {
			units = append(units, a)
		}
	}
	return units
}

// LastFirstPrime returns the greatest of the least primes in the classes prime to q, or 0 if a class has no prime up to x.
func LastFirstPrime(q, x int) int {
	missing, last := len(Units(q)), 0
	seen := make([]bool, q)
	EachPrime(x, func(p int) {
		if a := p % q; !seen[a] && characters.GCD(a, q) == 1 {
			seen[a], last = true, p
			missing--
		}
	})
	if missing > 0 {
		return 0
	}
	return last
}

// LogSums returns for each class a modulo q the sum of log p/p over the primes p <= x with p ≡ a.
func LogSums(x, q int) []float64 {
	sums := make([]float64, q)
	EachPrime(x, func(p int) { sums[p%q] += math.Log(float64(p)) / float64(p) })
	return sums
}

// InverseSums returns for each class a modulo q the sum of 1/p over the primes p <= x with p ≡ a.
func InverseSums(x, q int) []float64 {
	sums := make([]float64, q)
	EachPrime(x, func(p int) { sums[p%q] += 1 / float64(p) })
	return sums
}

// PowerCount returns for each class a modulo q the sum of 1/k over the prime powers p^k <= x with k >= 2 and p^k ≡ a.
func PowerCount(x, q int) []float64 {
	sums := make([]float64, q)
	for _, p := range arith.Primes(int(math.Sqrt(float64(x)) + 1)) {
		for n, k := p*p, 2; n <= x; n, k = n*p, k+1 {
			sums[n%q] += 1 / float64(k)
		}
	}
	return sums
}
