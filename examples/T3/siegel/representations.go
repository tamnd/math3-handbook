package siegel

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/T3/arith"
	"github.com/tamnd/math3-handbook/examples/T3/characters"
	"github.com/tamnd/math3-handbook/examples/T3/progressions"
)

// PowerFree returns a list f such that f[m] tells whether no d^k with d > 1 divides m, for 1 <= m <= n.
func PowerFree(n, k int) []bool {
	f := make([]bool, n+1)
	for m := 1; m <= n; m++ {
		f[m] = true
	}
	for d := 2; ; d++ {
		P := 1
		for i := 0; i < k; i++ {
			P *= d
		}
		if P > n {
			return f
		}
		for m := P; m <= n; m += P {
			f[m] = false
		}
	}
}

// Representations returns the number of the primes p < n such that n - p has no divisor d^k with d > 1. For k = 2 it is the
// number of ways to write n as a prime plus a squarefree number.
func Representations(n, k int) int {
	// region representations
	free, count := PowerFree(n, k), 0
	progressions.EachPrime(n-1, func(p int) {
		if free[n-p] {
			count++
		}
	})
	return count
	// endregion
}

// Factor returns the product of 1 - 1/(p^{k-1}(p-1)) over the given primes that do not divide n. For n = 1 no prime is
// left out.
func Factor(n, k int, primes []int) float64 {
	product := 1.0
	for _, p := range primes {
		if n%p != 0 {
			product *= 1 - 1/(math.Pow(float64(p), float64(k-1))*float64(p-1))
		}
	}
	return product
}

// PhiMean returns the mean value of φ(p-1)/(p-1) over the primes p <= x.
func PhiMean(x int) float64 {
	sum, count := 0.0, 0
	arith.Blocks(x, 1<<16, func(b *arith.Block) {
		for i, tau := range b.Tau {
			if tau != 2 {
				continue
			}
			v := 1.0
			for _, p := range characters.PrimeFactors(b.Lo + i - 1) {
				v *= 1 - 1/float64(p)
			}
			sum, count = sum+v, count+1
		}
	})
	return sum / float64(count)
}
