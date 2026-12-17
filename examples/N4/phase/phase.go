// Package phase draws and measures phase portraits of an autonomous system
// x' = f(x) in the plane (N4 Chapter 11). Index computes the index of a
// closed polygon with respect to the field by adding the turning angles of
// the field along it (alg:phpl-index). Orbit and Portrait follow solutions
// with the classical Runge-Kutta method of Chapter 1 and stop them near an
// equilibrium or at the frame (alg:phpl-portrait). A field is an rk.Field
// that does not use its time argument.
package phase

import (
	"errors"
	"math"

	"github.com/tamnd/math3-handbook/examples/N4/rk"
)

// ErrZero reports that the field vanishes at a vertex of the polygon.
var ErrZero = errors.New("phase: the field vanishes at a vertex")

// ErrCoarse reports that the field turns by more than MaxTurn between two
// neighbouring vertices, so the polygon is too coarse to trust the sum.
var ErrCoarse = errors.New("phase: the field turns too fast; use more vertices")

// MaxTurn is the largest turning angle accepted between two vertices.
const MaxTurn = math.Pi / 2

// Index returns the index of the closed polygon with the vertices pts (the
// last vertex is joined to the first) with respect to the field f: the sum
// of the turning angles of f from each vertex to the next, divided by 2 pi.
// The result is an integer up to rounding when the polygon is fine enough.
func Index(f rk.Field, pts [][2]float64) (float64, error) {
	// region index
	n := len(pts)
	total := 0.0
	for k := 0; k < n; k++ {
		a := f(0, pts[k][:])
		b := f(0, pts[(k+1)%n][:])
		if a[0] == 0 && a[1] == 0 {
			return 0, ErrZero
		}
		cross := a[0]*b[1] - a[1]*b[0]
		dot := a[0]*b[0] + a[1]*b[1]
		turn := math.Atan2(cross, dot)
		if math.Abs(turn) > MaxTurn {
			return 0, ErrCoarse
		}
		total += turn
	}
	return total / (2 * math.Pi), nil
	// endregion
}

// Circle returns n points on the circle of radius r about c, counterclockwise.
func Circle(c [2]float64, r float64, n int) [][2]float64 {
	pts := make([][2]float64, n)
	for k := range pts {
		s := 2 * math.Pi * float64(k) / float64(n)
		pts[k] = [2]float64{c[0] + r*math.Cos(s), c[1] + r*math.Sin(s)}
	}
	return pts
}

// Box is the frame [X0, X1] x [Y0, Y1] of a portrait.
type Box struct{ X0, X1, Y0, Y1 float64 }

// Contains reports whether p lies in the frame.
func (b Box) Contains(p []float64) bool {
	return p[0] >= b.X0 && p[0] <= b.X1 && p[1] >= b.Y0 && p[1] <= b.Y1
}

// Orbit follows the solution from p with at most n steps of size h (h < 0
// goes backward in time). It stops before a step when the speed |f| is
// below eps, which happens near an equilibrium, and after a step that leaves
// the frame. It returns the points inside the frame, p first.
func Orbit(f rk.Field, p [2]float64, h float64, n int, b Box, eps float64) [][2]float64 {
	// region orbit
	pts := [][2]float64{p}
	y := []float64{p[0], p[1]}
	for k := 0; k < n; k++ {
		v := f(0, y)
		if math.Hypot(v[0], v[1]) < eps {
			break // near an equilibrium
		}
		y = rk.RK4(f, 0, y, h)
		if !b.Contains(y) {
			break // left the frame
		}
		pts = append(pts, [2]float64{y[0], y[1]})
	}
	return pts
	// endregion
}

// Portrait follows the orbits through an nx by ny grid of points of the
// frame, backward and forward, and returns each orbit as one polyline in
// the direction of time.
func Portrait(f rk.Field, b Box, nx, ny int, h float64, n int, eps float64) [][][2]float64 {
	// region portrait
	var out [][][2]float64
	for i := 0; i < nx; i++ {
		for j := 0; j < ny; j++ {
			p := [2]float64{
				b.X0 + (b.X1-b.X0)*(float64(i)+0.5)/float64(nx),
				b.Y0 + (b.Y1-b.Y0)*(float64(j)+0.5)/float64(ny),
			}
			back := Orbit(f, p, -h, n, b, eps)
			fwd := Orbit(f, p, h, n, b, eps)
			line := make([][2]float64, 0, len(back)+len(fwd)-1)
			for k := len(back) - 1; k >= 0; k-- {
				line = append(line, back[k])
			}
			out = append(out, append(line, fwd[1:]...))
		}
	}
	return out
	// endregion
}
