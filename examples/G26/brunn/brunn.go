// Package brunn checks the numbers of G26 Chapter 5, on the inequality of
// Brunn and Minkowski.
//
// It works with boxes, with unions of intervals, with convex polygons in the
// plane and with convex polytopes in space that are given by their corners.
// SectionArea returns the area of a plane section of a polytope, Clip cuts a
// polygon by a half-plane, and GrunbaumRatio finds the smallest part of a
// polygon that a line through its centroid cuts off. SimplexDifference
// measures the difference body of the standard simplex on a grid.
package brunn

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

// Scale returns c p.
func (p Point) Scale(c float64) Point { return Point{c * p.X, c * p.Y} }

// Dot returns the inner product of p and q.
func (p Point) Dot(q Point) float64 { return p.X*q.X + p.Y*q.Y }

// Cross returns the third coordinate of the cross product of p and q.
func (p Point) Cross(q Point) float64 { return p.X*q.Y - p.Y*q.X }

// region boxes
// BoxSum returns the volumes of two boxes with sides a[i] and b[i] and of
// their sum, which is the box with sides a[i] + b[i].
func BoxSum(a, b []float64) (va, vb, vsum float64) {
	va, vb, vsum = 1, 1, 1
	for i := range a {
		va *= a[i]
		vb *= b[i]
		vsum *= a[i] + b[i]
	}
	return va, vb, vsum
}

// endregion

// IntervalUnion returns the total length of a union of closed intervals,
// each given as a pair {left, right}.
func IntervalUnion(iv [][2]float64) float64 {
	s := append([][2]float64(nil), iv...)
	sort.Slice(s, func(i, j int) bool { return s[i][0] < s[j][0] })
	total, lo, hi := 0.0, math.Inf(-1), math.Inf(-1)
	for _, I := range s {
		if I[0] > hi {
			if hi > lo {
				total += hi - lo
			}
			lo, hi = I[0], I[1]
		} else if I[1] > hi {
			hi = I[1]
		}
	}
	if hi > lo {
		total += hi - lo
	}
	return total
}

// IntervalSum returns the intervals I + J of two unions of intervals.
func IntervalSum(A, B [][2]float64) [][2]float64 {
	var out [][2]float64
	for _, I := range A {
		for _, J := range B {
			out = append(out, [2]float64{I[0] + J[0], I[1] + J[1]})
		}
	}
	return out
}

// Area returns the area of a polygon with corners in counterclockwise
// order, by the shoelace formula.
func Area(P []Point) float64 {
	a := 0.0
	for i := range P {
		a += P[i].Cross(P[(i+1)%len(P)])
	}
	return a / 2
}

// Hull returns the convex hull of a finite set of points, counterclockwise,
// by Andrew's monotone chain.
func Hull(pts []Point) []Point {
	P := append([]Point(nil), pts...)
	sort.Slice(P, func(i, j int) bool {
		if P[i].X != P[j].X {
			return P[i].X < P[j].X
		}
		return P[i].Y < P[j].Y
	})
	half := func(P []Point) []Point {
		var out []Point
		for _, p := range P {
			for len(out) >= 2 && out[len(out)-1].Sub(out[len(out)-2]).Cross(p.Sub(out[len(out)-2])) <= 1e-12 {
				out = out[:len(out)-1]
			}
			out = append(out, p)
		}
		return out
	}
	lo := half(P)
	for i, j := 0, len(P)-1; i < j; i, j = i+1, j-1 {
		P[i], P[j] = P[j], P[i]
	}
	up := half(P)
	return append(lo[:len(lo)-1], up[:len(up)-1]...)
}

// region sum
// Sum returns the Minkowski sum P + Q of two convex polygons: the hull of
// the sums of their corners.
func Sum(P, Q []Point) []Point {
	var s []Point
	for _, p := range P {
		for _, q := range Q {
			s = append(s, p.Add(q))
		}
	}
	return Hull(s)
}

// Difference returns the difference body P - P.
func Difference(P []Point) []Point {
	N := make([]Point, len(P))
	for i, p := range P {
		N[i] = p.Scale(-1)
	}
	return Sum(P, N)
}

// endregion

// Centroid returns the centroid of a convex polygon.
func Centroid(P []Point) Point {
	var c Point
	a := 0.0
	for i := range P {
		p, q := P[i], P[(i+1)%len(P)]
		w := p.Cross(q)
		a += w
		c = c.Add(p.Add(q).Scale(w))
	}
	return c.Scale(1 / (3 * a))
}

// Clip returns the part of the convex polygon P where <x, u> >= c.
func Clip(P []Point, u Point, c float64) []Point {
	var out []Point
	for i := range P {
		p, q := P[i], P[(i+1)%len(P)]
		fp, fq := p.Dot(u)-c, q.Dot(u)-c
		if fp >= 0 {
			out = append(out, p)
		}
		if (fp > 0 && fq < 0) || (fp < 0 && fq > 0) {
			out = append(out, p.Add(q.Sub(p).Scale(fp/(fp-fq))))
		}
	}
	return out
}

