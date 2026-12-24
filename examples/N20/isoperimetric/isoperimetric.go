// Package isoperimetric has the programs of N20, Chapter 7: the Steiner
// symmetrization of a polygon, and the first eigenvalue of -Laplace on a
// convex polygon with zero boundary values.
package isoperimetric

import (
	"math"
	"slices"
)

// Point is a point of the plane.
type Point struct{ X, Y float64 }

// Area returns the area of a polygon whose corners are in counterclockwise
// order.
func Area(p []Point) float64 {
	s := 0.0
	for i, a := range p {
		b := p[(i+1)%len(p)]
		s += a.X*b.Y - b.X*a.Y
	}
	return s / 2
}

// Perimeter returns the length of the boundary of a polygon.
func Perimeter(p []Point) float64 {
	s := 0.0
	for i, a := range p {
		b := p[(i+1)%len(p)]
		s += math.Hypot(b.X-a.X, b.Y-a.Y)
	}
	return s
}

// Turn turns the plane around 0 by the angle theta.
func Turn(p []Point, theta float64) []Point {
	c, s := math.Cos(theta), math.Sin(theta)
	q := make([]Point, len(p))
	for i, a := range p {
		q[i] = Point{c*a.X - s*a.Y, s*a.X + c*a.Y}
	}
	return q
}

// region steiner

// Steiner symmetrizes a polygon in the direction of the y-axis. The corners
// are in counterclockwise order.
func Steiner(p []Point) []Point {
	xs := make([]float64, len(p))
	for i, a := range p {
		xs[i] = a.X
	}
	slices.Sort(xs)
	xs = slices.CompactFunc(xs, func(a, b float64) bool { return math.Abs(b-a) < 1e-12 })
	var low, high []Point
	for i := 1; i < len(xs); i++ {
		left, right := 0.0, 0.0 // the lengths at the ends of the strip
		for j, a := range p {
			b, sign := p[(j+1)%len(p)], -0.5
			if a.X > b.X {
				a, b, sign = b, a, 0.5
			}
			if mid := (xs[i-1] + xs[i]) / 2; a.X < mid && mid < b.X {
				m := (b.Y - a.Y) / (b.X - a.X)
				left += sign * (a.Y + m*(xs[i-1]-a.X))
				right += sign * (a.Y + m*(xs[i]-a.X))
			}
		}
		low = append(low, Point{xs[i-1], -left}, Point{xs[i], -right})
		high = append(high, Point{xs[i-1], left}, Point{xs[i], right})
	}
	slices.Reverse(high)
	same := func(a, b Point) bool { return math.Hypot(a.X-b.X, a.Y-b.Y) < 1e-12 }
	q := slices.CompactFunc(append(low, high...), same)
	if same(q[0], q[len(q)-1]) {
		q = q[1:]
	}
	return q
}

// endregion

// Random returns the perimeters of p and of the polygons after 1, 2, ...,
// rounds symmetrizations in random directions. The angles come from the
// numbers x -> 48271 x mod 2^31 - 1 with the start seed. The first number is
// not used, because it is small for a small seed.
func Random(p []Point, seed, rounds int) ([]float64, []Point) {
	const m = 1<<31 - 1
	out := []float64{Perimeter(p)}
	seed = seed * 48271 % m
	for range rounds {
		seed = seed * 48271 % m
		p = Steiner(Turn(p, math.Pi*float64(seed)/m))
		out = append(out, Perimeter(p))
	}
	return out, p
}

// Regular returns the regular polygon with k corners, the given area and the
// center 0. One side is horizontal and at the bottom.
func Regular(k int, area float64) []Point {
	a := 2 * math.Pi / float64(k)
	r := math.Sqrt(2 * area / (float64(k) * math.Sin(a)))
	p := make([]Point, k)
	for i := range p {
		t := a*(float64(i)-0.5) - math.Pi/2
		p[i] = Point{r * math.Cos(t), r * math.Sin(t)}
	}
	return p
}

// Side is the half-plane A x + B y < C with A^2 + B^2 = 1.
type Side struct{ A, B, C float64 }

