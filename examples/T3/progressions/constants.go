package progressions

import (
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/T3/arith"
	"github.com/tamnd/math3-handbook/examples/T3/characters"
	"github.com/tamnd/math3-handbook/examples/T3/zeta"
)

// Values returns L(1, χ) for the characters modulo q that are not principal, in the order of characters.All.
func Values(q int) []complex128 {
	var values []complex128
	for _, c := range characters.All(q)[1:] {
		values = append(values, characters.L(1, c))
	}
	return values
}

// powerL returns L(k, χ^k) for k >= 1. For k = 1 the character must not be principal.
func powerL(k int, c *characters.Character) complex128 {
	if k == 1 {
		return characters.L(1, c)
	}
	var sum complex128
	for _, a := range Units(c.Modulus) {
		u := characters.E(k*c.Phase(a), c.Exponent)
		sum += u * characters.HurwitzZeta(complex(float64(k), 0), float64(a)/float64(c.Modulus))
	}
	return zeta.Power(float64(c.Modulus), complex(float64(k), 0)) * sum
}

// PrimeSum returns the sum of χ(p)/p over all primes, for a character that is not principal. It takes the primes up to
// y one by one, and for the others it uses the terms k <= kmax of the series with μ(k)/k.
func PrimeSum(c *characters.Character, y, kmax int) complex128 {
	// region primesum
	primes := arith.Primes(y)
	mu := arith.SieveBlock(1, kmax, primes).Mu
	var sum complex128
	for _, p := range primes {
		sum += c.At(p) / complex(float64(p), 0)
	}
	for k := 1; k <= kmax; k++ {
		if mu[k-1] == 0 {
			continue
		}
		rest := powerL(k, c) // L(k, χ^k) without the factors of the primes up to y
		for _, p := range primes {
			if c.Phase(p) >= 0 {
				u := characters.E(k*c.Phase(p), c.Exponent)
				rest *= 1 - u*complex(math.Pow(float64(p), -float64(k)), 0)
			}
		}
		sum += complex(float64(mu[k-1])/float64(k), 0) * cmplx.Log(rest)
	}
	return sum
	// endregion
}

// MertensConstants returns B(q, a) for the units a modulo q: the constant in the sum of 1/p over the primes p <= x with
// p ≡ a, which is log log x/φ(q) + B(q, a) + O(1/log x).
func MertensConstants(q int) map[int]float64 {
	// region constants
	base := arith.MertensConstant(100, 20, 100000)
	for _, p := range characters.PrimeFactors(q) {
		base -= 1 / float64(p)
	}
	b := map[int]float64{}
	units := Units(q)
	for _, a := range units {
		b[a%q] = base / float64(len(units))
	}
	for _, c := range characters.All(q)[1:] {
		sum := PrimeSum(c, 100, 20)
		for _, a := range units {
			b[a%q] += real(cmplx.Conj(c.At(a))*sum) / float64(len(units))
		}
	}
	return b
	// endregion
}

// HigherPowers returns the part k >= 2 of the series of lem:anpr-log-l for log L(s, χ), over the given primes.
func HigherPowers(s float64, c *characters.Character, primes []int) complex128 {
	var sum complex128
	for _, p := range primes {
		if c.Phase(p) < 0 {
			continue
		}
		w := math.Pow(float64(p), -s)
		for k, u := 2, w*w; u > 1e-17; k, u = k+1, u*w {
			sum += characters.E(k*c.Phase(p), c.Exponent) * complex(u/float64(k), 0)
		}
	}
	return sum
}

// RealValue returns L(1, χ_D) for a fundamental discriminant D by the finite sums of Section 4.6: a sum of a χ(a) for
// D < 0, and a sum of χ(a) log sin(πa/D) for D > 0.
func RealValue(D int) float64 {
	q, sum := max(D, -D), 0.0
	for a := 1; a < q; a++ {
		if D < 0 {
			sum -= float64(a * characters.ChiD(D, a))
		} else {
			sum -= float64(characters.ChiD(D, a)) * math.Log(math.Sin(math.Pi*float64(a)/float64(q)))
		}
	}
	if D < 0 {
		sum *= math.Pi / float64(q)
	}
	return sum / math.Sqrt(float64(q))
}
