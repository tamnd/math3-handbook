// Package weak computes the examples of N7 Chapter 7: the pairings of a
// sequence of l^2 with a fixed vector, the empirical measures of an orbit of a
// rotation of the circle, and the extreme points of the convex hull of a
// finite set in the plane (alg:wtop-pairings, alg:wtop-empirical and
// alg:wtop-extreme).
//
// Pairings returns p_n = sum_k x(n, k) y_k for n = 1, ..., m, where x(n, k)
// is the coordinate k of the vector x_n and y has finitely many coordinates.
//
// Empirical returns c_k = (1/n) sum_{j < n} cos(2 pi k x_j) for k = 1, ..., m,
// where x_0 is given and x_{j+1} = x_j + theta modulo 1. These are the
// pairings of the empirical measure of the orbit with cos(2 pi k x).
//
// Hull returns the extreme points of the convex hull of a finite set of
// points, in counterclockwise order. It sorts the points and builds the lower
// and the upper chain of the boundary; a point that does not make a strict
// left turn is removed, so points inside an edge are not returned.
package weak

import (
	"math"
	"slices"
)

// Pairings returns the pairings of x_1, ..., x_m with y.
func Pairings(m int, y []float64, x func(n, k int) float64) []float64 {
	// region pairings
	p := make([]float64, m)
	for n := 1; n <= m; n++ {
		s := 0.0
		for k := 1; k <= len(y); k++ {
			s += x(n, k) * y[k-1]
		}
		p[n-1] = s
	}
	// endregion
	return p
}

// Empirical returns c_1, ..., c_m for the first n points of the orbit of x0
// under the rotation by theta.
func Empirical(m, n int, x0, theta float64) []float64 {
	// region empirical
	c := make([]float64, m)
	x := x0
	for j := 0; j < n; j++ {
		for k := 1; k <= m; k++ {
			c[k-1] += math.Cos(2 * math.Pi * float64(k) * x)
		}
		x += theta
		x -= math.Floor(x)
	}
	for k := range c {
		c[k] /= float64(n)
	}
	// endregion
	return c
}

// Point is a point of the plane.
type Point struct {
	X, Y float64
}

// cross returns the cross product of b - a and c - b, which is positive when
// a, b, c turn left.
func cross(a, b, c Point) float64 {
	return (b.X-a.X)*(c.Y-b.Y) - (b.Y-a.Y)*(c.X-b.X)
}

// Hull returns the extreme points of the convex hull of the given points,
// counterclockwise from the lowest of the leftmost points.
func Hull(points []Point) []Point {
	pts := slices.Clone(points)
	slices.SortFunc(pts, func(a, b Point) int {
		if a.X != b.X {
			if a.X < b.X {
				return -1
			}
			return 1
		}
		if a.Y < b.Y {
			return -1
		}
		if a.Y > b.Y {
			return 1
		}
		return 0
	})
	pts = slices.Compact(pts)
	if len(pts) <= 1 {
		return pts
	}
	// region hull
	chain := func(pts []Point) []Point {
		c := make([]Point, 0, len(pts))
		for _, q := range pts {
			for len(c) >= 2 && cross(c[len(c)-2], c[len(c)-1], q) <= 0 {
				c = c[:len(c)-1]
			}
			c = append(c, q)
		}
		return c
	}
	lower := chain(pts)
	slices.Reverse(pts)
	upper := chain(pts)
	hull := append(lower[:len(lower)-1], upper[:len(upper)-1]...)
	// endregion
	return hull
}
