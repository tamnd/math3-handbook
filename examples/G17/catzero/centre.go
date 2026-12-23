package catzero

import (
	"math"
	"math/rand"
)

// region centre

// Space is a geodesic space: Dist is the distance, and Along(x, y, t) is the point of [x, y] at the distance
// t*Dist(x, y) from x.
type Space[P any] interface {
	Dist(x, y P) float64
	Along(x, y P, t float64) P
}

// Farthest returns a point of ys with the largest distance from x, and this distance.
func Farthest[P any](s Space[P], x P, ys []P) (P, float64) {
	far, r := ys[0], 0.0
	for _, y := range ys {
		if d := s.Dist(x, y); d > r {
			far, r = y, d
		}
	}
	return far, r
}

// Centre starts in ys[0] and moves toward the farthest point. The step number i covers the fraction 1/(i+1) of the way.
func Centre[P any](s Space[P], ys []P, steps int) P {
	x := ys[0]
	for i := 1; i <= steps; i++ {
		far, _ := Farthest(s, x, ys)
		x = s.Along(x, far, 1/float64(i+1))
	}
	return x
}

// Midpoint returns the midpoint of two points of ys with the largest distance in a tree: any point, its farthest
// point y, and the farthest point z of y.
func Midpoint(t Tree, ys []TreePoint) TreePoint {
	y, _ := Farthest(t, ys[0], ys)
	z, _ := Farthest(t, y, ys)
	return t.Along(y, z, 0.5)
}

// endregion

// Hyperbolic is the hyperbolic plane as the sheet t = sqrt(1 + x^2 + y^2).
type Hyperbolic struct{}

// HypPoint is a point (x, y, t) of the sheet.
type HypPoint [3]float64

// Polar returns the point with the distance r from (0, 0, 1) in the direction phi.
func Polar(r, phi float64) HypPoint {
	return HypPoint{math.Sinh(r) * math.Cos(phi), math.Sinh(r) * math.Sin(phi), math.Cosh(r)}
}

// Dist uses 2 sinh^2(d/2) = cosh d - 1, which is exact enough for close points.
func (Hyperbolic) Dist(p, q HypPoint) float64 {
	x, y, t := p[0]-q[0], p[1]-q[1], p[2]-q[2]
	return 2 * math.Asinh(math.Sqrt(max(0, x*x+y*y-t*t))/2)
}

// Along returns the point of the geodesic from p to q.
func (h Hyperbolic) Along(p, q HypPoint, t float64) HypPoint {
	d := h.Dist(p, q)
	if d < 1e-12 {
		return p
	}
	a, b := math.Sinh((1-t)*d)/math.Sinh(d), math.Sinh(t*d)/math.Sinh(d)
	x, y := a*p[0]+b*q[0], a*p[1]+b*q[1]
	return HypPoint{x, y, math.Sqrt(1 + x*x + y*y)}
}

// Tree is a rooted tree: Up[v] is the parent of v, Len[v] the length of the edge between them, and Depth[v] the
// distance from the root 0.
type Tree struct {
	Up         []int
	Len, Depth []float64
}

// TreePoint is the point at the distance Back above V, on the edge from V to its parent.
type TreePoint struct {
	V    int
	Back float64
}

// RandomTree has n vertices and edges of length 1. The parent of v is a random smaller number.
func RandomTree(rng *rand.Rand, n int) Tree {
	t := Tree{make([]int, n), make([]float64, n), make([]float64, n)}
	for v := 1; v < n; v++ {
		t.Up[v], t.Len[v] = rng.Intn(v), 1
		t.Depth[v] = t.Depth[t.Up[v]] + 1
	}
	return t
}

func (t Tree) depth(p TreePoint) float64 { return t.Depth[p.V] - p.Back }

// meet returns the depth of the point where the ways from p and q to the root meet.
func (t Tree) meet(p, q TreePoint) float64 {
	a, b := p.V, q.V
	for a != b {
		if a > b { // a parent has a smaller number
			a = t.Up[a]
		} else {
			b = t.Up[b]
		}
	}
	return min(t.Depth[a], t.depth(p), t.depth(q))
}

// Dist is the length of the way between p and q.
func (t Tree) Dist(p, q TreePoint) float64 { return t.depth(p) + t.depth(q) - 2*t.meet(p, q) }

// Along climbs from p or from q.
func (t Tree) Along(p, q TreePoint, s float64) TreePoint {
	way, up := s*t.Dist(p, q), t.depth(p)-t.meet(p, q)
	if way > up {
		p, way = q, t.Dist(p, q)-way
	}
	p.Back += way
	for p.V != 0 && p.Back > t.Len[p.V] {
		p.Back -= t.Len[p.V]
		p.V = t.Up[p.V]
	}
	if p.V == 0 {
		p.Back = 0
	}
	return p
}
