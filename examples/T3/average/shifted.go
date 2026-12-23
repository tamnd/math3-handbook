package average

import (
	"github.com/tamnd/math3-handbook/examples/T3/arith"
	"github.com/tamnd/math3-handbook/examples/T3/characters"
	"github.com/tamnd/math3-handbook/examples/T3/pnt"
)

// region titchmarsh

// ShiftedDivisors returns the sum of τ(p-1) over the primes p <= x.
func ShiftedDivisors(x int) int {
	sum, before := 0, 0 // before is τ(n-1)
	arith.Blocks(x, 1<<16, func(b *arith.Block) {
		for _, tau := range b.Tau {
			if tau == 2 {
				sum += before
			}
			before = tau
		}
	})
	return sum
}

// endregion

// Representations returns the number of ways to write n = p + ab with a prime p and integers a, b >= 1, which is the sum
// of τ(n-p) over the primes p < n.
func Representations(n int) int {
	tau := make([]int, 1, n+1)
	arith.Blocks(n, 1<<16, func(b *arith.Block) { tau = append(tau, b.Tau...) })
	sum := 0
	for p := 2; p < n; p++ {
		if tau[p] == 2 {
			sum += tau[n-p]
		}
	}
	return sum
}

// Constant returns ζ(2)ζ(3)/ζ(6), which is the product of 1 + 1/(p(p-1)) over all primes p.
func Constant() float64 {
	two, _ := pnt.Zeta(2)
	three, _ := pnt.Zeta(3)
	six, _ := pnt.Zeta(6)
	return two * three / six
}

// Gap returns the sum of 1/φ(d) over the integers d with lo < d <= hi, by the formula 1/φ(d) = (1/d) times the sum of
// μ(e)²/φ(e) over the divisors e of d.
func Gap(lo, hi int) float64 {
	sum := make([]float64, hi+1)
	arith.Blocks(hi, 1<<16, func(b *arith.Block) {
		for i, mu := range b.Mu {
			if mu != 0 {
				e := b.Lo + i
				v := 1 / float64(characters.Phi(e))
				for d := e; d <= hi; d += e {
					sum[d] += v
				}
			}
		}
	})
	total := 0.0
	for d := lo + 1; d <= hi; d++ {
		total += sum[d] / float64(d)
	}
	return total
}
