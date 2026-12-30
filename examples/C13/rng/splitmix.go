// Package rng holds the generators and samplers of Chapter 2 of C13,
// Monte Carlo Methods: a 64-bit generator, linear congruential generators
// with the count of their hyperplanes, inversion, rejection with a squeeze,
// the ratio of uniforms, the ziggurat, the gamma sampler of Marsaglia and
// Tsang, Gaussian vectors, points on the sphere, the Fisher-Yates shuffle,
// reservoir sampling and Poisson processes.
//
// Every sampler takes a Source, so a fixed seed gives a fixed stream.
package rng

import "math"

// Source gives independent uniform 64-bit words, or a good imitation.
type Source interface {
	Uint64() uint64
}

// SplitMix64 is the generator of Steele, Lea and Flood (2014), in the form
// that Vigna publishes at https://prng.di.unimi.it/splitmix64.c. Its state
// moves by an odd constant, and the output is a fixed bijection of the
// state, so it is a counter-based generator with the period 2^64.
type SplitMix64 struct {
	state uint64
}

// NewSplitMix64 returns the generator with the given seed.
func NewSplitMix64(seed uint64) *SplitMix64 {
	return &SplitMix64{state: seed}
}

// region splitmix
// Uint64 returns the next 64-bit word.
func (g *SplitMix64) Uint64() uint64 {
	g.state += 0x9e3779b97f4a7c15
	return Mix64(g.state)
}

// Mix64 is the output bijection of SplitMix64.
func Mix64(z uint64) uint64 {
	z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9
	z = (z ^ (z >> 27)) * 0x94d049bb133111eb
	return z ^ (z >> 31)
}

// Uniform returns 2^-53 floor(B / 2^11) for the next word B: one of the
// 2^53 numbers k 2^-53 with 0 <= k < 2^53, each with probability 2^-53.
func Uniform(s Source) float64 {
	return float64(s.Uint64()>>11) * 0x1p-53
}

// endregion

// UniformPos returns 1 - Uniform(s), a number in (0, 1].
func UniformPos(s Source) float64 {
	return 1 - Uniform(s)
}

// Below returns a uniform integer in {0, ..., n-1} for n >= 1. A word r is
// kept when r >= 2^64 mod n; the kept words fall into n classes of equal
// size, so r mod n is exactly uniform. A word is refused with probability
// less than n / 2^64.
func Below(s Source, n uint64) uint64 {
	t := -n % n // 2^64 mod n
	for {
		r := s.Uint64()
		if r >= t {
			return r % n
		}
	}
}

// Normal01 is the standard normal distribution function.
func Normal01(x float64) float64 {
	return 0.5 * math.Erfc(-x/math.Sqrt2)
}
