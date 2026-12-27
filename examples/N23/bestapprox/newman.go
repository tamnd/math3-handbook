package bestapprox

import "math"

// Newman returns the value at x of the rational function of Newman for |x| with the parameter n >= 2.
func Newman(n int, x float64) float64 {
	// region newman
	xi, node := math.Exp(-1/math.Sqrt(float64(n))), 1.0
	quotient := 1.0 // p(-|x|)/p(|x|)
	x = math.Abs(x)
	for k := 1; k < n; k++ {
		node *= xi
		quotient *= (node - x) / (node + x)
	}
	return x * (1 - quotient) / (1 + quotient)
	// endregion
}
