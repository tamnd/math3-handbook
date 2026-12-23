package critical

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/T3/arith"
)

// LargestMertens returns the largest value of |M(n)| for n <= x, with the first n where it occurs, and the largest
// value of |M(n)|/√n for 1000 <= n <= x.
func LargestMertens(x int) (most, at int, ratio float64) {
	m := 0
	arith.Blocks(x, 1<<16, func(b *arith.Block) {
		for i, v := range b.Mu {
			m += v
			n, a := b.Lo+i, max(m, -m)
			if a > most {
				most, at = a, n
			}
			if n >= 1000 {
				ratio = math.Max(ratio, float64(a)/math.Sqrt(float64(n)))
			}
		}
	})
	return most, at, ratio
}

// DivisorSums returns the list of σ(0) = 0, σ(1), ..., σ(n), the sums of the divisors.
func DivisorSums(n int) []int {
	s := make([]int, n+1)
	for d := 1; d <= n; d++ {
		for m := d; m <= n; m += d {
			s[m] += d
		}
	}
	return s
}

// Robin returns σ(n)/(e^γ n log log n) for n >= 3, where s = σ(n).
func Robin(n, s int) float64 {
	const gamma = 0.57721566490153286
	return float64(s) / (math.Exp(gamma) * float64(n) * math.Log(math.Log(float64(n))))
}

// LeastNonresidue returns the least quadratic nonresidue modulo the odd prime p, by Euler's criterion for the primes.
func LeastNonresidue(p int, primes []int) int {
	// region nonresidue
	for _, q := range primes {
		v, b := 1, q%p
		for e := (p - 1) / 2; e > 0; e /= 2 {
			if e%2 == 1 {
				v = v * b % p
			}
			b = b * b % p
		}
		if v == p-1 {
			return q
		}
	}
	return 0
	// endregion
}
