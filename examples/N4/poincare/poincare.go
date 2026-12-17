// Package poincare computes the Poincare map of a periodic orbit of an
// autonomous system x' = f(x) in the plane (N4 Chapter 12). A Section is a
// line p + s v that the field crosses. Return follows the solution from a
// point of the section with the classical Runge-Kutta method until it comes
// back to the section in the same direction, and lands on the section with
// the secant method (alg:pbt-poincare-map). Cycle finds a fixed point of
// the map, and Multiplier estimates its derivative there. A field is an
// rk.Field that does not use its time argument.
package poincare

import (
	"errors"
	"math"

	"github.com/tamnd/math3-handbook/examples/N4/rk"
)

// ErrNoReturn reports that the solution did not come back to the section
// within the allowed number of steps.
var ErrNoReturn = errors.New("poincare: no return to the section")

// ErrTangent reports that the field is parallel to the section at the start.
var ErrTangent = errors.New("poincare: the field is parallel to the section")

// ErrNoFixedPoint reports that the secant method for P(s) = s did not
// converge.
var ErrNoFixedPoint = errors.New("poincare: no fixed point found")

// Section is the line of the points P + s V, with V not zero.
type Section struct {
	P, V [2]float64
}

// Point returns P + s V.
func (c Section) Point(s float64) []float64 {
	return []float64{c.P[0] + s*c.V[0], c.P[1] + s*c.V[1]}
}

// side returns n . (x - P) for the normal n = (-V1, V0).
func (c Section) side(x []float64) float64 {
	return -c.V[1]*(x[0]-c.P[0]) + c.V[0]*(x[1]-c.P[1])
}

// coord returns the parameter s of the point of the line nearest to x.
func (c Section) coord(x []float64) float64 {
	vv := c.V[0]*c.V[0] + c.V[1]*c.V[1]
	return (c.V[0]*(x[0]-c.P[0]) + c.V[1]*(x[1]-c.P[1])) / vv
}

// Return follows the solution from the point with the parameter s with RK4
// steps of size h, at most maxSteps of them, until it crosses the section
// again in the direction in which it left. It returns the parameter of the
// crossing point and the time of the crossing.
func Return(f rk.Field, c Section, s, h float64, maxSteps int) (float64, float64, error) {
	// region return
	x := c.Point(s)
	fx := f(0, x)
	sigma := -c.V[1]*fx[0] + c.V[0]*fx[1]
	if sigma == 0 {
		return 0, 0, ErrTangent
	}
	sigma = math.Copysign(1, sigma)
	t := 0.0
	for k := 0; k < maxSteps; k++ {
		y := rk.RK4(f, 0, x, h)
		g0, g1 := sigma*c.side(x), sigma*c.side(y)
		if g0 < 0 && g1 >= 0 {
			// secant method for the step theta with side = 0
			a, b := 0.0, h
			ga, gb := g0, g1
			z := y
			for it := 0; it < 50 && math.Abs(gb) > 1e-14; it++ {
				th := b - gb*(b-a)/(gb-ga)
				z = rk.RK4(f, 0, x, th)
				a, ga = b, gb
				b, gb = th, sigma*c.side(z)
			}
			return c.coord(z), t + b, nil
		}
		x = y
		t += h
	}
	return 0, 0, ErrNoReturn
	// endregion
}

// Cycle looks for a fixed point of the Poincare map with the secant method,
// starting from s0 and s1. It returns the parameter of the fixed point and
// the period of the orbit through it.
func Cycle(f rk.Field, c Section, s0, s1, h float64, maxSteps int) (float64, float64, error) {
	p0, _, err := Return(f, c, s0, h, maxSteps)
	if err != nil {
		return 0, 0, err
	}
	g0 := p0 - s0
	for it := 0; it < 50; it++ {
		p1, t1, err := Return(f, c, s1, h, maxSteps)
		if err != nil {
			return 0, 0, err
		}
		g1 := p1 - s1
		if math.Abs(g1) < 1e-12 {
			return s1, t1, nil
		}
		if g1 == g0 {
			break
		}
		s0, s1, g0 = s1, s1-g1*(s1-s0)/(g1-g0), g1
	}
	return 0, 0, ErrNoFixedPoint
}

// Multiplier estimates P'(s) by the central difference with the step d.
func Multiplier(f rk.Field, c Section, s, d, h float64, maxSteps int) (float64, error) {
	a, _, err := Return(f, c, s+d, h, maxSteps)
	if err != nil {
		return 0, err
	}
	b, _, err := Return(f, c, s-d, h, maxSteps)
	if err != nil {
		return 0, err
	}
	return (a - b) / (2 * d), nil
}
