// Package flow computes the flow of an autonomous system x' = f(x) in the
// plane: the time-t map phi_t on a grid of initial points (N4 Chapter 3,
// alg:exu-flow-grid). Each orbit is followed by the classical Runge-Kutta
// method of Chapter 1 with a fixed step. A point whose orbit leaves the disc
// of radius R before the time t is marked as escaped, since its maximal
// solution may blow up before t.
package flow

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/N4/rk"
)

// Map returns phi_t(p), computed with n steps of size t/n (t may be
// negative), and ok = false if the orbit leaves the disc of radius r first.
func Map(f rk.Field, t float64, p []float64, n int, r float64) (q []float64, ok bool) {
	// region map
	h := t / float64(n)
	q = append([]float64(nil), p...)
	for k := 0; k < n; k++ {
		q = rk.RK4(f, float64(k)*h, q, h)
		if norm(q) > r || math.IsNaN(norm(q)) {
			return q, false
		}
	}
	return q, true
	// endregion
}

// Point is an initial point of the grid with its image under phi_t.
type Point struct {
	X, Y   float64 // the initial point
	PX, PY float64 // its image phi_t(X, Y), if OK
	OK     bool    // false if the orbit escaped
}

// Grid returns phi_t at the points (x0 + i dx, y0 + j dy) for i < nx and
// j < ny, with dx = (x1 - x0)/(nx - 1) and dy = (y1 - y0)/(ny - 1).
func Grid(f rk.Field, t, x0, x1 float64, nx int, y0, y1 float64, ny int, n int, r float64) []Point {
	// region grid
	out := make([]Point, 0, nx*ny)
	for i := 0; i < nx; i++ {
		x := x0 + (x1-x0)*float64(i)/float64(nx-1)
		for j := 0; j < ny; j++ {
			y := y0 + (y1-y0)*float64(j)/float64(ny-1)
			q, ok := Map(f, t, []float64{x, y}, n, r)
			out = append(out, Point{X: x, Y: y, PX: q[0], PY: q[1], OK: ok})
		}
	}
	return out
	// endregion
}

func norm(q []float64) float64 {
	return math.Hypot(q[0], q[1])
}
