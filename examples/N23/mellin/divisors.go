package mellin

import "math"

const eulerGamma = 0.57721566490153286061

// Divisors returns the sum of d(n) exp(-nx) over n >= 1 for x > 0. The numbers d(n) come from a sieve, up to an n with
// nx > 45.
func Divisors(x float64) float64 {
	n := int(45/x) + 1
	d := make([]int, n+1)
	for i := 1; i <= n; i++ {
		for m := i; m <= n; m += i {
			d[m]++
		}
	}
	sum := 0.0
	for m := n; m >= 1; m-- {
		sum += float64(d[m]) * math.Exp(-float64(m)*x)
	}
	return sum
}

// Poles returns the sum of the first k residues (k <= 4) of Gamma(s) zeta(s)^2 x^(-s), at s = 1, 0, -1 and -3.
func Poles(x float64, k int) float64 {
	terms := []float64{(eulerGamma - math.Log(x)) / x, 0.25, -x / 144, -x * x * x / 86400}
	sum := 0.0
	for _, t := range terms[:k] {
		sum += t
	}
	return sum
}

// Binary returns the sum of 1 - exp(-x/2^k) over k >= 0.
func Binary(x float64) float64 {
	sum := 0.0
	for t := x; t > 1e-18; t /= 2 {
		sum -= math.Expm1(-t)
	}
	return sum
}
