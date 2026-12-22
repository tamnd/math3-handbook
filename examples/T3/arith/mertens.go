package arith

import "math"

// region mertens-constant

// EulerGamma returns Euler's constant with an error below 1/(24 n^2), apart
// from the rounding: the sum of 1/m for m <= n, minus log(n + 1/2).
func EulerGamma(n int) float64 {
	s := -math.Log(float64(n) + 0.5)
	for m := n; m >= 1; m-- {
		s += 1 / float64(m)
	}
	return s
}

// ZetaRest returns zeta(k) times the factors 1 - p^(-k) for the given primes
// p, for an integer k >= 2. The terms after n are replaced by an integral.
func ZetaRest(k, n int, primes []int) float64 {
	s := math.Pow(float64(n)+0.5, float64(1-k)) / float64(k-1)
	for m := n; m >= 1; m-- {
		s += math.Pow(float64(m), -float64(k))
	}
	for _, p := range primes {
		s *= 1 - math.Pow(float64(p), -float64(k))
	}
	return s
}

// MertensConstant returns the constant B in the sum of 1/p for p <= x, which
// is log log x + B + O(1/log x). It treats the primes up to y one by one and
// the others by the terms k = 2, ..., kmax of the series.
func MertensConstant(y, kmax, n int) float64 {
	primes := Primes(y)
	b := EulerGamma(n)
	for _, p := range primes {
		b += math.Log1p(-1/float64(p)) + 1/float64(p)
	}
	mu := SieveBlock(1, kmax, Primes(isqrt(kmax))).Mu
	for k := 2; k <= kmax; k++ {
		if mu[k-1] != 0 {
			b += float64(mu[k-1]) / float64(k) * math.Log(ZetaRest(k, n, primes))
		}
	}
	return b
}

// endregion
