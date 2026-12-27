// Package layers solves boundary value problems for Laplace's equation in the
// plane by integral equations on a closed curve. It belongs to volume N24,
// Chapter 5.
//
// A Curve is a closed C^2 curve with a parameter of period 2 pi that runs in
// the positive direction. Curve.Nodes puts n nodes on it, for the trapezoid
// rule in the parameter. Dirichlet is Algorithm alg:layr-dirichlet and Neumann
// solves the problem with given normal derivatives. Capacity, Equilibrium and
// Spectrum belong to Sections 5.7 and 5.8. All curves here are analytic, and
// the errors of the rules are not bounded by the programs.
package layers

import "math"

// A Curve has the point P(t), the derivative D(t) and the second derivative
// E(t), each with the period 2 pi. The inside is on the left.
type Curve struct {
	P, D, E func(t float64) (x, y float64)
}

// Ellipse returns the curve (a cos t, b sin t).
func Ellipse(a, b float64) Curve {
	return Curve{
		P: func(t float64) (float64, float64) { return a * math.Cos(t), b * math.Sin(t) },
		D: func(t float64) (float64, float64) { return -a * math.Sin(t), b * math.Cos(t) },
		E: func(t float64) (float64, float64) { return -a * math.Cos(t), -b * math.Sin(t) },
	}
}

// Polar returns the curve r(t) (cos t, sin t), from r and its two derivatives.
func Polar(r, dr, ddr func(t float64) float64) Curve {
	return Curve{
		P: func(t float64) (float64, float64) {
			s, c := math.Sincos(t)
			return r(t) * c, r(t) * s
		},
		D: func(t float64) (float64, float64) {
			s, c := math.Sincos(t)
			return dr(t)*c - r(t)*s, dr(t)*s + r(t)*c
		},
		E: func(t float64) (float64, float64) {
			s, c := math.Sincos(t)
			return (ddr(t)-r(t))*c - 2*dr(t)*s, (ddr(t)-r(t))*s + 2*dr(t)*c
		},
	}
}

// Star returns the curve with r(t) = 1 + e cos(kt), for |e| < 1.
func Star(e float64, k int) Curve {
	m := float64(k)
	return Polar(
		func(t float64) float64 { return 1 + e*math.Cos(m*t) },
		func(t float64) float64 { return -e * m * math.Sin(m*t) },
		func(t float64) float64 { return -e * m * m * math.Cos(m*t) })
}

// Scale returns the curve sP.
func (c Curve) Scale(s float64) Curve {
	by := func(f func(float64) (float64, float64)) func(float64) (float64, float64) {
		return func(t float64) (float64, float64) {
			x, y := f(t)
			return s * x, s * y
		}
	}
	return Curve{by(c.P), by(c.D), by(c.E)}
}

// Nodes holds n points of a curve with equal steps 2 pi/n of the parameter:
// the point (X, Y), the outer unit normal (NX, NY), the speed |P'|, the
// curvature Kappa and the weight W = 2 pi |P'|/n of the trapezoid rule.
type Nodes struct {
	X, Y, NX, NY, Speed, Kappa, W []float64
}

// Nodes returns the n nodes with the parameters 2 pi j/n.
func (c Curve) Nodes(n int) Nodes {
	var q Nodes
	h := 2 * math.Pi / float64(n)
	for j := range n {
		t := h * float64(j)
		x, y := c.P(t)
		dx, dy := c.D(t)
		ex, ey := c.E(t)
		s := math.Hypot(dx, dy)
		q.X, q.Y = append(q.X, x), append(q.Y, y)
		q.NX, q.NY = append(q.NX, dy/s), append(q.NY, -dx/s)
		q.Speed = append(q.Speed, s)
		q.Kappa = append(q.Kappa, (dx*ey-dy*ex)/(s*s*s))
		q.W = append(q.W, h*s)
	}
	return q
}
