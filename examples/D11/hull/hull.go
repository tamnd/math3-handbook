// Package hull holds the programs of D11, Chapter 10: the convex hull of a finite set of points by Andrew's
// monotone chain, and a simulation of the windmill of IMO 2011, Problem 2. The text quotes the regions named
// chain, in the function Hull, and step, in the function Windmill.
package hull

import (
	"math"
	"sort"
)

// Point is a point of the plane with integer coordinates.
type Point struct {
	X, Y int64
}

// Cross is twice the signed area of the triangle o, a, b. It is positive when the turn o -> a -> b is to the left
// (counter-clockwise), negative when it is to the right, and zero when the three points are on one line.
func Cross(o, a, b Point) int64 {
	return (a.X-o.X)*(b.Y-o.Y) - (a.Y-o.Y)*(b.X-o.X)
}

// Hull is the list of corners of the convex hull of pts, in counter-clockwise order, starting from the point with
// the least x (and the least y among those). Points inside the hull or inside an edge are not corners.
//
// Sort the points by x, then by y. The lower chain goes from left to right and keeps only left turns: a new point
// removes the last kept points while they make a turn that is not to the left. The upper chain does the same from
// right to left. Each point enters and leaves a chain at most once, so the work after the sort is linear.
func Hull(pts []Point) []Point {
	p := append([]Point(nil), pts...)
	sort.Slice(p, func(i, j int) bool {
		if p[i].X != p[j].X {
			return p[i].X < p[j].X
		}
		return p[i].Y < p[j].Y
	})
	q := p[:0]
	for i, a := range p {
		if i == 0 || a != p[i-1] {
			q = append(q, a)
		}
	}
	p = q
	if len(p) < 3 {
		return p
	}
	// region chain
	var h []Point
	for _, a := range p {
		for len(h) >= 2 && Cross(h[len(h)-2], h[len(h)-1], a) <= 0 {
			h = h[:len(h)-1]
		}
		h = append(h, a)
	}
	lower := len(h) + 1
	for i := len(p) - 2; i >= 0; i-- {
		a := p[i]
		for len(h) >= lower && Cross(h[len(h)-2], h[len(h)-1], a) <= 0 {
			h = h[:len(h)-1]
		}
		h = append(h, a)
	}
	// endregion
	return h[:len(h)-1]
}

// Left is the number of points of pts, other than pts[pivot], that lie strictly to the left of the line through
// pts[pivot] with direction angle theta.
func Left(pts []Point, pivot int, theta float64) int {
	dx, dy := math.Cos(theta), math.Sin(theta)
	c := 0
	for i, a := range pts {
		if i == pivot {
			continue
		}
		if dx*float64(a.Y-pts[pivot].Y)-dy*float64(a.X-pts[pivot].X) > 0 {
			c++
		}
	}
	return c
}

// Windmill runs the windmill on pts, which must have no three points on one line. The line starts through
// pts[start] with direction angle theta and turns clockwise about the pivot. When it meets another point, that
// point becomes the pivot. The run stops after the line has turned through the angle turn. The result lists the
// pivots in order, starting with start.
func Windmill(pts []Point, start int, theta, turn float64) []int {
	pivots := []int{start}
	p, done := start, 0.0
	for {
		// region step
		next, best := -1, math.Inf(1)
		for i, a := range pts {
			if i == p {
				continue
			}
			phi := math.Atan2(float64(a.Y-pts[p].Y), float64(a.X-pts[p].X))
			d := math.Mod(theta-phi, math.Pi)
			if d < 0 {
				d += math.Pi
			}
			if d < 1e-12 {
				d += math.Pi
			}
			if d < best {
				next, best = i, d
			}
		}
		// endregion
		if next < 0 || done+best > turn {
			return pivots
		}
		done += best
		theta -= best
		p = next
		pivots = append(pivots, p)
	}
}
