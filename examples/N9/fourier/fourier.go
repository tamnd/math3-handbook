// Package fourier has the programs of N9, Chapter 11: the periodic solver
// for heat, waves and the Klein-Gordon equation (alg:pfs-spectral), and the
// weights in Wagner's formula for a fundamental solution (alg:pfs-wagner).
package fourier

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/N8/pde"
)

// Factors gives the two numbers by which the coefficients of the wave number
// k of the initial value and of the initial speed are multiplied at the time t.
type Factors func(k, t float64) (value, speed float64)

// Heat has the factors of u_t = u_xx. The initial speed is not used.
func Heat(k, t float64) (float64, float64) { return math.Exp(-k * k * t), 0 }

// Wave has the factors of u_tt = u_xx.
func Wave(k, t float64) (float64, float64) {
	if k == 0 {
		return 1, t
	}
	return math.Cos(k * t), math.Sin(k*t) / k
}

// region spectral

// Solve returns the samples of u at the time t for the samples g and h
// of the data over one period.
func Solve(g, h []complex128, period, t float64, f Factors) []complex128 {
	c, d := pde.Forward(g), pde.Forward(h)
	for j := range c {
		k := 2 * math.Pi * pde.Freq(j, len(c), period)
		a, b := f(k, t)
		c[j] = complex(a, 0)*c[j] + complex(b, 0)*d[j]
	}
	return pde.Backward(c)
}

// KleinGordon returns the factors of u_tt = u_xx - mu^2 u, mu > 0.
func KleinGordon(mu float64) Factors {
	return func(k, t float64) (float64, float64) {
		w := math.Hypot(k, mu)
		return math.Cos(w * t), math.Sin(w*t) / w
	}
}

// endregion

// region wagner

// Weights returns the numbers a_j, the product of 1/(x_j - x_l) over l != j.
func Weights(x []float64) []float64 {
	a := make([]float64, len(x))
	for j := range x {
		a[j] = 1
		for l := range x {
			if l != j {
				a[j] /= x[j] - x[l]
			}
		}
	}
	return a
}

// endregion

// Moment returns the sum of a_j x_j^q.
func Moment(a, x []float64, q int) float64 {
	s := 0.0
	for j := range a {
		s += a[j] * math.Pow(x[j], float64(q))
	}
	return s
}
