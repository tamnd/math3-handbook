package average

import (
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/T3/characters"
	"github.com/tamnd/math3-handbook/examples/T3/exponential"
)

// Parts returns five sums over the moduli 1 < q <= Q of q/φ(q) times the sum over the primitive characters modulo q of
// |the sum of f(n)χ(n) for n <= x|. The first four belong to the four parts f of Vaughan's identity with the lengths U
// and V, and the last one belongs to f = Λ, the sum of the four parts.
func Parts(x, Q, U, V int) (sizes [5]float64) {
	split := exponential.VaughanSplit(x, U, V)
	for q := 2; q <= Q; q++ {
		var classes [5][]float64
		for i := range classes {
			classes[i] = make([]float64, q)
		}
		for i, part := range split {
			a := 0 // a is n mod q
			for _, v := range part {
				classes[i][a] += v
				classes[4][a] += v
				if a++; a == q {
					a = 0
				}
			}
		}
		weight := float64(q) / float64(characters.Phi(q))
		for _, c := range characters.All(q) {
			if !c.Primitive() {
				continue
			}
			for i, list := range classes {
				var s complex128
				for a, v := range list {
					s += complex(v, 0) * c.At(a)
				}
				sizes[i] += weight * cmplx.Abs(s)
			}
		}
	}
	return sizes
}

// Count returns the sum over the moduli 1 < q <= Q of q/φ(q) times the number of primitive characters modulo q.
func Count(Q int) float64 {
	sum := 0.0
	for q := 2; q <= Q; q++ {
		sum += float64(q) / float64(characters.Phi(q)) * float64(characters.PrimitiveCount(q))
	}
	return sum
}

// Change returns the largest value of |ψ(x, χ) - ψ(x, χ*)| over the characters χ modulo q, where χ* is the primitive
// character that induces χ, and the bound of the lemma: the sum of ⌊log x/log p⌋ log p over the primes p that divide q.
func Change(x, q int) (largest, bound float64) {
	s := PrimePowers(x)
	for i, n := range s.N {
		if characters.GCD(int(n), q) > 1 {
			bound += s.Weight[i]
		}
	}
	for _, c := range characters.All(q) {
		star := c.Inducing()
		var d complex128
		for i, n := range s.N {
			d += complex(s.Weight[i], 0) * (c.At(int(n)) - star.At(int(n)))
		}
		largest = max(largest, cmplx.Abs(d))
	}
	return largest, bound
}
