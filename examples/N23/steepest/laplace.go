// Package steepest has programs for volume N23, Chapter 6: the coefficients of
// Laplace's method, the Airy function by the trapezoidal rule on a path of
// steepest descent, and a tracer for such paths.
package steepest

import "math"

// region coefficients
// Coefficients returns the numbers c_0, ..., c_{N-1} of Laplace's method for
//
//	phi(t) - phi(a) = p[0] (t-a)^mu + p[1] (t-a)^(mu+1) + ...
//	g(t) = q[0] (t-a)^(alpha-1) + q[1] (t-a)^alpha + ...
//
// with p[0] > 0. Here N is the length of p, and q has the same length.
func Coefficients(mu, alpha float64, p, q []float64) []float64 {
	c := make([]float64, len(p))
	for n := range c {
		s := -(float64(n) + alpha) / mu
		r := powerSeries(p, s, n+1)
		for k := 0; k <= n; k++ {
			c[n] += q[k] * r[n-k] / mu
		}
	}
	return c
}

// powerSeries returns the first n coefficients of (p[0] + p[1] t + ...)^s.
// They follow from r' p = s r p'.
func powerSeries(p []float64, s float64, n int) []float64 {
	r := make([]float64, n)
	r[0] = math.Pow(p[0], s)
	for m := 1; m < n; m++ {
		for k := 1; k <= m; k++ {
			r[m] += (s*float64(k) - float64(m-k)) * p[k] * r[m-k]
		}
		r[m] /= float64(m) * p[0]
	}
	return r
}

// endregion

// Laplace returns the sum of the terms Gamma((n+alpha)/mu) c_n
// x^(-(n+alpha)/mu). Times exp(-x phi(a)) it approximates the integral.
func Laplace(mu, alpha float64, c []float64, x float64) float64 {
	sum := 0.0
	for n, cn := range c {
		s := (float64(n) + alpha) / mu
		sum += math.Gamma(s) * cn * math.Pow(x, -s)
	}
	return sum
}