// region grunbaum
// GrunbaumRatio returns the least area fraction of P on one side of a line
// through the centroid, over m directions, and the direction where it
// occurs.
func GrunbaumRatio(P []Point, m int) (float64, Point) {
	c := Centroid(P)
	total := Area(P)
	best, arg := 1.0, Point{}
	for k := 0; k < m; k++ {
		t := 2 * math.Pi * float64(k) / float64(m)
		u := Point{math.Cos(t), math.Sin(t)}
		r := Area(Clip(P, u, c.Dot(u))) / total
		if r < best {
			best, arg = r, u
		}
	}
	return best, arg
}

// endregion

// Point3 is a point or a vector of space.
type Point3 struct{ X, Y, Z float64 }

func (p Point3) add(q Point3) Point3    { return Point3{p.X + q.X, p.Y + q.Y, p.Z + q.Z} }
func (p Point3) sub(q Point3) Point3    { return Point3{p.X - q.X, p.Y - q.Y, p.Z - q.Z} }
func (p Point3) scale(c float64) Point3 { return Point3{c * p.X, c * p.Y, c * p.Z} }
func (p Point3) dot(q Point3) float64   { return p.X*q.X + p.Y*q.Y + p.Z*q.Z }
func (p Point3) cross(q Point3) Point3 {
	return Point3{p.Y*q.Z - p.Z*q.Y, p.Z*q.X - p.X*q.Z, p.X*q.Y - p.Y*q.X}
}
func (p Point3) unit() Point3           { return p.scale(1 / math.Sqrt(p.dot(p))) }
func (p Point3) in(e1, e2 Point3) Point { return Point{p.dot(e1), p.dot(e2)} }

// region section
// SectionArea returns the area of the section of the polytope conv V by the
// plane <x, u> = t, for a unit vector u. The section is the hull of the
// points where the segments [v, w] between corners cross the plane.
func SectionArea(V []Point3, u Point3, t float64) float64 {
	a := Point3{1, 0, 0}
	if math.Abs(u.X) > 0.9 {
		a = Point3{0, 1, 0}
	}
	e1 := u.cross(a).unit()
	e2 := u.cross(e1)
	var pts []Point
	for i := range V {
		fi := V[i].dot(u) - t
		if math.Abs(fi) < 1e-12 {
			pts = append(pts, V[i].in(e1, e2))
		}
		for j := i + 1; j < len(V); j++ {
			fj := V[j].dot(u) - t
			if (fi < -1e-12 && fj > 1e-12) || (fi > 1e-12 && fj < -1e-12) {
				p := V[i].add(V[j].sub(V[i]).scale(fi / (fi - fj)))
				pts = append(pts, p.in(e1, e2))
			}
		}
	}
	if len(pts) < 3 {
		return 0
	}
	return Area(Hull(pts))
}

// endregion

// Moments returns the volume of conv V and the first moment of the height
// <x, u>, by Simpson's rule with 2k steps on [lo, hi].
func Moments(V []Point3, u Point3, lo, hi float64, k int) (vol, first float64) {
	h := (hi - lo) / float64(2*k)
	for i := 0; i <= 2*k; i++ {
		s := lo + float64(i)*h
		w := 2.0
		if i == 0 || i == 2*k {
			w = 1
		} else if i%2 == 1 {
			w = 4
		}
		a := SectionArea(V, u, s)
		vol += w * a
		first += w * s * a
	}
	return vol * h / 3, first * h / 3
}

// region difference
// SimplexDifference returns the volume of T - T for the standard simplex
// T = {y >= 0, y_1 + ... + y_n <= 1}, from the midpoints of a grid with
// m cells per unit. A point x lies in T - T exactly when T meets T + x,
// that is when the sum of the positive parts and the sum of the negative
// parts of the coordinates of x are both at most 1.
func SimplexDifference(n, m int) float64 {
	h := 1 / float64(m)
	count := 0
	idx := make([]int, n)
	for {
		pos, neg := 0.0, 0.0
		for _, k := range idx {
			x := -1 + (float64(k)+0.5)*h
			if x > 0 {
				pos += x
			} else {
				neg -= x
			}
		}
		if pos <= 1 && neg <= 1 {
			count++
		}
		i := 0
		for i < n {
			idx[i]++
			if idx[i] < 2*m {
				break
			}
			idx[i] = 0
			i++
		}
		if i == n {
			break
		}
	}
	return float64(count) * math.Pow(h, float64(n))
}

// endregion

// Binomial returns the binomial coefficient C(n, k).
func Binomial(n, k int) float64 {
	b := 1.0
	for i := 1; i <= k; i++ {
		b = b * float64(n-k+i) / float64(i)
	}
	return b
}

// region asymmetry
// RectangleAsymmetry returns the deficit beta and the asymmetry A of two
// rectangles of equal area w1 h1 = w2 h2, placed with sides on the axes.
// A translate of the second rectangle meets the first in at most
// min(w1, w2) min(h1, h2), so the measure of the symmetric difference is
// at least 2 (w1 h1 - min(w1, w2) min(h1, h2)).
func RectangleAsymmetry(w1, h1, w2, h2 float64) (beta, asym float64) {
	a := w1 * h1
	sum := (w1 + w2) * (h1 + h2)
	beta = math.Sqrt(sum)/(2*math.Sqrt(a)) - 1
	overlap := math.Min(w1, w2) * math.Min(h1, h2)
	asym = 2 * (a - overlap) / a
	return beta, asym
}

// endregion
