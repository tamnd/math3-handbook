// Package index computes the integers of Chapter 4 of volume G9: linking
// numbers of space polygons and of smooth curves, and the winding number of a
// polynomial vector field on the boundary of a rectangle.
package index

import (
	"errors"
	"math"
)

// Vec is a vector of space with integer coordinates.
type Vec [3]int64

// Polygon is a closed polygon. Its sides go from each corner to the next one
// and from the last corner to the first one.
type Polygon []Vec

// Limit bounds the size of the coordinates of the corners. Below it no
// product in this file is larger than an int64 can hold.
const Limit = 1 << 19

// ErrMeet says that the two polygons have a common point.
var ErrMeet = errors.New("index: the polygons meet")

// ErrSize says that a coordinate is larger than Limit.
var ErrSize = errors.New("index: a coordinate is too large")

// ErrSide says that a side has the length 0.
var ErrSide = errors.New("index: two corners in a row are equal")

func (a Vec) sub(b Vec) Vec { return Vec{a[0] - b[0], a[1] - b[1], a[2] - b[2]} }

func (a Vec) dot(b Vec) int64 { return a[0]*b[0] + a[1]*b[1] + a[2]*b[2] }

func (a Vec) cross(b Vec) Vec {
	return Vec{a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]}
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

// region linking
// down returns the sign of the product w.(p x q) for the direction
// w = (e, e*e, -1), for all small e > 0.
func down(p, q Vec) int {
	n := p.cross(q)
	switch {
	case n[2] != 0:
		return -sign(n[2])
	case n[0] != 0:
		return sign(n[0])
	}
	return sign(n[1])
}

// crossing returns the sign with which the segment ab passes over the
// segment cd, seen from above, and 0 if it does not pass over it.
func crossing(a, b, c, d Vec) int {
	p := [4]Vec{c.sub(a), c.sub(b), d.sub(b), d.sub(a)}
	s := sign(p[0].cross(p[1]).dot(p[2]))
	for i := range p {
		if down(p[i], p[(i+1)%4]) != s {
			return 0
		}
	}
	return s
}

// Linking returns the linking number of two disjoint closed polygons.
func Linking(k, l Polygon) (int, error) {
	if err := check(k, l); err != nil {
		return 0, err
	}
	sum := 0
	for i, a := range k {
		for j, c := range l {
			sum += crossing(a, k[(i+1)%len(k)], c, l[(j+1)%len(l)])
		}
	}
	return sum, nil
}

// endregion

func check(k, l Polygon) error {
	for _, p := range []Polygon{k, l} {
		for i, a := range p {
			for _, x := range a {
				if x > Limit || x < -Limit {
					return ErrSize
				}
			}
			if a == p[(i+1)%len(p)] {
				return ErrSide
			}
		}
	}
	for i, a := range k {
		for j, c := range l {
			if meet(a, k[(i+1)%len(k)], c, l[(j+1)%len(l)]) {
				return ErrMeet
			}
		}
	}
	return nil
}

// meet reports whether the segments ab and cd have a common point.
func meet(a, b, c, d Vec) bool {
	u, v, r := b.sub(a), d.sub(c), c.sub(a)
	n := u.cross(v)
	if n != (Vec{}) {
		if n.dot(r) != 0 {
			return false
		}
		// a + s u = c + t v gives s n = r x v and t n = r x u.
		s, t := r.cross(v), r.cross(u)
		for i, x := range n {
			if x != 0 {
				return between(s[i], x) && between(t[i], x)
			}
		}
	}
	if r.cross(u) != (Vec{}) {
		return false
	}
	for i := range u {
		if u[i] != 0 {
			return max(min(a[i], b[i]), min(c[i], d[i])) <= min(max(a[i], b[i]), max(c[i], d[i]))
		}
	}
	return a == c
}

// between reports whether 0 <= x/y <= 1.
func between(x, y int64) bool {
	if y < 0 {
		x, y = -x, -y
	}
	return 0 <= x && x <= y
}

// Curve gives the point and the velocity of a closed curve with the period
// 2 pi.
type Curve func(t float64) (x, dx [3]float64)

// Gauss returns the value of the integral of Gauss by the trapezoidal rule
// with n points on each curve.
func Gauss(k, l Curve, n int) float64 {
	type sample struct{ x, dx [3]float64 }
	points := func(c Curve) []sample {
		out := make([]sample, n)
		for i := range out {
			out[i].x, out[i].dx = c(2 * math.Pi * float64(i) / float64(n))
		}
		return out
	}
	ks, ls := points(k), points(l)
	sum := 0.0
	for _, p := range ks {
		for _, q := range ls {
			r := [3]float64{p.x[0] - q.x[0], p.x[1] - q.x[1], p.x[2] - q.x[2]}
			det := r[0]*(p.dx[1]*q.dx[2]-p.dx[2]*q.dx[1]) +
				r[1]*(p.dx[2]*q.dx[0]-p.dx[0]*q.dx[2]) +
				r[2]*(p.dx[0]*q.dx[1]-p.dx[1]*q.dx[0])
			sum += det / math.Pow(r[0]*r[0]+r[1]*r[1]+r[2]*r[2], 1.5)
		}
	}
	h := 2 * math.Pi / float64(n)
	return sum * h * h / (4 * math.Pi)
}
