// Package rectifiable has the programs of N20, Chapter 4: the beta numbers of
// a finite set of points in the plane on the dyadic squares, and the lengths of
// the projections of the stages of the four-corner Cantor set.
package rectifiable

import (
	"math"
	"sort"
)

// region hull
// Point is a point of the plane.
type Point struct{ X, Y float64 }

// cross is twice the signed area of the triangle a, b, c.
func cross(a, b, c Point) float64 {
	return (b.X-a.X)*(c.Y-a.Y) - (b.Y-a.Y)*(c.X-a.X)
}

// Width returns the least width of a strip that holds the corners h of a
// convex polygon. The best strip has one edge of h on its boundary.
func Width(h []Point) float64 {
	if len(h) < 3 {
		return 0
	}
	best := math.Inf(1)
	for i, a := range h {
		b, far := h[(i+1)%len(h)], 0.0
		for _, c := range h {
			far = max(far, math.Abs(cross(a, b, c)))
		}
		best = min(best, far/math.Hypot(b.X-a.X, b.Y-a.Y))
	}
	return best
}

// endregion

// Hull returns the corners of the convex hull of p in counterclockwise order.
func Hull(p []Point) []Point {
	p = append([]Point(nil), p...)
	sort.Slice(p, func(i, j int) bool {
		return p[i].X < p[j].X || p[i].X == p[j].X && p[i].Y < p[j].Y
	})
	var h []Point
	for pass := 0; pass < 2; pass++ {
		start := len(h)
		for _, c := range p {
			for len(h) > start+1 && cross(h[len(h)-2], h[len(h)-1], c) <= 0 {
				h = h[:len(h)-1]
			}
			h = append(h, c)
		}
		h = h[:len(h)-1]
		for i, j := 0, len(p)-1; i < j; i, j = i+1, j-1 {
			p[i], p[j] = p[j], p[i]
		}
	}
	return h
}

// region beta
// Beta returns the beta number of p for each half-open dyadic square of the
// side 2^-k whose triple meets p. The key is the lower left corner times 2^k.
func Beta(p []Point, k int) map[[2]int]float64 {
	scale := math.Ldexp(1, k)
	near := map[[2]int][]Point{}
	for _, v := range p {
		i, j := int(math.Floor(v.X*scale)), int(math.Floor(v.Y*scale))
		for a := -1; a <= 1; a++ {
			for b := -1; b <= 1; b++ {
				q := [2]int{i + a, j + b}
				near[q] = append(near[q], v)
			}
		}
	}
	beta := map[[2]int]float64{}
	for q, s := range near {
		beta[q] = Width(Hull(s)) / 2 * scale
	}
	return beta
}

// LevelSum returns the sum of beta^2 times the side over the squares of level k.
func LevelSum(p []Point, k int) float64 {
	sum := 0.0
	for _, b := range Beta(p, k) {
		sum += b * b
	}
	return math.Ldexp(sum, -k)
}

// endregion

// region shadow
// Shadow returns the length of the projection of the stage F_k in the direction
// (p, q), with p, q >= 0, times the whole number 4^k and times |(p, q)|.
func Shadow(k, p, q int) int {
	digits := []int{0} // the corners of the k-th stage of C, times 4^k
	for i := 0; i < k; i++ {
		var next []int
		for _, a := range digits {
			next = append(next, 4*a, 4*a+3)
		}
		digits = next
	}
	var left []int // the left ends of the projected squares
	for _, a := range digits {
		for _, b := range digits {
			left = append(left, p*a+q*b)
		}
	}
	sort.Ints(left)
	total, end := 0, 0
	for _, x := range left {
		total += x + p + q - max(x, end)
		end = x + p + q
	}
	return total
}

// endregion

// Length returns the length of the projection of F_k in the direction (p, q).
func Length(k, p, q int) float64 {
	return math.Ldexp(float64(Shadow(k, p, q)), -2*k) / math.Hypot(float64(p), float64(q))
}

// Circle returns n points of the unit circle with equal distances. No point
// lies on an axis if n is a multiple of 4.
func Circle(n int) []Point {
	p := make([]Point, n)
	for i := range p {
		s, c := math.Sincos(math.Pi * float64(2*i+1) / float64(n))
		p[i] = Point{c, s}
	}
	return p
}

// Corners returns the corners of the 4^k squares of F_k, which are 4^(k+1)
// points of F.
func Corners(k int) []Point {
	c := []float64{0, 1}
	for i := 0; i < k; i++ {
		var next []float64
		for _, a := range c {
			next = append(next, a/4, (a+3)/4)
		}
		c = next
	}
	var p []Point
	for _, x := range c {
		for _, y := range c {
			p = append(p, Point{x, y})
		}
	}
	return p
}

// MeanLength returns the mean of the length of the projection of F_k over n
// directions with equal steps between 0 and 90 degrees.
func MeanLength(k, n int) float64 {
	d := []float64{0}
	for i := 0; i < k; i++ {
		var next []float64
		for _, a := range d {
			next = append(next, 4*a, 4*a+3)
		}
		d = next
	}
	sum := 0.0
	left := make([]float64, 0, len(d)*len(d))
	for i := 0; i < n; i++ {
		s, c := math.Sincos(math.Pi / 2 * (float64(i) + 0.5) / float64(n))
		left = left[:0]
		for _, a := range d {
			for _, b := range d {
				left = append(left, c*a+s*b)
			}
		}
		sort.Float64s(left)
		end := 0.0
		for _, x := range left {
			sum += x + c + s - max(x, end)
			end = x + c + s
		}
	}
	return math.Ldexp(sum, -2*k) / float64(n)
}
