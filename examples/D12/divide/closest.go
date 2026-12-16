package divide

import (
	"cmp"
	"math"
	"slices"
)

// Point is a point of the plane.
type Point struct{ X, Y float64 }

// Dist returns the distance between p and q.
func Dist(p, q Point) float64 { return math.Hypot(p.X-q.X, p.Y-q.Y) }

func byX(p, q Point) int { return cmp.Compare(p.X, q.X) }
func byY(p, q Point) int { return cmp.Compare(p.Y, q.Y) }

// ClosestPair returns the smallest distance between two of the points p.
// It needs at least two points, and it does not change p.
func ClosestPair(p []Point) float64 {
	q := slices.Clone(p)
	slices.SortFunc(q, byX)
	return closest(q)
}

// BruteClosest compares all pairs of points.
func BruteClosest(p []Point) float64 {
	d := math.Inf(1)
	for i := range p {
		for j := i + 1; j < len(p); j++ {
			d = min(d, Dist(p[i], p[j]))
		}
	}
	return d
}

// closest takes p sorted by x, returns its smallest distance, and leaves
// p sorted by y.
// region closest-pair
func closest(p []Point) float64 {
	n := len(p)
	if n <= 3 {
		d := BruteClosest(p)
		slices.SortFunc(p, byY)
		return d
	}
	m := n / 2
	xm := p[m].X
	d := min(closest(p[:m]), closest(p[m:]))
	merged := make([]Point, 0, n)
	i, j := 0, m
	for i < m || j < n {
		if j == n || (i < m && p[i].Y <= p[j].Y) {
			merged = append(merged, p[i])
			i++
		} else {
			merged = append(merged, p[j])
			j++
		}
	}
	copy(p, merged)
	strip := merged[:0]
	for _, q := range p {
		if math.Abs(q.X-xm) < d {
			strip = append(strip, q)
		}
	}
	for i := range strip {
		// at most seven later points of the strip are closer than d in y
		for j := i + 1; j < len(strip) && strip[j].Y-strip[i].Y < d; j++ {
			d = min(d, Dist(strip[i], strip[j]))
		}
	}
	return d
}

// endregion
