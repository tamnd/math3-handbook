// Package lineint computes line integrals of vector fields in the plane
// along curves that are given by a formula or only by sample points
// (N2, Chapter 12).
package lineint

import "math"

// Vec is a point or a vector of the plane.
type Vec struct{ X, Y float64 }

// Field is a vector field of the plane.
type Field func(p Vec) Vec

// Simpson returns the line integral of f along the curve gamma on [a, b],
// with the velocity dgamma, by the composite Simpson rule on n intervals
// (n even). The integrand is f(gamma(t)) . gamma'(t).
func Simpson(f Field, gamma, dgamma func(t float64) Vec, a, b float64, n int) float64 {
	// region simpson
	g := func(t float64) float64 {
		F, v := f(gamma(t)), dgamma(t)
		return F.X*v.X + F.Y*v.Y
	}
	h := (b - a) / float64(n)
	s := g(a) + g(b)
	for k := 1; k < n; k++ {
		w := 2.0
		if k%2 == 1 {
			w = 4
		}
		s += w * g(a+float64(k)*h)
	}
	return s * h / 3
	// endregion
}

// Polyline returns an estimate of the line integral of f along a curve
// that is known only by its sample points p[0], ..., p[m]: the sum of
// f(midpoint) . (p[k+1] - p[k]) over the chords.
func Polyline(f Field, p []Vec) float64 {
	// region polyline
	s := 0.0
	for k := 0; k+1 < len(p); k++ {
		d := Vec{p[k+1].X - p[k].X, p[k+1].Y - p[k].Y}
		m := Vec{(p[k].X + p[k+1].X) / 2, (p[k].Y + p[k+1].Y) / 2}
		F := f(m)
		s += F.X*d.X + F.Y*d.Y
	}
	return s
	// endregion
}

// Angle returns the angle field around c: (-(y - c_y), x - c_x) / |p - c|^2.
func Angle(c Vec) Field {
	return func(p Vec) Vec {
		x, y := p.X-c.X, p.Y-c.Y
		r2 := x*x + y*y
		return Vec{-y / r2, x / r2}
	}
}

// Winding returns the winding number of the closed polyline p around c,
// as the line integral of the angle field divided by 2 pi.
func Winding(p []Vec, c Vec) float64 {
	return Polyline(Angle(c), p) / (2 * math.Pi)
}
