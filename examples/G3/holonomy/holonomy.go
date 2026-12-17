// Package holonomy moves a tangent vector parallel along a closed curve on a surface and measures the angle by
// which it comes back turned (G3 Chapter 9, alg:lgb-holonomy). The local Gauss-Bonnet theorem says that this
// angle is the integral of the Gauss curvature over the region inside the curve, up to a multiple of 2 pi.
package holonomy

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/G3/surface"
)

// Vec is a vector of R^3.
type Vec = surface.Vec

// Piece is a smooth curve t -> (u(t), v(t)), 0 <= t <= 1, in the domain of a patch. A closed curve with corners
// is a list of pieces, each starting where the one before ends.
type Piece func(t float64) (u, v float64)

// region transport

// normal returns the unit normal x_u x x_v / |x_u x x_v| of x at the point c(t) of the piece c.
func normal(x surface.Patch, c Piece, t, h float64) Vec {
	u, v := c(t)
	n, _, _ := surface.Normal(x, u, v, h, 0)
	return n
}

// rate returns w' = -<w, N'> N at the parameter t of the piece c, the equation of a parallel field along a curve
// on a surface: the derivative of a parallel field is normal to the surface. N' comes from central differences
// with the step h.
func rate(x surface.Patch, c Piece, t float64, w Vec, h float64) Vec {
	n := normal(x, c, t, h)
	dn := normal(x, c, t+h, h).Sub(normal(x, c, t-h, h)).Scale(1 / (2 * h))
	return n.Scale(-w.Dot(dn))
}

// Transport moves the tangent vector w along the pieces of a closed curve on x, with n steps of the classical
// Runge-Kutta method on each piece. After each step it takes away the normal part of w and restores the length,
// which the exact solution keeps. It returns the vector at the end of the last piece.
func Transport(x surface.Patch, pieces []Piece, w Vec, n int, h float64) Vec {
	length := w.Norm()
	dt := 1 / float64(n)
	for _, c := range pieces {
		for i := 0; i < n; i++ {
			t := float64(i) * dt
			k1 := rate(x, c, t, w, h)
			k2 := rate(x, c, t+dt/2, w.Add(k1.Scale(dt/2)), h)
			k3 := rate(x, c, t+dt/2, w.Add(k2.Scale(dt/2)), h)
			k4 := rate(x, c, t+dt, w.Add(k3.Scale(dt)), h)
			w = w.Add(k1.Add(k2.Scale(2)).Add(k3.Scale(2)).Add(k4).Scale(dt / 6))
			nn := normal(x, c, t+dt, h)
			w = w.Sub(nn.Scale(w.Dot(nn)))
			w = w.Scale(length / w.Norm())
		}
	}
	return w
}

// Holonomy returns the angle in (-pi, pi] by which parallel transport along the closed curve turns the unit
// vector x_u/|x_u| at its start, measured in the tangent plane with the orientation of x_u x x_v.
func Holonomy(x surface.Patch, pieces []Piece, n int, h float64) float64 {
	u, v := pieces[0](0)
	xu, _ := surface.Partials(x, u, v, h)
	w0 := xu.Scale(1 / xu.Norm())
	w1 := Transport(x, pieces, w0, n, h)
	nn := normal(x, pieces[0], 0, h)
	return math.Atan2(nn.Dot(w0.Cross(w1)), w0.Dot(w1))
}

// endregion

// Wrap returns the number in (-pi, pi] that differs from a by a multiple of 2 pi.
func Wrap(a float64) float64 {
	a = math.Mod(a+math.Pi, 2*math.Pi)
	if a <= 0 {
		a += 2 * math.Pi
	}
	return a - math.Pi
}

// Rectangle returns the boundary of [u0, u1] x [v0, v1] as four pieces, run counterclockwise in the (u, v) plane.
func Rectangle(u0, u1, v0, v1 float64) []Piece {
	return []Piece{
		func(t float64) (float64, float64) { return u0 + t*(u1-u0), v0 },
		func(t float64) (float64, float64) { return u1, v0 + t*(v1-v0) },
		func(t float64) (float64, float64) { return u1 - t*(u1-u0), v1 },
		func(t float64) (float64, float64) { return u0, v1 - t*(v1-v0) },
	}
}

// Circle returns the circle of radius r about (u0, v0) in the (u, v) plane as one piece, run counterclockwise.
func Circle(u0, v0, r float64) []Piece {
	return []Piece{func(t float64) (float64, float64) {
		return u0 + r*math.Cos(2*math.Pi*t), v0 + r*math.Sin(2*math.Pi*t)
	}}
}
