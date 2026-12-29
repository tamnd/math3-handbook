// Package isoperimetric checks the numbers of G26 Chapter 8, on the
// isoperimetric inequality and Steiner symmetrization.
//
// Solids gives the surface area and the volume of the five regular solids.
// Symmetrize computes the Steiner symmetral of a convex polygon. Inradius and
// Circumradius give the inner and the outer radius of a convex polygon, and
// Bonnesen returns both sides of Bonnesen's inequality. Crossings counts the
// points where a circle meets the boundary of a polygon.
package isoperimetric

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

// Scale returns s p.
func (p Point) Scale(s float64) Point { return Point{s * p.X, s * p.Y} }

// Dot returns the inner product of p and q.
func (p Point) Dot(q Point) float64 { return p.X*q.X + p.Y*q.Y }

// Norm returns the length of p.
func (p Point) Norm() float64 { return math.Hypot(p.X, p.Y) }

// Solid holds the surface area and the volume of a solid.
type Solid struct {
	Name           string
	Area, Volume   float64
	Inradius, Edge float64
}

// Solids returns the five regular solids with edge 1.
func Solids() []Solid {
	s5 := math.Sqrt(5)
	return []Solid{
		{"tetrahedron", math.Sqrt(3), 1 / (6 * math.Sqrt(2)), 1 / (2 * math.Sqrt(6)), 1},
		{"cube", 6, 1, 0.5, 1},
		{"octahedron", 2 * math.Sqrt(3), math.Sqrt(2) / 3, 1 / math.Sqrt(6), 1},
		{"dodecahedron", 3 * math.Sqrt(25+10*s5), (15 + 7*s5) / 4,
			0.5 * math.Sqrt((25+11*s5)/10), 1},
		{"icosahedron", 5 * math.Sqrt(3), 5 * (3 + s5) / 12,
			math.Sqrt(3) * (3 + s5) / 12, 1},
	}
}

// Quotient returns S^3 / (36 pi V^2), which is 1 for a ball.
func Quotient(area, volume float64) float64 {
	return area * area * area / (36 * math.Pi * volume * volume)
}

// Area returns the area of a polygon with corners in counterclockwise order.
func Area(p []Point) float64 {
	a := 0.0
	for i := range p {
		q := p[(i+1)%len(p)]
		a += p[i].X*q.Y - q.X*p[i].Y
	}
	return a / 2
}

// Perimeter returns the length of the boundary of a polygon.
func Perimeter(p []Point) float64 {
	l := 0.0
	for i := range p {
		l += p[(i+1)%len(p)].Sub(p[i]).Norm()
	}
	return l
}

// Diameter returns the largest distance of two corners.
func Diameter(p []Point) float64 {
	d := 0.0
	for i := range p {
		for j := range p {
			d = math.Max(d, p[i].Sub(p[j]).Norm())
		}
	}
	return d
}

// Rho returns the largest distance of a corner from the origin.
func Rho(p []Point) float64 {
	r := 0.0
	for _, c := range p {
		r = math.Max(r, c.Norm())
	}
	return r
}

// chord returns the smallest and the largest value of <x, u> over the points
// x of the convex polygon p with <x, v> = s.
func chord(p []Point, u, v Point, s float64) (float64, float64) {
	lo, hi := math.Inf(1), math.Inf(-1)
	for i := range p {
		a, b := p[i], p[(i+1)%len(p)]
		sa, sb := a.Dot(v)-s, b.Dot(v)-s
		if math.Abs(sa) < 1e-12 {
			lo, hi = math.Min(lo, a.Dot(u)), math.Max(hi, a.Dot(u))
		}
		if sa*sb < 0 {
			x := a.Add(b.Sub(a).Scale(sa / (sa - sb)))
			lo, hi = math.Min(lo, x.Dot(u)), math.Max(hi, x.Dot(u))
		}
	}
	return lo, hi
}

// region symmetrize
// Symmetrize returns the Steiner symmetral of the convex polygon p in the
// direction of the unit vector u. Write x = s v + t u with v orthogonal to u.
// The chord of p over s has a length l(s) that is linear between the values
// s of the corners, so the symmetral has the corners s v + l(s)/2 u and
// s v - l(s)/2 u at these values s.
func Symmetrize(p []Point, u Point) []Point {
	v := Point{-u.Y, u.X}
	var ss []float64
	for _, c := range p {
		ss = append(ss, c.Dot(v))
	}
	sort.Float64s(ss)
	var upper, lower []Point
	for i, s := range ss {
		if i > 0 && s-ss[i-1] < 1e-12 {
			continue
		}
		lo, hi := chord(p, u, v, s)
		h := (hi - lo) / 2
		upper = append(upper, v.Scale(s).Add(u.Scale(h)))
		if h > 1e-12 {
			lower = append(lower, v.Scale(s).Sub(u.Scale(h)))
		}
	}
	// Run along the lower side for increasing s, then back along the upper side.
	q := append([]Point{}, lower...)
	for i := len(upper) - 1; i >= 0; i-- {
		q = append(q, upper[i])
	}
	if Area(q) < 0 { // (v, u) is a left-handed frame, so turn the order
		for i, j := 0, len(q)-1; i < j; i, j = i+1, j-1 {
			q[i], q[j] = q[j], q[i]
		}
	}
	return q
}

