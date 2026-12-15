// Package buffon simulates Buffon's needle, an example of P1 Chapter 1.
//
// Parallel lines lie at distance d apart, and a needle of length l <= d falls on
// them at random. The needle crosses a line with probability 2l/(pi d), so the
// fraction of crossings gives an estimate of pi.
package buffon

import (
	"math"
	"math/rand/v2"
)

// Direction returns the sine of a uniform random angle in [0, pi/2].
// It takes a uniform point (u, v) of the unit square until the point lies in
// the quarter disc u^2 + v^2 <= 1, so the program does not use pi to draw it.
func Direction(rng *rand.Rand) float64 {
	for {
		u, v := rng.Float64(), rng.Float64()
		r2 := u*u + v*v
		if r2 > 0 && r2 <= 1 {
			return v / math.Sqrt(r2)
		}
	}
}

// Crosses reports whether a needle of length l crosses a line, when its centre
// lies at distance x from the nearest line and the sine of its angle with the
// lines is s.
func Crosses(x, s, l float64) bool {
	return x <= l/2*s
}

// Drop drops n needles of length l on lines at distance d and returns the
// number of needles that cross a line.
func Drop(rng *rand.Rand, n int, l, d float64) int {
	hits := 0
	// region drop
	for i := 0; i < n; i++ {
		x := d / 2 * rng.Float64() // distance of the centre to the nearest line
		s := Direction(rng)        // sine of the angle with the lines
		if Crosses(x, s, l) {
			hits++
		}
	}
	// endregion
	return hits
}

// EstimatePi returns the estimate 2 l n / (d hits) of pi from hits crossings
// among n needles. It returns +Inf when no needle crosses.
func EstimatePi(hits, n int, l, d float64) float64 {
	if hits == 0 {
		return math.Inf(1)
	}
	return 2 * l * float64(n) / (d * float64(hits))
}
