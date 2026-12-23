package largesieve

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/T3/arith"
)

// A Rule gives the number of classes modulo the prime p that a set misses, with 0 <= Rule(p) < p.
type Rule func(p int) int

// region sums

// SieveSums returns L(0), L(1), ..., L(Q): L(q) is the sum over the squarefree k <= q of the product of
// nu(p)/(p - nu(p)) over the primes p that divide k.
func SieveSums(Q int, nu Rule) []float64 {
	h := make([]float64, Q+1)
	for k := range h {
		h[k] = 1
	}
	h[0] = 0
	for _, p := range arith.Primes(Q) {
		c := float64(nu(p)) / float64(p-nu(p))
		for k := p; k <= Q; k += p {
			if h[k] *= c; k/p%p == 0 {
				h[k] = 0
			}
		}
	}
	for k := 1; k <= Q; k++ {
		h[k] += h[k-1]
	}
	return h
}

// SieveBound returns the least value of (N + q²)/L(q) for 1 <= q <= Q, and the number q.
func SieveBound(N, Q int, nu Rule) (bound float64, best int) {
	bound = math.Inf(1)
	for q, L := range SieveSums(Q, nu) {
		if q == 0 {
			continue
		}
		if b := float64(N+q*q) / L; b < bound {
			bound, best = b, q
		}
	}
	return bound, best
}

// endregion

// Survivors counts the n with M < n <= M + N whose class modulo p is allowed for each prime p of the map.
func Survivors(M, N int, allowed map[int][]bool) int {
	count := 0
next:
	for n := M + 1; n <= M+N; n++ {
		for p, ok := range allowed {
			if !ok[n%p] {
				continue next
			}
		}
		count++
	}
	return count
}

// One is the rule for primes: the class 0 is missing.
func One(p int) int { return 1 }

// Twins is the rule for n and n+2: the classes 0 and -2 are missing.
func Twins(p int) int { return min(2, p-1) }

// Half is the rule for the squares: (p-1)/2 classes are missing.
func Half(p int) int { return (p - 1) / 2 }

// MostPrimes returns the largest number of primes in an interval (x, x+y] with lo <= x <= hi.
func MostPrimes(lo, hi, y int) int {
	var ps []int
	arith.Blocks(hi+y, 1<<16, func(b *arith.Block) {
		for i := range b.Mu {
			if n := b.Lo + i; n > lo && b.Omega[i] == 1 && b.Mu[i] == -1 {
				ps = append(ps, n)
			}
		}
	})
	most, i := 0, 0
	for j, p := range ps { // the interval ends at the prime p
		for ps[i] <= p-y {
			i++
		}
		most = max(most, j-i+1)
	}
	return most
}

// TwinCount returns the number of primes p <= x such that p + 2 is prime.
func TwinCount(x int) int {
	count, last := 0, 1
	for _, p := range arith.Primes(x + 2) {
		if p == last+2 {
			count++
		}
		last = p
	}
	return count
}

// Smooth counts the n <= x that have no prime factor above the last prime of the list.
func Smooth(x int, primes []int) int {
	if len(primes) == 0 || x < 2 {
		return min(x, 1)
	}
	last := len(primes) - 1
	if primes[last] == 2 {
		return int(math.Log2(float64(x)+0.5)) + 1
	}
	count := 0
	for ; x > 0; x /= primes[last] {
		count += Smooth(x, primes[:last])
	}
	return count
}