// endregion

// Hull returns the corners of the convex hull of the points p in
// counterclockwise order, by the monotone chain of Andrew.
func Hull(p []Point) []Point {
	q := append([]Point{}, p...)
	sort.Slice(q, func(i, j int) bool {
		if q[i].X != q[j].X {
			return q[i].X < q[j].X
		}
		return q[i].Y < q[j].Y
	})
	cross := func(o, a, b Point) float64 {
		return (a.X-o.X)*(b.Y-o.Y) - (a.Y-o.Y)*(b.X-o.X)
	}
	var h []Point
	for pass := 0; pass < 2; pass++ {
		start := len(h)
		for _, c := range q {
			for len(h) >= start+2 && cross(h[len(h)-2], h[len(h)-1], c) <= 1e-12 {
				h = h[:len(h)-1]
			}
			h = append(h, c)
		}
		h = h[:len(h)-1]
		for i, j := 0, len(q)-1; i < j; i, j = i+1, j-1 {
			q[i], q[j] = q[j], q[i]
		}
	}
	return h
}

// Direction returns the unit vector at the angle a.
func Direction(a float64) Point { return Point{math.Cos(a), math.Sin(a)} }

// Sequence applies k symmetrizations to p, the j-th one in the direction at
// the angle j g, where g = pi (sqrt 5 - 1) / 2 is not a rational multiple of
// pi. It returns all k + 1 polygons.
func Sequence(p []Point, k int) [][]Point {
	g := math.Pi * (math.Sqrt(5) - 1) / 2
	out := [][]Point{p}
	for j := 1; j <= k; j++ {
		p = Symmetrize(p, Direction(float64(j)*g))
		out = append(out, p)
	}
	return out
}

// solve3 solves a 3 x 3 linear system by Cramer's rule.
func solve3(m [3][3]float64, b [3]float64) ([3]float64, bool) {
	det := func(a [3][3]float64) float64 {
		return a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1]) -
			a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0]) +
			a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0])
	}
	d := det(m)
	if math.Abs(d) < 1e-12 {
		return [3]float64{}, false
	}
	var x [3]float64
	for k := 0; k < 3; k++ {
		mk := m
		for i := 0; i < 3; i++ {
			mk[i][k] = b[i]
		}
		x[k] = det(mk) / d
	}
	return x, true
}

// Inradius returns the radius of the largest disc in the convex polygon p,
// with corners in counterclockwise order. It solves the linear program
// max r with <n_i, x> + r <= b_i at all corners of the feasible set.
func Inradius(p []Point) float64 {
	m := len(p)
	n := make([]Point, m)
	b := make([]float64, m)
	for i := range p {
		e := p[(i+1)%m].Sub(p[i])
		n[i] = Point{e.Y, -e.X}.Scale(1 / e.Norm())
		b[i] = n[i].Dot(p[i])
	}
	best := 0.0
	for i := 0; i < m; i++ {
		for j := i + 1; j < m; j++ {
			for k := j + 1; k < m; k++ {
				var a [3][3]float64
				var c [3]float64
				for r, idx := range []int{i, j, k} {
					a[r] = [3]float64{n[idx].X, n[idx].Y, 1}
					c[r] = b[idx]
				}
				x, ok := solve3(a, c)
				if !ok {
					continue
				}
				z := Point{x[0], x[1]}
				feasible := true
				for l := 0; l < m; l++ {
					if n[l].Dot(z)+x[2] > b[l]+1e-9 {
						feasible = false
					}
				}
				if feasible && x[2] > best {
					best = x[2]
				}
			}
		}
	}
	return best
}

