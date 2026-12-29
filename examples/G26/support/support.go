// Package support computes with convex polygons through their support
// functions, as in G26 Chapter 2.
//
// A convex polygon is a slice of its corners in counterclockwise order,
// with no three consecutive corners on a line. Support returns the support
// function, Sum adds two polygons by the merge of their edges, Hausdorff
// returns the exact Hausdorff distance of two polygons, and SupportIntegral
// integrates the support function over the circle, which gives the
// perimeter.
package support

import (
	"math"
	"sort"
)

// Point is a point or a vector of the plane.
type Point struct{ X, Y float64 }

// Add returns p + q.
func (p Point) Add(q Point) Point { return Point{p.X + q.X, p.Y + q.Y} }

// Sub returns p - q.
func (p Point) Sub(q Point) Point { return Point{p.X - q.X, p.Y - q.Y} }

// Dot returns the inner product of p and q.
func (p Point) Dot(q Point) float64 { return p.X*q.X + p.Y*q.Y }

// Cross returns the third coordinate of the cross product of p and q.
func (p Point) Cross(q Point) float64 { return p.X*q.Y - p.Y*q.X }

// Norm returns the length of p.
func (p Point) Norm() float64 { return math.Hypot(p.X, p.Y) }

// Dir returns the unit vector (cos t, sin t).
func Dir(t float64) Point { return Point{math.Cos(t), math.Sin(t)} }

// region support
// Support returns h_P(u), the largest value of <y, u> over the corners y
// of P. A linear function has the same maximum on the polygon as on its
// corners.
func Support(P []Point, u Point) float64 {
	h := math.Inf(-1)
	for _, y := range P {
		h = math.Max(h, y.Dot(u))
	}
	return h
}

// endregion

// Area returns the area of P by the shoelace formula.
func Area(P []Point) float64 {
	a := 0.0
	for i := range P {
		a += P[i].Cross(P[(i+1)%len(P)])
	}
	return a / 2
}

// Perimeter returns the sum of the edge lengths of P.
func Perimeter(P []Point) float64 {
	s := 0.0
	for i := range P {
		s += P[(i+1)%len(P)].Sub(P[i]).Norm()
	}
	return s
}

// lowest returns the index of the corner with the least y, and among
// these the least x. The merge of edges starts there.
func lowest(P []Point) int {
	k := 0
	for i, p := range P {
		if p.Y < P[k].Y || (p.Y == P[k].Y && p.X < P[k].X) {
			k = i
		}
	}
	return k
}

// region sum
// Sum returns the Minkowski sum of the convex polygons P and Q. From the
// lowest corner of each, the edges of P and Q are taken in the order of
// their directions; an edge of the sum is an edge of P, an edge of Q, or
// the sum of two parallel edges.
func Sum(P, Q []Point) []Point {
	i, j := lowest(P), lowest(Q)
	n, m := len(P), len(Q)
	edge := func(R []Point, k int) Point {
		return R[(k+1)%len(R)].Sub(R[k%len(R)])
	}
	out := []Point{P[i].Add(Q[j])}
	for a, b := 0, 0; a < n || b < m; {
		var e Point
		switch c := edge(P, i+a).Cross(edge(Q, j+b)); {
		case b == m || (a < n && c > 0):
			e, a = edge(P, i+a), a+1
		case a == n || c < 0:
			e, b = edge(Q, j+b), b+1
		default: // parallel edges
			e = edge(P, i+a).Add(edge(Q, j+b))
			a, b = a+1, b+1
		}
		out = append(out, out[len(out)-1].Add(e))
	}
	return out[:len(out)-1]
}

// endregion

// distToPolygon returns the distance from x to the convex polygon P,
// which is 0 for points of P.
func distToPolygon(x Point, P []Point) float64 {
	inside := true
	d := math.Inf(1)
	for i := range P {
		a, b := P[i], P[(i+1)%len(P)]
		e := b.Sub(a)
		if e.Cross(x.Sub(a)) < 0 {
			inside = false
		}
		t := math.Max(0, math.Min(1, x.Sub(a).Dot(e)/e.Dot(e)))
		d = math.Min(d, x.Sub(a.Add(Point{t * e.X, t * e.Y})).Norm())
	}
	if inside {
		return 0
	}
	return d
}

