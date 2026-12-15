// Package arclength computes the length of a curve in two ways, by the
// length of an inscribed polygon and by Simpson's rule for the integral of
// the speed, as in N2 Chapter 3 (alg:arc-length).
package arclength

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/N1/quadrature"
)

// dist returns the Euclidean distance between the points x and y of R^n.
func dist(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		d := y[i] - x[i]
		s += d * d
	}
	return math.Sqrt(s)
}

// PolygonLength returns the length of the polygon inscribed in gamma with
// corners at the m+1 equally spaced times a, a+h, ..., b, where h = (b-a)/m.
func PolygonLength(gamma func(float64) []float64, a, b float64, m int) float64 {
	// region polygon
	h := (b - a) / float64(m)
	p := 0.0
	x := gamma(a)
	for i := 1; i <= m; i++ {
		y := gamma(a + float64(i)*h)
		p += dist(x, y)
		x = y
	}
	return p
	// endregion
}

// SimpsonLength returns Simpson's rule with an even number m of panels for
// the integral of the speed v over [a, b].
func SimpsonLength(speed func(float64) float64, a, b float64, m int) float64 {
	return quadrature.Simpson(speed, a, b, m)
}
