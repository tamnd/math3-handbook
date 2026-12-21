// Package fseries computes the examples of N8 Chapter 1: the Fourier
// coefficients of a function on the circle by the trapezoid rule, the
// partial sums of its Fourier series, and the convolution of two functions
// on the circle by the discrete transform (alg:fser-coefficients,
// alg:fser-partial-sum and alg:fser-convolution).
//
// The circle is the interval [0, 2 pi) with its ends glued, and the sample
// points are theta_j = 2 pi j / M for j = 0, ..., M-1. The coefficient
// c_n = (1/M) sum_j f(theta_j) exp(-i n theta_j) is the trapezoid rule for
// (1/2 pi) int f(theta) exp(-i n theta) d theta. It is the discrete Fourier
// transform of the samples, divided by M.
//
// PartialSum returns S_N f(theta) = sum_{|n| <= N} c_n exp(i n theta) for
// coefficients given as a function of n.
//
// Convolve returns the samples of (f * g)(theta) = (1/2 pi) int
// f(theta - phi) g(phi) d phi, computed as the inverse transform of the
// product of the coefficients of the samples of f and g.
package fseries

import (
	"math"
	"math/cmplx"
)

// Coefficients returns c_{-N}, ..., c_N of f from M samples; c[n+N] is c_n.
func Coefficients(f func(float64) float64, M, N int) []complex128 {
	// region coefficients
	x := make([]float64, M)
	for j := range x {
		x[j] = f(2 * math.Pi * float64(j) / float64(M))
	}
	c := make([]complex128, 2*N+1)
	for n := -N; n <= N; n++ {
		var sum complex128
		for j := 0; j < M; j++ {
			// exp(-i n theta_j), with n j reduced modulo M
			m := ((n*j)%M + M) % M
			sum += complex(x[j], 0) * cmplx.Rect(1, -2*math.Pi*float64(m)/float64(M))
		}
		c[n+N] = sum / complex(float64(M), 0)
	}
	// endregion
	return c
}

// PartialSum returns S_N f(theta) for the coefficients c(n).
func PartialSum(c func(n int) complex128, N int, theta float64) complex128 {
	// region partialsum
	s := c(0)
	for n := 1; n <= N; n++ {
		s += c(n)*cmplx.Rect(1, float64(n)*theta) + c(-n)*cmplx.Rect(1, -float64(n)*theta)
	}
	// endregion
	return s
}

// dft returns X_n = (1/M) sum_j x_j exp(-2 pi i n j / M) for n = 0, ..., M-1,
// or the sum without 1/M and with exp(+2 pi i n j / M) when inverse is true.
func dft(x []complex128, inverse bool) []complex128 {
	M := len(x)
	sign, scale := -1.0, 1/float64(M)
	if inverse {
		sign, scale = 1.0, 1.0
	}
	X := make([]complex128, M)
	for n := 0; n < M; n++ {
		var sum complex128
		for j := 0; j < M; j++ {
			sum += x[j] * cmplx.Rect(1, sign*2*math.Pi*float64(n*j%M)/float64(M))
		}
		X[n] = sum * complex(scale, 0)
	}
	return X
}

// Convolve returns the samples of f * g at theta_j = 2 pi j / M.
func Convolve(f, g func(float64) float64, M int) []float64 {
	// region convolution
	x := make([]complex128, M)
	y := make([]complex128, M)
	for j := 0; j < M; j++ {
		theta := 2 * math.Pi * float64(j) / float64(M)
		x[j], y[j] = complex(f(theta), 0), complex(g(theta), 0)
	}
	a, b := dft(x, false), dft(y, false)
	for n := range a {
		a[n] *= b[n] // the coefficient of f * g is the product
	}
	h := dft(a, true)
	out := make([]float64, M)
	for j := range out {
		out[j] = real(h[j])
	}
	// endregion
	return out
}

// Square is the square wave: 1 on (0, pi), -1 on (pi, 2 pi), 0 at 0 and pi.
func Square(theta float64) float64 {
	t := math.Mod(theta, 2*math.Pi)
	if t < 0 {
		t += 2 * math.Pi
	}
	switch {
	case t == 0 || t == math.Pi:
		return 0
	case t < math.Pi:
		return 1
	}
	return -1
}

// Triangle is the triangle wave |theta| on [-pi, pi], extended with period 2 pi.
func Triangle(theta float64) float64 {
	t := math.Mod(theta+math.Pi, 2*math.Pi)
	if t < 0 {
		t += 2 * math.Pi
	}
	return math.Abs(t - math.Pi)
}

// TriangleCoeff is the coefficient of the triangle wave: pi/2 for n = 0,
// -2/(pi n^2) for odd n and 0 for even n != 0.
func TriangleCoeff(n int) complex128 {
	switch {
	case n == 0:
		return complex(math.Pi/2, 0)
	case n%2 == 0:
		return 0
	}
	return complex(-2/(math.Pi*float64(n*n)), 0)
}
