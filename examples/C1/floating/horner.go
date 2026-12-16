package floating

// This file evaluates a polynomial by Horner's method with a running error
// bound (Section 1.7).

import "math"

// Horner returns p(x) = a[0] + a[1] x + ... + a[n] x^n and a bound on the
// rounding error of the computed value, computed along with it.
func Horner(a []float64, x float64) (p, bound float64) {
	// region horner
	n := len(a) - 1
	p = a[n]
	mu := math.Abs(p) / 2
	for i := n - 1; i >= 0; i-- {
		p = float64(p*x) + a[i] // float64(): no fused multiply-add
		mu = mu*math.Abs(x) + math.Abs(p)
	}
	bound = U * (2*mu - math.Abs(p))
	return p, bound
	// endregion
}

// Gamma returns gamma_n = n u / (1 - n u).
func Gamma(n int) float64 {
	nu := float64(n) * U
	return nu / (1 - nu)
}
