// Package weaksolutions simulates the weak solutions of Chapter 6 of volume
// P6, Stochastic Calculus: the Brownian motion that Tanaka's equation
// dX = sgn(X) dB builds from a given path X, the scheme of Euler and
// Maruyama for an equation with bounded coefficients, and Monte Carlo checks
// of the martingale problem.
//
// The generator is SplitMix64 with the Box-Muller transform, the same as in
// examples/P6/maxima, so that the figure programs of the chapter can draw
// the same paths.
package weaksolutions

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

// Increments returns an even number n of independent normal numbers with
// the mean 0 and the variance h, in the order of the generator.
func (s *Source) Increments(n int, h float64) []float64 {
	w := make([]float64, n)
	sd := math.Sqrt(h)
	for k := 0; k < n; k += 2 {
		z, y := s.Normals()
		w[k], w[k+1] = sd*z, sd*y
	}
	return w
}

// Path returns a Brownian path from 0 at the points k t/steps, k = 0, ...,
// steps, for an even number of steps.
func (s *Source) Path(steps int, t float64) []float64 {
	w := s.Increments(steps, t/float64(steps))
	x := make([]float64, steps+1)
	for k, d := range w {
		x[k+1] = x[k] + d
	}
	return x
}

// Sgn returns 1 for x > 0 and -1 for x <= 0.
func Sgn(x float64) float64 {
	if x > 0 {
		return 1
	}
	return -1
}

// TanakaB returns the left sums of B = int sgn(X) dX along a path x, one
// value for each point of the grid. Since sgn(X)^2 = 1, the pair (X, B)
// satisfies dX = sgn(X) dB.
func TanakaB(x []float64) []float64 {
	b := make([]float64, len(x))
	// region tanaka
	for k := 0; k+1 < len(x); k++ {
		b[k+1] = b[k] + Sgn(x[k])*(x[k+1]-x[k])
	}
	// endregion
	return b
}

// Coefficient is a drift or a diffusion coefficient of an equation in one
// dimension.
type Coefficient func(x float64) float64

// Euler returns the scheme of Euler and Maruyama for dX = b(X) dt +
// sigma(X) dB from x0, at the points k h for the increments w of B over
// the steps of length h.
func Euler(b, sigma Coefficient, x0, h float64, w []float64) []float64 {
	x := make([]float64, len(w)+1)
	x[0] = x0
	// region euler
	for k, dw := range w {
		x[k+1] = x[k] + b(x[k])*h + sigma(x[k])*dw
	}
	// endregion
	return x
}

// EulerEnds returns the values at time t of the scheme with the step t/steps
// on the given number of paths, for an even number of steps.
func EulerEnds(s *Source, b, sigma Coefficient, x0, t float64, steps, paths int) []float64 {
	h := t / float64(steps)
	out := make([]float64, paths)
	for i := range out {
		x := Euler(b, sigma, x0, h, s.Increments(steps, h))
		out[i] = x[steps]
	}
	return out
}

// Generator returns, on the given number of paths of the scheme from x0
// with the step t/steps, the value at time t of f(X_t) - f(x0) - int_0^t
// Lf(X_s) ds, where Lf = b Df + (1/2) sigma^2 DDf is given as lf (D is the
// derivative) and the integral is the left sum on the grid. The mean is near 0 when the law of
// X solves the martingale problem.
func Generator(s *Source, b, sigma, f, lf Coefficient, x0, t float64, steps, paths int) []float64 {
	h := t / float64(steps)
	out := make([]float64, paths)
	for i := range out {
		x := Euler(b, sigma, x0, h, s.Increments(steps, h))
		// region generator
		m := f(x[steps]) - f(x0)
		for k := 0; k < steps; k++ {
			m -= lf(x[k]) * h
		}
		// endregion
		out[i] = m
	}
	return out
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

// Moments returns the mean of xs, the mean of the squares, and the share of
// the values that are at most c.
func Moments(xs []float64, c float64) (m1, m2, below float64) {
	for _, x := range xs {
		m1 += x
		m2 += x * x
		if x <= c {
			below++
		}
	}
	n := float64(len(xs))
	return m1 / n, m2 / n, below / n
}
