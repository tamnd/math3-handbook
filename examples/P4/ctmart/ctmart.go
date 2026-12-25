// Package ctmart simulates Brownian motion at its exit times, its passage
// times and its last zero, with the exact law of a crossing between two times
// of the grid.
package ctmart

import (
	"math"
	"math/rand/v2"
)

// Phi is the distribution function of N(0, 1).
func Phi(x float64) float64 { return math.Erfc(-x/math.Sqrt2) / 2 }

// ExitProb is the probability that B(t) + mu t leaves (-b, a) at a.
func ExitProb(mu, a, b float64) float64 {
	if mu == 0 {
		return b / (a + b)
	}
	return math.Expm1(2*mu*b) / (math.Exp(2*mu*b) - math.Exp(-2*mu*a))
}

// ExitMean is the mean time at which B(t) + mu t leaves (-b, a).
func ExitMean(mu, a, b float64) float64 {
	if mu == 0 {
		return a * b
	}
	return ((a+b)*ExitProb(mu, a, b) - b) / mu
}

// region crosses

// Crosses decides whether a path that moves from x to y in the time h, both
// below the level a, reaches a on the way.
func Crosses(rng *rand.Rand, x, y, a, h float64) bool {
	return rng.Float64() < math.Exp(-2*(a-x)*(a-y)/h)
}

// endregion

// region exit

// Exit follows B(t) + mu t in steps of length h until it leaves (-b, a). It
// returns the end of the last step, and whether the path left at a.
func Exit(rng *rand.Rand, mu, a, b, h float64) (t float64, top bool) {
	for x := 0.0; ; {
		y := x + mu*h + math.Sqrt(h)*rng.NormFloat64()
		t += h
		if y >= a || y > -b && Crosses(rng, x, y, a, h) {
			return t, true
		}
		if y <= -b || Crosses(rng, -x, -y, b, h) {
			return t, false
		}
		x = y
	}
}

// endregion

// region passage

// Passage returns the first k <= n for which a Brownian path reaches the
// level a > 0 in the step from (k-1)h to kh, and 0 if there is none. With
// bridge = false it looks only at the times of the grid.
func Passage(rng *rand.Rand, a, h float64, n int, bridge bool) int {
	x := 0.0
	for k := 1; k <= n; k++ {
		y := x + math.Sqrt(h)*rng.NormFloat64()
		if y >= a || bridge && Crosses(rng, x, y, a, h) {
			return k
		}
		x = y
	}
	return 0
}

// endregion

// region last

// LastZero cuts [0, 1] into n steps and returns the number k of the last step,
// from (k-1)/n to k/n, in which a Brownian path has a zero.
func LastZero(rng *rand.Rand, n int) (last int) {
	h := 1 / float64(n)
	x := 0.0
	for k := 1; k <= n; k++ {
		y := x + math.Sqrt(h)*rng.NormFloat64()
		if x*y <= 0 || Crosses(rng, -math.Abs(x), -math.Abs(y), 0, h) {
			last = k
		}
		x = y
	}
	return last
}

// endregion
