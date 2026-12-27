// Package squeezing computes with the objects in the proof of the
// non-squeezing theorem: shadows of images of balls, slow functions on a ball,
// the action of finite Fourier sums, and a closed orbit found in a space of loops.
package squeezing

import (
	"math"
	"math/cmplx"
)

// region shadow

// ShadowArea returns the area of the shadow on the (q1, p1) plane of the
// image of the unit ball of R^4 under p1 -> p1 + g(q1, q2).
func ShadowArea(g func(q1, q2 float64) float64, steps int) float64 {
	area, d := 0.0, 2/float64(steps)
	for i := 0; i < steps; i++ {
		q1 := -1 + (float64(i)+0.5)*d
		r := math.Sqrt(1 - q1*q1)
		lo, hi := math.Inf(1), math.Inf(-1)
		for j := 0; j <= steps; j++ {
			a := math.Pi * float64(j) / float64(steps)
			c := g(q1, r*math.Cos(a)) // the slice is an interval
			lo = min(lo, c-r*math.Sin(a))
			hi = max(hi, c+r*math.Sin(a))
		}
		area += (hi - lo) * d
	}
	return area
}

// endregion

// Step is the smooth step h: 0 for t <= 0, 1 for t >= 1, h(t)+h(1-t) = 1.
func Step(t float64) float64 {
	if t <= 0 {
		return 0
	}
	if t >= 1 {
		return 1
	}
	return 1 / (1 + math.Exp(1/t-1/(1-t)))
}

// StepSlope is the derivative of Step.
func StepSlope(t float64) float64 {
	if t <= 0 || t >= 1 {
		return 0
	}
	h := Step(t)
	return h * (1 - h) * (1/(t*t) + 1/((1-t)*(1-t)))
}

// Integral is the midpoint rule for f on [a, b].
func Integral(f func(float64) float64, a, b float64, steps int) float64 {
	s, d := 0.0, (b-a)/float64(steps)
	for i := 0; i < steps; i++ {
		s += f(a+(float64(i)+0.5)*d) * d
	}
	return s
}

// Frequency is -g'(u) for the slow function g with maximum m on the ball of
// area a, with steps of width w.
func Frequency(u, a, w, m float64) float64 {
	return m / (a - 3*w) * Step((u-w)/w) * Step((a-w-u)/w)
}

// Constants are the numbers chosen in the proof.
type Constants struct {
	L, C, S0, Beta, Nu, Rho2, Kappa float64
}

// Choose computes the constants from m, eps, delta and M.
func Choose(m, eps, delta, bigM float64) Constants {
	p := math.Pi + eps
	c := m/math.Pow(delta, 4) + 2*math.Pi
	nu := min(eps, 0.5, p/(bigM*bigM))
	return Constants{
		L: 2 * (m/p - 1), C: c, S0: math.Pi / (2 * c), Beta: math.Pi * math.Pi / (4 * c),
		Nu: nu, Rho2: p / nu, Kappa: min(2*eps, 2*math.Pi-2*eps, 2*p/(bigM*bigM)),
	}
}

// Growth is the function f of the extension: m for s <= 1, slope pi+eps for
// s >= 1+l, on the line (pi+eps)s from there on.
func Growth(s, m, eps float64) float64 {
	p := math.Pi + eps
	l := 2 * (m/p - 1)
	if s <= 1 {
		return m
	}
	if s >= 1+l {
		return p * s
	}
	return m + p*Integral(func(v float64) float64 { return Step((v - 1) / l) }, 1, s, 2000)
}

// region loops

// Loop holds the coefficients x_k of the sum of x_k exp(-2 pi i k t):
// Loop[j][k+N] belongs to the coordinate j and to |k| <= N.
type Loop [][]complex128

// Action is the integral of p dq, the sum of pi k |x_k|^2.
func (x Loop) Action() float64 {
	s := 0.0
	for _, c := range x {
		for i, v := range c {
			k := float64(i - len(c)/2)
			s += math.Pi * k * real(v*cmplx.Conj(v))
		}
	}
	return s
}

// Fourth is the integral of |x|^4, exact for more than 4N samples.
func (x Loop) Fourth(samples int) float64 {
	s := 0.0
	for i := 0; i < samples; i++ {
		r := 0.0
		for _, v := range x.At(float64(i) / float64(samples)) {
			r += real(v * cmplx.Conj(v))
		}
		s += r * r / float64(samples)
	}
	return s
}

// endregion

// At returns the point x(t).
func (x Loop) At(t float64) []complex128 {
	z := make([]complex128, len(x))
	for j, c := range x {
		for i, v := range c {
			k := float64(i - len(c)/2)
			z[j] += v * cmplx.Exp(complex(0, -2*math.Pi*k*t))
		}
	}
	return z
}

// NewLoop returns the zero loop with n coordinates and |k| <= N.
func NewLoop(n, bigN int) Loop {
	x := make(Loop, n)
	for j := range x {
		x[j] = make([]complex128, 2*bigN+1)
	}
	return x
}