// region hausdorff
// Hausdorff returns the Hausdorff distance of the convex polygons P and Q.
// The distance to a convex set is a convex function, so its largest value
// on a polygon is taken at a corner.
func Hausdorff(P, Q []Point) float64 {
	d := 0.0
	for _, x := range P {
		d = math.Max(d, distToPolygon(x, Q))
	}
	for _, y := range Q {
		d = math.Max(d, distToPolygon(y, P))
	}
	return d
}

// endregion

// outerAngle returns the angle in [0, 2 pi) of the outer normal of the
// edge from a to b of a counterclockwise polygon.
func outerAngle(a, b Point) float64 {
	e := b.Sub(a)
	t := math.Atan2(-e.X, e.Y)
	if t < 0 {
		t += 2 * math.Pi
	}
	return t
}

// region perimeter
// SupportIntegral returns the integral of h_P(cos t, sin t) over
// 0 <= t <= 2 pi. Corner y is the maximizer for t between the outer
// normals of its two edges, and there the integrand y_1 cos t + y_2 sin t
// has an exact primitive.
func SupportIntegral(P []Point) float64 {
	n := len(P)
	s := 0.0
	for i := range P {
		a := outerAngle(P[(i+n-1)%n], P[i])
		b := outerAngle(P[i], P[(i+1)%n])
		if b < a {
			b += 2 * math.Pi
		}
		y := P[i]
		s += y.X*(math.Sin(b)-math.Sin(a)) - y.Y*(math.Cos(b)-math.Cos(a))
	}
	return s
}

// endregion

// RegularPolygon returns the regular m-gon with circumradius r about the
// origin, with a corner at (r, 0).
func RegularPolygon(m int, r float64) []Point {
	P := make([]Point, m)
	for k := range P {
		P[k] = Dir(2 * math.Pi * float64(k) / float64(m))
		P[k] = Point{r * P[k].X, r * P[k].Y}
	}
	return P
}

// Reuleaux returns the support function of the Reuleaux triangle of width
// 1 with the corners p_k = Dir(pi/2 + 2 pi k/3)/sqrt 3. The circle is cut
// into six arcs of length pi/3. On the arc around the direction of p_k
// the support function is <p_k, u>; on the arc around the direction of
// -p_k it is <p_k, u> + 1, from the arc of radius 1 about p_k.
func Reuleaux(t float64) float64 {
	u := Dir(t)
	h := math.Inf(-1)
	for k := 0; k < 3; k++ {
		c := math.Pi/2 + 2*math.Pi*float64(k)/3
		p := Dir(c)
		p = Point{p.X / math.Sqrt(3), p.Y / math.Sqrt(3)}
		v := p.Dot(u)
		if math.Cos(t-(c+math.Pi)) >= math.Cos(math.Pi/6) {
			v++
		}
		h = math.Max(h, v)
	}
	return h
}

// Integrate returns the midpoint sum of f over [0, 2 pi] with n points.
func Integrate(f func(float64) float64, n int) float64 {
	s := 0.0
	dt := 2 * math.Pi / float64(n)
	for k := 0; k < n; k++ {
		s += f((float64(k) + 0.5) * dt)
	}
	return s * dt
}

// SupportDistance returns the largest value of |f - g| at n equally spaced
// directions. For support functions f and g this is a lower bound for the
// Hausdorff distance of the two bodies, and it is exact when the largest
// difference is taken at one of the directions.
func SupportDistance(f, g func(float64) float64, n int) float64 {
	d := 0.0
	for k := 0; k < n; k++ {
		t := 2 * math.Pi * float64(k) / float64(n)
		d = math.Max(d, math.Abs(f(t)-g(t)))
	}
	return d
}

// sortCCW puts the points of P in counterclockwise order about their mean.
// The tests use it to compare corner sets.
func sortCCW(P []Point) {
	var c Point
	for _, p := range P {
		c = c.Add(p)
	}
	c = Point{c.X / float64(len(P)), c.Y / float64(len(P))}
	sort.Slice(P, func(i, j int) bool {
		a, b := P[i].Sub(c), P[j].Sub(c)
		return math.Atan2(a.Y, a.X) < math.Atan2(b.Y, b.X)
	})
}
