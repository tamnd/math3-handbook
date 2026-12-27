// Package girsanov simulates the changes of measure of Girsanov's theorem: the
// probability that Brownian motion with a drift reaches a level, by plain
// simulation and by the weights of Girsanov on paths without drift; the first
// passage time of Brownian motion with a drift, drawn by rejection from the
// passage time without drift; the quadratic functional of Cameron and Martin;
// and the estimator of a drift. It goes with Chapter 7 of volume P6,
// Stochastic Calculus.
//
// The generator is SplitMix64 with the Box-Muller transform, the same as in
// examples/P6/maxima, so that the figure programs of the chapter can draw the
// same paths.
package girsanov

import (
	"math"
)

// Source is a SplitMix64 generator.
type Source struct {
	state uint64
}

// NewSource returns a generator with the given seed.
func NewSource(seed uint64) *Source {
	return &Source{state: seed}
}

// Uint64 returns the next 64 random bits.
func (s *Source) Uint64() uint64 {
	s.state += 0x9e3779b97f4a7c15
	z := s.state
	z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9
	z = (z ^ (z >> 27)) * 0x94d049bb133111eb
	return z ^ (z >> 31)
}

// Uniform returns a number in the open interval (0, 1).
func (s *Source) Uniform() float64 {
	return (float64(s.Uint64()>>11) + 0.5) / (1 << 53)
}

// Normals returns two independent standard normal numbers by Box-Muller.
func (s *Source) Normals() (float64, float64) {
	u, v := s.Uniform(), s.Uniform()
	r := math.Sqrt(-2 * math.Log(u))
	return r * math.Cos(2*math.Pi*v), r * math.Sin(2*math.Pi*v)
}

// Path returns B at the points k t/steps, k = 0, ..., steps, for an even
// number of steps.
func (s *Source) Path(steps int, t float64) []float64 {
	b := make([]float64, steps+1)
	sd := math.Sqrt(t / float64(steps))
	for k := 1; k <= steps; k += 2 {
		z, w := s.Normals()
		b[k] = b[k-1] + sd*z
		if k+1 <= steps {
			b[k+1] = b[k] + sd*w
		}
	}
	return b
}

// MeanSE returns the sample mean of xs and its standard error.
func MeanSE(xs []float64) (mean, se float64) {
	var sum, sum2 float64
	for _, x := range xs {
		sum += x
		sum2 += x * x
	}
	n := float64(len(xs))
	mean = sum / n
	return mean, math.Sqrt((sum2/n - mean*mean) / (n - 1))
}

// Hit reports whether the path of X_t = B_t + mu t on [0, T] reaches a > 0.
// It draws X on a grid of an even number of steps and, on each step from x
// to y below a, it decides with the probability exp(-2 (a - x)(a - y)/h)
// that the bridge between them reaches a. A drift does not change the
// bridge, so the test is exact.
func Hit(s *Source, mu, a, T float64, steps int) bool {
	h := T / float64(steps)
	sd := math.Sqrt(h)
	x := 0.0
	// region plain
	for k := 0; k < steps; k += 2 {
		z, w := s.Normals()
		for _, g := range [2]float64{z, w} {
			y := x + mu*h + sd*g
			if y >= a || s.Uniform() < math.Exp(-2*(a-x)*(a-y)/h) {
				return true
			}
			x = y
		}
	}
	// endregion
	return false
}

// PlainSample returns the indicators of Hit for the given number of paths.
func PlainSample(s *Source, paths int, mu, a, T float64, steps int) []float64 {
	out := make([]float64, paths)
	for i := range out {
		if Hit(s, mu, a, T, steps) {
			out[i] = 1
		}
	}
	return out
}

// Weight returns the estimator of P(B + mu t reaches a by the time T) on a
// path without drift whose passage time of a is a^2/z^2, for a standard
// normal z: the weight exp(mu a - mu^2 tau/2) of Girsanov at tau if tau <= T,
// and 0 otherwise. T may be +Inf.
func Weight(z, mu, a, T float64) float64 {
	// region weights
	tau := a * a / (z * z)
	if tau > T {
		return 0
	}
	return math.Exp(mu*a - mu*mu*tau/2)
	// endregion
}

// WeightSample returns Weight for paths draws, two from each pair of normals.
func WeightSample(s *Source, paths int, mu, a, T float64) []float64 {
	out := make([]float64, paths)
	for i := 0; i < paths; i += 2 {
		z, w := s.Normals()
		out[i] = Weight(z, mu, a, T)
		if i+1 < paths {
			out[i+1] = Weight(w, mu, a, T)
		}
	}
	return out
}

// InverseGaussian draws the time at which B_t + mu t first reaches a > 0,
// for mu > 0. It proposes the passage time a^2/z^2 without drift and keeps it
// with the probability exp(-mu^2 tau/2), the weight of Girsanov divided by
// its bound e^{mu a}.
func InverseGaussian(s *Source, mu, a float64) float64 {
	// region ig
	for {
		z, _ := s.Normals()
		tau := a * a / (z * z)
		if s.Uniform() < math.Exp(-mu*mu*tau/2) {
			return tau
		}
	}
	// endregion
}

// Quadratic returns the trapezoid sum of B_s^2 over [0, 1] along one path of
// an even number of steps.
func Quadratic(s *Source, steps int) float64 {
	b := s.Path(steps, 1)
	h := 1 / float64(steps)
	var q float64
	for k := 1; k <= steps; k++ {
		q += (b[k-1]*b[k-1] + b[k]*b[k]) / 2 * h
	}
	return q
}

// QuadraticSample returns exp(c q) for the sums q of Quadratic on the given
// number of paths.
func QuadraticSample(s *Source, paths, steps int, c float64) []float64 {
	out := make([]float64, paths)
	for i := range out {
		out[i] = math.Exp(c * Quadratic(s, steps))
	}
	return out
}

// DriftEstimates returns X_T/T for paths draws of X_T = theta T + B_T.
func DriftEstimates(s *Source, paths int, theta, T float64) []float64 {
	out := make([]float64, paths)
	sd := math.Sqrt(T)
	for i := 0; i < paths; i += 2 {
		z, w := s.Normals()
		out[i] = (theta*T + sd*z) / T
		if i+1 < paths {
			out[i+1] = (theta*T + sd*w) / T
		}
	}
	return out
}

// Tail returns P(N > x) for a standard normal N.
func Tail(x float64) float64 {
	return math.Erfc(x/math.Sqrt2) / 2
}

// HitExact returns P(max_{s <= T} (B_s + mu s) >= a) for a > 0.
func HitExact(mu, a, T float64) float64 {
	r := math.Sqrt(T)
	return Tail((a-mu*T)/r) + math.Exp(2*mu*a)*Tail((a+mu*T)/r)
}