// Circumradius returns the radius of the smallest disc that contains the
// points p. The disc is given by two points on a diameter or by three points
// on its boundary.
func Circumradius(p []Point) float64 {
	best := math.Inf(1)
	try := func(c Point, r float64) {
		for _, q := range p {
			if q.Sub(c).Norm() > r+1e-9 {
				return
			}
		}
		best = math.Min(best, r)
	}
	for i := range p {
		for j := i + 1; j < len(p); j++ {
			c := p[i].Add(p[j]).Scale(0.5)
			try(c, p[i].Sub(c).Norm())
			for k := j + 1; k < len(p); k++ {
				a, b, d := p[i], p[j], p[k]
				den := 2 * (a.X*(b.Y-d.Y) + b.X*(d.Y-a.Y) + d.X*(a.Y-b.Y))
				if math.Abs(den) < 1e-12 {
					continue
				}
				a2, b2, d2 := a.Dot(a), b.Dot(b), d.Dot(d)
				c := Point{(a2*(b.Y-d.Y) + b2*(d.Y-a.Y) + d2*(a.Y-b.Y)) / den,
					(a2*(d.X-b.X) + b2*(a.X-d.X) + d2*(b.X-a.X)) / den}
				try(c, a.Sub(c).Norm())
			}
		}
	}
	return best
}

// Bonnesen returns L^2 - 4 pi A and pi^2 (R - r)^2 for a convex polygon.
func Bonnesen(p []Point) (float64, float64) {
	l, a := Perimeter(p), Area(p)
	d := Circumradius(p) - Inradius(p)
	return l*l - 4*math.Pi*a, math.Pi * math.Pi * d * d
}

// Crossings returns the number of points where the circle with centre c and
// radius t meets the boundary of the polygon p. A corner on the circle is
// counted once for each of its two sides.
func Crossings(p []Point, c Point, t float64) int {
	count := 0
	for i := range p {
		a, b := p[i], p[(i+1)%len(p)]
		d, f := b.Sub(a), a.Sub(c)
		qa, qb, qc := d.Dot(d), 2*f.Dot(d), f.Dot(f)-t*t
		disc := qb*qb - 4*qa*qc
		if disc < 0 {
			continue
		}
		sq := math.Sqrt(disc)
		for _, s := range []float64{(-qb - sq) / (2 * qa), (-qb + sq) / (2 * qa)} {
			if s >= 0 && s <= 1 {
				count++
			}
		}
	}
	return count
}

// CrossingIntegral approximates the integral of Crossings(p, x, t) over all
// centres x by the midpoint rule on a square grid of k x k cells that covers
// the box of p enlarged by t.
func CrossingIntegral(p []Point, t float64, k int) float64 {
	x0, y0, x1, y1 := math.Inf(1), math.Inf(1), math.Inf(-1), math.Inf(-1)
	for _, q := range p {
		x0, y0 = math.Min(x0, q.X), math.Min(y0, q.Y)
		x1, y1 = math.Max(x1, q.X), math.Max(y1, q.Y)
	}
	x0, y0, x1, y1 = x0-t, y0-t, x1+t, y1+t
	hx, hy := (x1-x0)/float64(k), (y1-y0)/float64(k)
	sum := 0
	for i := 0; i < k; i++ {
		for j := 0; j < k; j++ {
			c := Point{x0 + (float64(i)+0.5)*hx, y0 + (float64(j)+0.5)*hy}
			sum += Crossings(p, c, t)
		}
	}
	return float64(sum) * hx * hy
}

// RegularPolygon returns the regular m-gon with circumradius 1 and a corner
// at the angle a0.
func RegularPolygon(m int, a0 float64) []Point {
	p := make([]Point, m)
	for i := range p {
		p[i] = Direction(a0 + 2*math.Pi*float64(i)/float64(m))
	}
	return p
}

// PolygonQuotient returns L^2 / (4 pi A), which is 1 for a disc.
func PolygonQuotient(p []Point) float64 {
	l := Perimeter(p)
	return l * l / (4 * math.Pi * Area(p))
}

// BestPrism returns the side a of the regular triangle and the height h of
// the prism over it with volume 1 and least surface, by a golden section
// search on the surface S(a) = (sqrt 3 / 2) a^2 + 3 a h(a).
func BestPrism() (float64, float64) {
	s3 := math.Sqrt(3)
	h := func(a float64) float64 { return 4 / (s3 * a * a) }
	surf := func(a float64) float64 { return s3/2*a*a + 3*a*h(a) }
	lo, hi := 0.1, 10.0
	g := (math.Sqrt(5) - 1) / 2
	for i := 0; i < 200; i++ {
		m1, m2 := hi-g*(hi-lo), lo+g*(hi-lo)
		if surf(m1) < surf(m2) {
			hi = m2
		} else {
			lo = m1
		}
	}
	a := (lo + hi) / 2
	return a, h(a)
}

// SquareAsymmetry returns the quotient |Q \ D| + |D \ Q| over |D| for the
// unit square Q and the disc D of area 1 with the same centre.
func SquareAsymmetry() float64 {
	rho := 1 / math.Sqrt(math.Pi)
	// The disc sticks out over each side by a cap of height rho - 1/2.
	c := rho*rho*math.Acos(0.5/rho) - 0.5*math.Sqrt(rho*rho-0.25)
	return 2 * 4 * c
}
