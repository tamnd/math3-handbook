// Package cplx draws the images of grid lines under a complex map and tests
// the Cauchy-Riemann equations with difference quotients, as in N5 Chapter 1
// (alg:hol-grid-image). A grid line is sampled finely, and the images of the
// samples form a polyline. Where the map is not finite, or where two images
// are far apart, the polyline is cut, so that a pole does not draw a long
// false segment.
package cplx

import (
	"math"
	"math/cmplx"
)

// Map is a function of one complex variable.
type Map func(z complex128) complex128

// Line is the image of one grid line: one or more polylines.
type Line [][]complex128

// finite reports whether w is a finite complex number.
func finite(w complex128) bool {
	return !cmplx.IsNaN(w) && !cmplx.IsInf(w)
}

// ImageOfSegment samples the segment from a to b at n+1 points and returns
// the images under f. The polyline is cut where f(z) is not finite or where
// two images are more than jump apart.
func ImageOfSegment(f Map, a, b complex128, n int, jump float64) Line {
	var out Line
	var cur []complex128
	// region sample
	for k := 0; k <= n; k++ {
		z := a + (b-a)*complex(float64(k)/float64(n), 0)
		w := f(z)
		if !finite(w) || (len(cur) > 0 && cmplx.Abs(w-cur[len(cur)-1]) > jump) {
			if len(cur) > 1 {
				out = append(out, cur)
			}
			cur = nil
			if !finite(w) {
				continue
			}
		}
		cur = append(cur, w)
	}
	// endregion
	if len(cur) > 1 {
		out = append(out, cur)
	}
	return out
}

// Grid returns the images of the vertical lines x = x0 + i(x1 - x0)/lines
// and the horizontal lines y = y0 + j(y1 - y0)/lines of the rectangle
// [x0, x1] x [y0, y1], for i, j = 0, ..., lines, each sampled at n+1 points.
func Grid(f Map, x0, x1, y0, y1 float64, lines, n int, jump float64) (vertical, horizontal []Line) {
	for i := 0; i <= lines; i++ {
		x := x0 + (x1-x0)*float64(i)/float64(lines)
		vertical = append(vertical, ImageOfSegment(f, complex(x, y0), complex(x, y1), n, jump))
		y := y0 + (y1-y0)*float64(i)/float64(lines)
		horizontal = append(horizontal, ImageOfSegment(f, complex(x0, y), complex(x1, y), n, jump))
	}
	return vertical, horizontal
}

// Partials holds the four partial derivatives of u = Re f and v = Im f.
type Partials struct {
	Ux, Uy, Vx, Vy float64
}

// PartialsAt computes the partial derivatives of Re f and Im f at z by
// central difference quotients with step h.
func PartialsAt(f Map, z complex128, h float64) Partials {
	// region partials
	dx := (f(z+complex(h, 0)) - f(z-complex(h, 0))) / complex(2*h, 0)
	dy := (f(z+complex(0, h)) - f(z-complex(0, h))) / complex(2*h, 0)
	return Partials{Ux: real(dx), Vx: imag(dx), Uy: real(dy), Vy: imag(dy)}
	// endregion
}

// Defect is |u_x - v_y| + |u_y + v_x|. It is zero exactly when the
// Cauchy-Riemann equations hold.
func (p Partials) Defect() float64 {
	return math.Abs(p.Ux-p.Vy) + math.Abs(p.Uy+p.Vx)
}

// Derivative is the complex number u_x + i v_x, which is f'(z) when f is
// complex differentiable at z.
func (p Partials) Derivative() complex128 {
	return complex(p.Ux, p.Vx)
}

// Jacobian is the determinant u_x v_y - u_y v_x of the real derivative.
func (p Partials) Jacobian() float64 {
	return p.Ux*p.Vy - p.Uy*p.Vx
}
