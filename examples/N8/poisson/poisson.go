// Package poisson computes the examples of N8 Chapter 7: the theta function by
// the faster of its two sums, the partial sums of the quadratic Gauss sum, and
// the sampling series at a point (alg:psum-theta, alg:psum-gauss-sum and
// alg:psum-sampling).
//
// Theta uses the law theta(1/t) = sqrt(t) theta(t) to reduce every t > 0 to a
// number that is at least 1. There the terms with |n| >= 4 add less than
// 3e-22, so at most seven terms of the series count.
//
// GaussPath returns the N partial sums of the numbers e^{2 pi i n^2/N}. The
// last one is (1 + i)(1 + i^{-N}) sqrt(N)/2.
//
// Sample returns the sum of f(n/W) sinc(Wx - n) over |n| <= N from the
// samples a[n + N] = f(n/W).
package poisson

import "math"

// Theta returns the sum of e^{-pi n^2 t} over all integers n, for t > 0.
func Theta(t float64) float64 {
	// region theta
	if t < 1 {
		return Theta(1/t) / math.Sqrt(t)
	}
	s := 0.0
	for n := 1.0; ; n++ {
		a := math.Exp(-math.Pi * n * n * t)
		if a < 1e-17 {
			return 1 + 2*s
		}
		s += a
	}
	// endregion
}

// GaussPath returns the partial sums of e^{2 pi i n^2/N} for n = 0, ..., N-1.
func GaussPath(N int) []complex128 {
	// region gauss
	path := make([]complex128, N)
	var s complex128
	for n := range N {
		r := n * n % N
		sin, cos := math.Sincos(2 * math.Pi * float64(r) / float64(N))
		s += complex(cos, sin)
		path[n] = s
	}
	return path
	// endregion
}

// Sinc returns sin(pi u)/(pi u), and 1 at u = 0.
func Sinc(u float64) float64 {
	if u == 0 {
		return 1
	}
	return math.Sin(math.Pi*u) / (math.Pi * u)
}

// Sample returns the sampling series at x from the samples a[n+N] = f(n/W), |n| <= N.
func Sample(W float64, a []float64, x float64) float64 {
	// region sampling
	N := len(a) / 2
	u := W * x
	if u == math.Trunc(u) && math.Abs(u) <= float64(N) {
		return a[int(u)+N]
	}
	s := 0.0
	for n := -N; n <= N; n++ {
		s += a[n+N] * Sinc(u-float64(n))
	}
	return s
	// endregion
}
