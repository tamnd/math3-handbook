// Package intersection counts intersections modulo 2 with exact arithmetic,
// for Chapter 3 of volume G9: the crossings of a ray with a triangle mesh, and
// the crossings of two closed polygons on the torus.
package intersection

import "errors"

// Vec is a vector of space with integer coordinates. Rational points with a
// common denominator become integer points after a change of the unit, and no
// answer of this package depends on the unit.
type Vec [3]int64

// Limit bounds the size of the coordinates of the points. Below it no
// product in this file is larger than an int64 can hold.
const Limit = 1 << 19

// Triangle holds the three corners of a triangle.
type Triangle [3]Vec

// Mesh is a list of triangles.
type Mesh []Triangle

// ErrOnMesh says that the point lies on a triangle of the mesh.
var ErrOnMesh = errors.New("intersection: the point lies on the mesh")

// ErrSize says that a coordinate is larger than Limit.
var ErrSize = errors.New("intersection: a coordinate is too large")

func (a Vec) sub(b Vec) Vec { return Vec{a[0] - b[0], a[1] - b[1], a[2] - b[2]} }

func (a Vec) dot(b Vec) int64 { return a[0]*b[0] + a[1]*b[1] + a[2]*b[2] }

func (a Vec) cross(b Vec) Vec {
	return Vec{a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]}
}

func (a Vec) fits() bool {
	for _, x := range a {
		if x > Limit || x < -Limit {
			return false
		}
	}
	return true
}

func sign(x int64) int {
	switch {
	case x > 0:
		return 1
	case x < 0:
		return -1
	}
	return 0
}

// region ray
// side returns the sign of det(a, b, v) for the direction v = (1, e, e*e),
// for all small e > 0. With n = a x b the determinant is n0 + n1 e + n2 e e,
// so the first coordinate of n that is not 0 decides.
func side(a, b Vec) int {
	for _, x := range a.cross(b) {
		if x != 0 {
			return sign(x)
		}
	}
	return 0
}

// crossed reports whether the ray from the origin in the direction
// (1, e, e*e) crosses the triangle abc, for all small e > 0.
func crossed(a, b, c Vec) bool {
	d := sign(a.cross(b).dot(c))
	return d != 0 && side(a, b) == d && side(b, c) == d && side(c, a) == d
}

// Inside returns the number modulo 2 of the triangles that the ray from y
// crosses. For a closed mesh this is the winding number modulo 2 at y.
func (m Mesh) Inside(y Vec) (bool, error) {
	odd := false
	for _, t := range m {
		if !(y.fits() && t[0].fits() && t[1].fits() && t[2].fits()) {
			return false, ErrSize
		}
		a, b, c := t[0].sub(y), t[1].sub(y), t[2].sub(y)
		if onTriangle(a, b, c) {
			return false, ErrOnMesh
		}
		if crossed(a, b, c) {
			odd = !odd
		}
	}
	return odd, nil
}

// endregion

// onTriangle reports whether the origin lies in the closed triangle abc.
func onTriangle(a, b, c Vec) bool {
	if a.cross(b).dot(c) != 0 {
		return false
	}
	// The origin lies in the plane of the triangle, so the three products
	// below are multiples of the normal n.
	n := b.sub(a).cross(c.sub(a))
	for i, x := range n {
		if x != 0 {
			s := sign(x)
			return s*sign(a.cross(b)[i]) >= 0 && s*sign(b.cross(c)[i]) >= 0 && s*sign(c.cross(a)[i]) >= 0
		}
	}
	return false
}

// Closed reports whether each edge lies on an even number of triangles, and
// each triangle has three corners that are not on one line.
func (m Mesh) Closed() bool {
	count := map[[2]Vec]int{}
	for _, t := range m {
		if t[1].sub(t[0]).cross(t[2].sub(t[0])) == (Vec{}) {
			return false
		}
		for i := range t {
			p, q := t[i], t[(i+1)%3]
			if less(q, p) {
				p, q = q, p
			}
			count[[2]Vec{p, q}]++
		}
	}
	for _, k := range count {
		if k%2 != 0 {
			return false
		}
	}
	return true
}

func less(p, q Vec) bool {
	for i := range p {
		if p[i] != q[i] {
			return p[i] < q[i]
		}
	}
	return false
}
