package growth

import (
	"math"
	"math/cmplx"
)

// region delay
// Delay integrates x'(t) = F(x(t), x(t - tau)) for t in [0, steps*h] with
// the start x = phi on [-tau, 0], by RK4 with the step h = tau/m. A delayed
// value at a half step comes from the cubic Hermite interpolation of the
// two nearest grid values and their slopes.
func Delay(F func(x, xd float64) float64, phi func(t float64) float64, tau float64, m, steps int) []float64 {
	h := tau / float64(m)
	x := make([]float64, steps+1)
	d := make([]float64, steps+1)
	x[0] = phi(0)
	at := func(i int) float64 { // x(ih)
		if i < 0 {
			return phi(float64(i) * h)
		}
		return x[i]
	}
	mid := func(i int) float64 { // x(ih + h/2)
		if i < 0 {
			return phi((float64(i) + 0.5) * h)
		}
		return (x[i]+x[i+1])/2 + h*(d[i]-d[i+1])/8
	}
	for i := range steps {
		j := i - m
		d[i] = F(x[i], at(j))
		xm := mid(j)
		k2 := F(x[i]+h/2*d[i], xm)
		k3 := F(x[i]+h/2*k2, xm)
		k4 := F(x[i]+h*k3, at(j+1))
		x[i+1] = x[i] + h/6*(d[i]+2*k2+2*k3+k4)
	}
	return x
}

// endregion

// Hutchinson returns the right side of N' = alpha N (1 - N(t-1)), the delay equation
// with K = 1 and tau = 1, so that alpha = r tau.
func Hutchinson(alpha float64) func(x, xd float64) float64 {
	return func(x, xd float64) float64 { return alpha * x * (1 - xd) }
}

// RightmostRoot returns the root of z + a e^{-z} = 0 with the largest real part.
// For a < 1/e it is real and found by bisection on [-1, 0], and for a = 1/e it is
// the double root -1. For a > 1/e it is the root with imaginary part in (0, pi),
// found by Newton's method.
func RightmostRoot(a float64) complex128 {
	if a == 1/math.E {
		return -1
	}
	if a < 1/math.E {
		g := func(x float64) float64 { return x + a*math.Exp(-x) }
		return complex(Bisect(g, -1, 0), 0)
	}
	z := complex(math.Log(a)/2, math.Pi/2)
	for range 100 {
		g := z + complex(a, 0)*cmplx.Exp(-z)
		dg := 1 - complex(a, 0)*cmplx.Exp(-z)
		z -= g / dg
	}
	return z
}
