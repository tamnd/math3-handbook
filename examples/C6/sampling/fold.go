// Package sampling computes the examples of C6 Chapter 2: the frequency that
// is heard when a tone is sampled too slowly (alg:smpl-fold), the bits of a
// sigma-delta converter and the function made from them (alg:smpl-sigma-delta),
// and a band-limited function from samples at uneven times
// (alg:smpl-irregular). Smaller functions check the numbers of the text: the
// lost sample at twice the Nyquist rate, the rounding error with and without
// dither, and the change of a sampling rate by a fraction.
package sampling

import "math"

// Fold returns the frequency in [0, F/2] whose cosine has the same samples at
// the rate F as the cosine with frequency nu, and the sign of the sine.
func Fold(nu, F float64) (folded, sign float64) {
	// region fold
	r := nu - F*math.Floor(nu/F) // 0 <= r < F
	if r > F/2 {
		return F - r, -1
	}
	return r, 1
	// endregion
}

// Sinc returns sin(pi u)/(pi u), and 1 at u = 0.
func Sinc(u float64) float64 {
	if u == 0 {
		return 1
	}
	return math.Sin(math.Pi*u) / (math.Pi * u)
}

// LostSample returns the sum over 0 < |n| <= N of f(n) sinc(n/lambda),
// divided by lambda - 1. For a function band-limited to
// [-1/(2 lambda), 1/(2 lambda)] it tends to f(0).
func LostSample(f func(float64) float64, lambda float64, N int) float64 {
	s := 0.0
	for n := N; n > 0; n-- {
		x := float64(n)
		s += (f(x) + f(-x)) * Sinc(x/lambda)
	}
	return s / (lambda - 1)
}
