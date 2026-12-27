package laplace

import "math"

// PostWidder returns L_n f(t). The function c gives the number (-1)^n s^(n+1) F^(n)(s) / n!, which stays of
// moderate size when n is large.
func PostWidder(c func(n int, s float64) float64, t float64, n int) float64 {
	return c(n, float64(n)/t)
}

// Decay is the function c of PostWidder for f(t) = exp(-t), F(s) = 1/(s+1).
func Decay(n int, s float64) float64 {
	return math.Pow(s/(s+1), float64(n+1))
}

// Power returns the function c of PostWidder for f(t) = t^k, F(s) = k!/s^(k+1).
func Power(k int) func(n int, s float64) float64 {
	return func(n int, s float64) float64 {
		p := 1.0
		for j := 1; j <= k; j++ {
			p *= float64(n+j) / s
		}
		return p
	}
}
