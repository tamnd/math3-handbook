// Package winding computes the degree of a closed polygon in the plane minus
// the origin (G5 Chapter 2) in two ways. Steps adds the angle steps of the
// edges, seen from the origin (alg:fgrp-winding). Crossings counts the signed
// crossings of the positive x axis (alg:fgrp-crossing). The tests check that
// the two counts agree.
package winding

import (
	"errors"
	"math"
)

// Point is a point of the plane.
type Point struct{ X, Y float64 }

// ErrOrigin reports a polygon with an edge through the origin. Its degree is
// not defined.
var ErrOrigin = errors.New("winding: an edge passes through the origin")

// throughOrigin reports whether the segment from p to q contains the origin:
// the two ends are on one line through the origin and not on the same side.
// The test on the line allows a rounding error of 1e-12 relative to the
// lengths, so that a vertex computed as (cos pi, sin pi) counts as (-1, 0).
func throughOrigin(p, q Point) bool {
	cross := p.X*q.Y - p.Y*q.X
	return math.Abs(cross) <= 1e-12*math.Hypot(p.X, p.Y)*math.Hypot(q.X, q.Y) && p.X*q.X+p.Y*q.Y <= 0
}

// Step is the angle in (-pi, pi) through which the point turns, seen from
// the origin, when it moves along the segment from p to q. The segment must
// miss the origin.
func Step(p, q Point) float64 {
	return math.Atan2(p.X*q.Y-p.Y*q.X, p.X*q.X+p.Y*q.Y)
}

// Steps returns the degree of the closed polygon v[0], v[1], ..., v[n-1],
// v[0] by alg:fgrp-winding, and the sum of its angle steps.
func Steps(v []Point) (int, float64, error) {
	// region steps
	sum := 0.0
	for i := range v {
		p, q := v[i], v[(i+1)%len(v)]
		if throughOrigin(p, q) {
			return 0, 0, ErrOrigin
		}
		sum += Step(p, q) // in (-pi, pi), since the edge misses 0
	}
	return int(math.Round(sum / (2 * math.Pi))), sum, nil
	// endregion
}

// Crossings returns the degree of the closed polygon v by alg:fgrp-crossing:
// an edge that crosses the positive x axis upwards counts +1, and one that
// crosses it downwards counts -1. An end on the axis counts as above it, so a
// vertex on the axis is counted once.
func Crossings(v []Point) (int, error) {
	up, down, err := Signs(v)
	return up - down, err
}

// Signs returns the numbers of upward and downward crossings of the positive
// x axis by the edges of the closed polygon v.
func Signs(v []Point) (up, down int, err error) {
	// region crossings
	for i := range v {
		p, q := v[i], v[(i+1)%len(v)]
		if throughOrigin(p, q) {
			return 0, 0, ErrOrigin
		}
		rise := p.Y < 0 && q.Y >= 0
		fall := p.Y >= 0 && q.Y < 0
		if !rise && !fall {
			continue
		}
		x := p.X + (0-p.Y)*(q.X-p.X)/(q.Y-p.Y) // where the edge meets y = 0
		if x > 0 && rise {
			up++
		} else if x > 0 && fall {
			down++
		}
	}
	return up, down, nil
	// endregion
}

// Power returns the polygon with the m vertices (cos 2 pi k n/m, sin 2 pi k n/m)
// for k = 0, ..., m-1. It follows the loop z -> z^n of the circle, and its
// degree is n when m > 2|n|.
func Power(n, m int) []Point {
	v := make([]Point, m)
	for k := range v {
		a := 2 * math.Pi * float64(k*n) / float64(m)
		v[k] = Point{math.Cos(a), math.Sin(a)}
	}
	return v
}

// Rotate returns the polygon v turned by the angle a about the origin.
func Rotate(v []Point, a float64) []Point {
	c, s := math.Cos(a), math.Sin(a)
	w := make([]Point, len(v))
	for i, p := range v {
		w[i] = Point{c*p.X - s*p.Y, s*p.X + c*p.Y}
	}
	return w
}

// Star returns the regular star polygon {m/s}: the m points at the angles
// 2 pi k s/m, with the centre at the origin. The pentagram is Star(5, 2).
func Star(m, s int) []Point {
	return Power(s, m)
}
