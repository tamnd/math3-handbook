package rng

import "math"

// RatioB is the half width sqrt(2/e) of the rectangle of the normal law in
// the ratio of uniforms.
var RatioB = math.Sqrt(2 / math.E)

// region ratio
// NormalRatio samples the standard normal law by the ratio of uniforms.
// The point (u, v) is uniform in (0, 1] x [-b, b] with b = sqrt(2/e), and
// it lies in C_h for h(x) = exp(-x^2/2) when v^2 <= -4 u^2 log u. It
// returns v/u and the number of rounds.
func NormalRatio(s Source) (float64, int) {
	rounds := 0
	for {
		rounds++
		u := UniformPos(s)
		v := RatioB * (2*Uniform(s) - 1)
		if v*v <= -4*u*u*math.Log(u) {
			return v / u, rounds
		}
	}
}

// endregion

// BoxMuller returns two independent standard normal numbers from two
// uniforms, by the method of Box and Muller (1958).
func BoxMuller(s Source) (float64, float64) {
	r := math.Sqrt(-2 * math.Log(UniformPos(s)))
	t := 2 * math.Pi * Uniform(s)
	return r * math.Cos(t), r * math.Sin(t)
}
