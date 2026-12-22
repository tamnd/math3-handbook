package ztransform

import "math"

// Section is the recursion y[n] = B[0]x[n] + B[1]x[n−1] + B[2]x[n−2] + A[0]y[n−1] + A[1]y[n−2].
type Section struct {
	B [3]float64
	A [2]float64
}

// bilinear2 returns the section of q/(s² + ps + q) under s = (z − 1)/(z + 1).
func bilinear2(p, q float64) Section {
	d := 1 + p + q
	return Section{
		B: [3]float64{q / d, 2 * q / d, q / d},
		A: [2]float64{2 * (1 - q) / d, -(1 - p + q) / d},
	}
}

// Butterworth returns the low-pass filter of Butterworth of the order N whose gain is 1/√2 at the frequency ωc in
// radians per sample, as sections. An odd N gives one section of order 1.
func Butterworth(N int, wc float64) []Section {
	// region butterworth
	W := math.Tan(wc / 2)
	var sections []Section
	for k := 1; k <= N/2; k++ {
		theta := math.Pi * float64(2*k-1) / float64(2*N)
		sections = append(sections, bilinear2(2*W*math.Sin(theta), W*W))
	}
	if N%2 == 1 {
		g := W / (1 + W)
		sections = append(sections, Section{
			B: [3]float64{g, g, 0},
			A: [2]float64{(1 - W) / (1 + W), 0},
		})
	}
	return sections
	// endregion
}

// Chebyshev returns the low-pass filter with the squared gain 1/(1 + e²T_N(Ω/Ωc)²) for an even order N, a ripple in
// decibels, and the end ωc of the pass band in radians per sample.
func Chebyshev(N int, ripple, wc float64) []Section {
	W := math.Tan(wc / 2)
	e := math.Sqrt(math.Pow(10, ripple/10) - 1)
	mu := math.Asinh(1/e) / float64(N)
	var sections []Section
	for k := 1; k <= N/2; k++ {
		theta := math.Pi * float64(2*k-1) / float64(2*N)
		x, y := W*math.Sinh(mu)*math.Sin(theta), W*math.Cosh(mu)*math.Cos(theta)
		sections = append(sections, bilinear2(2*x, x*x+y*y))
	}
	for i := range sections[0].B {
		sections[0].B[i] /= math.Sqrt(1 + e*e)
	}
	return sections
}
