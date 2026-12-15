// Package montecarlo estimates means and integrals by simulation, with error
// bars from Hoeffding's inequality, an example of P1 Chapter 10.
//
// A Monte Carlo estimate is the mean of n independent samples of a bounded
// random variable Y. By the strong law it converges to E[Y]. By Hoeffding's
// inequality, if Y takes values in [lo, hi], the interval
// mean +- (hi - lo) sqrt(ln(2/delta) / (2n)) contains E[Y] with probability at
// least 1 - delta.
package montecarlo

import (
	"math"
	"math/rand/v2"
)

// Estimate is the result of a Monte Carlo run.
type Estimate struct {
	N         int     // the number of samples
	Mean      float64 // the sample mean, the estimate of E[Y]
	HalfWidth float64 // the half width of the Hoeffding interval for the risk delta
	StdErr    float64 // the sample standard deviation divided by sqrt(N)
}

// Contains reports whether the Hoeffding interval of e contains x.
func (e Estimate) Contains(x float64) bool {
	return math.Abs(e.Mean-x) < e.HalfWidth
}

// HoeffdingHalfWidth returns (hi - lo) sqrt(ln(2/delta) / (2n)), the half width
// of the interval that has the risk delta for n samples in [lo, hi].
func HoeffdingHalfWidth(lo, hi float64, n int, delta float64) float64 {
	return (hi - lo) * math.Sqrt(math.Log(2/delta)/(2*float64(n)))
}

// Mean draws n >= 2 samples with draw, which must return values in [lo, hi],
// and returns their mean with a Hoeffding error bar for the risk delta.
func Mean(rng *rand.Rand, n int, draw func(*rand.Rand) float64, lo, hi, delta float64) Estimate {
	// region mean
	mean, m2 := 0.0, 0.0
	for i := 1; i <= n; i++ {
		y := draw(rng)
		d := y - mean
		mean += d / float64(i) // the mean of the first i samples
		m2 += d * (y - mean)   // the sum of squared deviations from it
	}
	half := HoeffdingHalfWidth(lo, hi, n, delta)
	// endregion
	sd := math.Sqrt(m2 / float64(n-1))
	return Estimate{N: n, Mean: mean, HalfWidth: half, StdErr: sd / math.Sqrt(float64(n))}
}

// Integrate estimates the integral of g over [a, b] from n uniform points. The
// function g must take values in [glo, ghi] on [a, b].
func Integrate(rng *rand.Rand, g func(float64) float64, a, b, glo, ghi float64, n int, delta float64) Estimate {
	// region integrate
	w := b - a
	draw := func(r *rand.Rand) float64 {
		return w * g(a+w*r.Float64()) // (b - a) g(U) with U uniform on [a, b]
	}
	return Mean(rng, n, draw, w*glo, w*ghi, delta)
	// endregion
}

// Pi estimates pi as 4 times the fraction of n uniform points of the unit
// square that fall in the quarter disc x^2 + y^2 <= 1.
func Pi(rng *rand.Rand, n int, delta float64) Estimate {
	// region pi
	draw := func(r *rand.Rand) float64 {
		x, y := r.Float64(), r.Float64()
		if x*x+y*y <= 1 {
			return 4
		}
		return 0
	}
	return Mean(rng, n, draw, 0, 4, delta)
	// endregion
}

// BallVolume estimates the volume of the unit ball in d dimensions as 2^d times
// the fraction of n uniform points of the cube [-1, 1]^d that fall in the ball.
func BallVolume(rng *rand.Rand, d, n int, delta float64) Estimate {
	cube := math.Pow(2, float64(d)) // the volume of the cube
	draw := func(r *rand.Rand) float64 {
		s := 0.0
		for range d {
			x := 2*r.Float64() - 1
			s += x * x
		}
		if s <= 1 {
			return cube
		}
		return 0
	}
	return Mean(rng, n, draw, 0, cube, delta)
}