// Sides returns the half-planes whose intersection is the convex polygon p.
func Sides(p []Point) []Side {
	s := make([]Side, len(p))
	for i, a := range p {
		b := p[(i+1)%len(p)]
		l := math.Hypot(b.X-a.X, b.Y-a.Y)
		n := Side{(b.Y - a.Y) / l, (a.X - b.X) / l, 0}
		n.C = n.A*a.X + n.B*a.Y
		s[i] = n
	}
	return s
}

// Grid is the matrix of -Laplace on the points of a grid in a polygon.
type Grid struct {
	Diag []float64
	Next [][4]int // the neighbors, or -1
	Off  float64  // the entry for a neighbor
}

// region grid

// NewGrid takes the points of the grid of width h inside all sides. A
// neighbor outside is replaced by the point of the boundary at the distance d.
func NewGrid(sides []Side, h, size float64) *Grid {
	step := [4][2]float64{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}
	g, at, m := &Grid{Off: -1 / (h * h)}, map[[2]int]int{}, int(size/h)+1
	reach := func(x, y, dx, dy float64) float64 { // from (x, y) to the boundary
		d := math.Inf(1)
		for _, s := range sides {
			if v, c := s.A*dx+s.B*dy, s.C-s.A*x-s.B*y; c <= 1e-12 {
				return 0
			} else if v > 1e-12 {
				d = min(d, c/v)
			}
		}
		return d
	}
	for i := -m; i <= m; i++ {
		for j := -m; j <= m; j++ {
			if reach(float64(i)*h, float64(j)*h, 1, 0) > 0 {
				at[[2]int{i, j}] = len(at)
			}
		}
	}
	g.Diag, g.Next = make([]float64, len(at)), make([][4]int, len(at))
	for p, k := range at {
		for e, s := range step {
			q, ok := at[[2]int{p[0] + int(s[0]), p[1] + int(s[1])}]
			if ok {
				g.Diag[k] += 1 / (h * h)
			} else {
				d := reach(float64(p[0])*h, float64(p[1])*h, s[0], s[1])
				g.Diag[k], q = g.Diag[k]+1/(h*min(d, h)), -1
			}
			g.Next[k][e] = q
		}
	}
	return g
}

// endregion

// Times multiplies the matrix by u.
func (g *Grid) Times(u []float64) []float64 {
	v := make([]float64, len(u))
	for k, d := range g.Diag {
		s := d * u[k]
		for _, q := range g.Next[k] {
			if q >= 0 {
				s += g.Off * u[q]
			}
		}
		v[k] = s
	}
	return v
}

func dot(u, v []float64) float64 {
	s := 0.0
	for i := range u {
		s += u[i] * v[i]
	}
	return s
}

// Solve solves the linear system with the right side b by conjugate gradients.
func (g *Grid) Solve(b []float64) []float64 {
	x, r, p := make([]float64, len(b)), slices.Clone(b), slices.Clone(b)
	rr := dot(r, r)
	for stop := 1e-24 * rr; rr > stop; {
		q := g.Times(p)
		a := rr / dot(p, q)
		for i := range x {
			x[i] += a * p[i]
			r[i] -= a * q[i]
		}
		old := rr
		rr = dot(r, r)
		for i := range p {
			p[i] = r[i] + rr/old*p[i]
		}
	}
	return x
}

// Eigenvalue returns the least eigenvalue of the matrix by inverse iteration.
func (g *Grid) Eigenvalue() float64 {
	u := make([]float64, len(g.Diag))
	for i := range u {
		u[i] = 1
	}
	for last := 0.0; ; {
		v := g.Solve(u)
		lambda := dot(u, v) / dot(v, v)
		scale := 1 / math.Sqrt(dot(v, v))
		for i := range v {
			v[i] *= scale
		}
		if u = v; math.Abs(lambda-last) < 1e-9*lambda {
			return lambda
		}
		last = lambda
	}
}

// First returns the least eigenvalue for the convex polygon p on the grid of
// width h.
func First(p []Point, h float64) float64 {
	size := 0.0
	for _, a := range p {
		size = max(size, math.Hypot(a.X, a.Y))
	}
	return NewGrid(Sides(p), h, size).Eigenvalue()
}
