package pnt

import "math"

// region li

// Li returns the integral of 1/log t from 2 to x, for x >= 2.
func Li(x float64) float64 {
	u, a := math.Log(x), math.Log(2)
	sum := math.Log(u / a)
	pu, pa := 1.0, 1.0 // u^k/k! and a^k/k!
	for k := 1.0; k < 3*u+50; k++ {
		pu *= u / k
		pa *= a / k
		sum += (pu - pa) / k
	}
	return sum
}

// endregion

// LiTerms returns the sum of the first n terms (k-1)! x/log(x)^k of the
// expansion of the logarithmic integral, for k = 1, ..., n.
func LiTerms(x float64, n int) float64 {
	u := math.Log(x)
	term := x / u
	sum := term
	for k := 1; k < n; k++ {
		term *= float64(k) / u
		sum += term
	}
	return sum
}
