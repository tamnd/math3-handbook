// Package surface computes the partial derivatives, the unit normal and the area element of a parametrized
// surface by central differences, tests a patch for regularity on a rectangle (G3 Chapter 3, alg:rsf-surface),
// and builds a triangle mesh of a patch with its area (alg:rsf-mesh).
package surface

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/G3/frenet"
)

// Vec is a vector of R^3, the type of package frenet.
type Vec = frenet.Vec

// Patch is a map x of an open set of the plane into R^3.
type Patch func(u, v float64) Vec

// region normal

// Partials returns central difference approximations of x_u and x_v at (u, v) with the step h. The errors are
// of order h^2.
func Partials(x Patch, u, v, h float64) (xu, xv Vec) {
	xu = x(u+h, v).Sub(x(u-h, v)).Scale(1 / (2 * h))
	xv = x(u, v+h).Sub(x(u, v-h)).Scale(1 / (2 * h))
	return xu, xv
}

// Normal returns the unit normal x_u x x_v / |x_u x x_v| at (u, v) and the area element |x_u x x_v|. The third
// result is false when the area element is at most eps, so that x is not regular there to this tolerance.
func Normal(x Patch, u, v, h, eps float64) (Vec, float64, bool) {
	xu, xv := Partials(x, u, v, h)
	c := xu.Cross(xv)
	a := c.Norm()
	if a <= eps {
		return Vec{}, a, false
	}
	return c.Scale(1 / a), a, true
}

// endregion

// region regular

// MinAreaElement returns the least area element |x_u x x_v| on the grid of (nu+1)(nv+1) points of the rectangle
// [u0, u1] x [v0, v1], and a point (u, v) of the grid where it is reached. A value near 0 warns that the patch is
// not regular near that point.
func MinAreaElement(x Patch, u0, u1, v0, v1 float64, nu, nv int, h float64) (float64, float64, float64) {
	best, bu, bv := math.Inf(1), u0, v0
	for i := 0; i <= nu; i++ {
		u := u0 + (u1-u0)*float64(i)/float64(nu)
		for j := 0; j <= nv; j++ {
			v := v0 + (v1-v0)*float64(j)/float64(nv)
			_, a, _ := Normal(x, u, v, h, 0)
			if a < best {
				best, bu, bv = a, u, v
			}
		}
	}
	return best, bu, bv
}

// endregion

// region mesh

// Mesh is a grid of points of a patch: P[i][j] = x(u_i, v_j) with u_i and v_j equally spaced.
type Mesh struct {
	P [][]Vec
}

// Grid samples x on the grid of (nu+1)(nv+1) points of the rectangle [u0, u1] x [v0, v1].
func Grid(x Patch, u0, u1, v0, v1 float64, nu, nv int) Mesh {
	p := make([][]Vec, nu+1)
	for i := range p {
		u := u0 + (u1-u0)*float64(i)/float64(nu)
		p[i] = make([]Vec, nv+1)
		for j := range p[i] {
			p[i][j] = x(u, v0+(v1-v0)*float64(j)/float64(nv))
		}
	}
	return Mesh{P: p}
}

// triangle returns the area of the triangle a, b, c.
func triangle(a, b, c Vec) float64 {
	return b.Sub(a).Cross(c.Sub(a)).Norm() / 2
}

// Area returns the area of the mesh: each cell of the grid is cut along a diagonal into two triangles, and the
// areas of the triangles are added.
func (m Mesh) Area() float64 {
	s := 0.0
	for i := 0; i+1 < len(m.P); i++ {
		for j := 0; j+1 < len(m.P[i]); j++ {
			a, b, c, d := m.P[i][j], m.P[i+1][j], m.P[i+1][j+1], m.P[i][j+1]
			s += triangle(a, b, c) + triangle(a, c, d)
		}
	}
	return s
}

// endregion

// MinSeparation returns the least distance between the images of two grid points whose parameters differ by at
// least delta in the max norm. A value near 0 shows two distant parameters with nearly the same image, so that
// the patch is close to not being one to one.
func MinSeparation(x Patch, u0, u1, v0, v1 float64, nu, nv int, delta float64) float64 {
	type sample struct {
		u, v float64
		p    Vec
	}
	var s []sample
	for i := 0; i <= nu; i++ {
		u := u0 + (u1-u0)*float64(i)/float64(nu)
		for j := 0; j <= nv; j++ {
			v := v0 + (v1-v0)*float64(j)/float64(nv)
			s = append(s, sample{u, v, x(u, v)})
		}
	}
	best := math.Inf(1)
	for i := range s {
		for k := i + 1; k < len(s); k++ {
			if math.Max(math.Abs(s[i].u-s[k].u), math.Abs(s[i].v-s[k].v)) < delta {
				continue
			}
			if d := s[i].p.Sub(s[k].p).Norm(); d < best {
				best = d
			}
		}
	}
	return best
}

// Sphere is the chart of the unit sphere by longitude u and latitude v.
func Sphere(u, v float64) Vec {
	return Vec{math.Cos(v) * math.Cos(u), math.Cos(v) * math.Sin(u), math.Sin(v)}
}

// Torus returns the torus with the radius a of the centre circle and the radius r of the tube.
func Torus(a, r float64) Patch {
	return func(u, v float64) Vec {
		return Vec{(a + r*math.Cos(v)) * math.Cos(u), (a + r*math.Cos(v)) * math.Sin(u), r * math.Sin(v)}
	}
}

// Enneper is Enneper's surface (u - u^3/3 + u v^2, v - v^3/3 + v u^2, u^2 - v^2).
func Enneper(u, v float64) Vec {
	return Vec{u - u*u*u/3 + u*v*v, v - v*v*v/3 + v*u*u, u*u - v*v}
}
