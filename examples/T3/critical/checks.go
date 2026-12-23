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

// MertensTable returns the values M(x) and the largest |M(n)| for n <= x, for the numbers x in the increasing list at.
func MertensTable(at []int) (value, largest []int) {
	m, most, k := 0, 0, 0
	arith.Blocks(at[len(at)-1], 1<<16, func(b *arith.Block) {
		for i, v := range b.Mu {
			m += v
			most = max(most, m, -m)
			if k < len(at) && b.Lo+i == at[k] {
				value, largest = append(value, m), append(largest, most)
				k++
			}
		}
	})
	return value, largest
}

// IntervalPrimes returns the number of primes p with x < p <= x+h. The list must contain the primes up to √(x+h).
func IntervalPrimes(x, h int, primes []int) int {
	composite := make([]bool, h+1)
	for _, p := range primes {
		if p*p > x+h {
			break
		}
		for m := max(p*p, (x/p+1)*p); m <= x+h; m += p {
			composite[m-x] = true
		}
	}
	n := 0
	for _, c := range composite[1:] {
		if !c {
			n++
		}
	}
	return n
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
