// Package valuations checks the numbers of G26 Chapter 12, on valuations and
// Hadwiger's theorem.
//
// Step and Compose make the cuts of the theorem of Bolyai and Gerwien and
// their common refinements. BoxUnionV computes the intrinsic volumes and the
// Euler characteristic of a union of boxes by inclusion and exclusion.
// Dihedral lists the edges and the angles between the faces of a polytope in
// space, and Dehn adds the lengths of the edges for each angle. Needle throws
// needles on a floor with parallel lines. KinematicConstant and
// CroftonConstant give the constants of the kinematic formula and of the
// formula of Crofton.
package valuations

import (
	"math"
	"math/rand"
	"sort"
)

// Point is a point or a vector of the plane.
type Point struct{ X, Y float64 }

// Poly is a convex polygon, given by its corners in counterclockwise order.
type Poly []Point

// Area returns the area of a convex polygon.
func Area(P Poly) float64 {
	s := 0.0
	for i := range P {
		p, q := P[i], P[(i+1)%len(P)]
		s += p.X*q.Y - p.Y*q.X
	}
	return s / 2
}

// Motion is the proper rigid motion x -> rho x + t, where rho is the
// rotation by the angle A.
type Motion struct{ A, TX, TY float64 }

// Apply returns the image of the point p.
func (g Motion) Apply(p Point) Point {
	c, s := math.Cos(g.A), math.Sin(g.A)
	return Point{c*p.X - s*p.Y + g.TX, s*p.X + c*p.Y + g.TY}
}

// Image returns the image of the polygon P.
func (g Motion) Image(P Poly) Poly {
	Q := make(Poly, len(P))
	for i, p := range P {
		Q[i] = g.Apply(p)
	}
	return Q
}

// Then returns the motion "first g, then h".
func (g Motion) Then(h Motion) Motion {
	t := h.Apply(Point{g.TX, g.TY})
	return Motion{g.A + h.A, t.X, t.Y}
}

// Inverse returns the inverse motion.
func (g Motion) Inverse() Motion {
	r := Motion{-g.A, 0, 0}
	t := r.Apply(Point{g.TX, g.TY})
	return Motion{-g.A, -t.X, -t.Y}
}

// Cong is a scissors congruence: the pieces cut a set A, and the images of
// the pieces under the motions cut a set B.
type Cong struct {
	Pieces []Poly
	Maps   []Motion
}

// Clip keeps the part of P where a*x + b*y <= c.
func Clip(P Poly, a, b, c float64) Poly {
	var out Poly
	for i := range P {
		p, q := P[i], P[(i+1)%len(P)]
		fp, fq := a*p.X+b*p.Y-c, a*q.X+b*q.Y-c
		if fp <= 0 {
			out = append(out, p)
		}
		if (fp < 0 && fq > 0) || (fp > 0 && fq < 0) {
			t := fp / (fp - fq)
			out = append(out, Point{p.X + t*(q.X-p.X), p.Y + t*(q.Y-p.Y)})
		}
	}
	return out
}

// Intersect returns the intersection of two convex polygons.
func Intersect(P, Q Poly) Poly {
	R := P
	for i := range Q {
		p, q := Q[i], Q[(i+1)%len(Q)]
		// The inner side of the edge pq is on the left.
		a, b := q.Y-p.Y, p.X-q.X
		R = Clip(R, a, b, a*p.X+b*p.Y)
		if len(R) < 3 {
			return nil
		}
	}
	return R
}

// region cut

// Para returns the parallelogram P(x) with base b and height h.
func Para(b, h, x float64) Poly {
	return Poly{{0, 0}, {b, 0}, {b + x, h}, {x, h}}
}

// Step cuts P(x) into T and Q, and moves T by (b, 0); the result is
// P(x + r). It needs 0 <= r <= b.
func Step(b, h, x, r float64) Cong {
	T := Poly{{0, 0}, {x + r, h}, {x, h}}
	Q := Poly{{0, 0}, {b, 0}, {b + x, h}, {x + r, h}}
	return Cong{[]Poly{T, Q}, []Motion{{0, b, 0}, {0, 0, 0}}}
}

// Conj moves a scissors congruence by the motion F.
func Conj(c Cong, F Motion) Cong {
	var d Cong
	for i, P := range c.Pieces {
		d.Pieces = append(d.Pieces, F.Image(P))
		d.Maps = append(d.Maps, F.Inverse().Then(c.Maps[i]).Then(F))
	}
	return d
}

// Compose refines c1 (from A to B) and c2 (from B to C) to one
// scissors congruence from A to C, as in the proof of transitivity.
func Compose(c1, c2 Cong) Cong {
	var d Cong
	for i, P := range c1.Pieces {
		img := c1.Maps[i].Image(P)
		for j, Q := range c2.Pieces {
			R := Intersect(img, Q)
			if R == nil || Area(R) < 1e-12 {
				continue
			}
			d.Pieces = append(d.Pieces, c1.Maps[i].Inverse().Image(R))
			d.Maps = append(d.Maps, c1.Maps[i].Then(c2.Maps[j]))
		}
	}
	return d
}

// RectangleToSquare cuts [0, 3] x [0, 1] into the square of side sqrt 3.
func RectangleToSquare() Cong {
	r2, r3, r6 := math.Sqrt2, math.Sqrt(3), math.Sqrt(6)
	c := Step(3, 1, 0, r2) // R = P(0) to P(sqrt 2)
	// F maps P(sqrt 2) onto the parallelogram P(-sqrt 6) with b = h = sqrt 3:
	// first the rotation that maps (sqrt 2, 1) to (sqrt 3, 0), then the
	// half turn, then a translation.
	rho := Motion{-math.Atan2(1, r2), 0, 0}
	F := rho.Then(Motion{math.Pi, r3, 0})
	c = Compose(c, Conj(Step(r3, r3, -r6, r6-r3), F.Inverse()))
	c = Compose(c, Conj(Step(r3, r3, -r3, r3), F.Inverse()))
	for i := range c.Maps {
		c.Maps[i] = c.Maps[i].Then(F)
	}
	return c
}

// endregion

// region boxes

// BoxV returns V_0, ..., V_n of the box with the given side lengths: V_j is
// the elementary symmetric polynomial of degree j in the sides.
func BoxV(sides []float64) []float64 {
	e := []float64{1}
	for _, a := range sides {
		f := make([]float64, len(e)+1)
		for j, v := range e {
			f[j] += v
			f[j+1] += v * a
		}
		e = f
	}
	return e
}

// Box is the product of the intervals [Lo[i], Hi[i]].
type Box struct{ Lo, Hi []float64 }

// BoxUnionV returns V_0, ..., V_n of a union of boxes, by inclusion and
// exclusion over all nonempty intersections. V_0 is the Euler
// characteristic.
func BoxUnionV(boxes []Box) []float64 {
	n := len(boxes[0].Lo)
	out := make([]float64, n+1)
	for mask := 1; mask < 1<<len(boxes); mask++ {
		lo, hi := make([]float64, n), make([]float64, n)
		for i := range lo {
			lo[i], hi[i] = math.Inf(-1), math.Inf(1)
		}
		k := 0
		for b := range boxes {
			if mask>>b&1 == 1 {
				k++
				for i := 0; i < n; i++ {
					lo[i] = math.Max(lo[i], boxes[b].Lo[i])
					hi[i] = math.Min(hi[i], boxes[b].Hi[i])
				}
			}
		}
		sides := make([]float64, n)
		empty := false
		for i := range sides {
			if hi[i] < lo[i] {
				empty = true
			}
			sides[i] = hi[i] - lo[i]
		}
		if empty {
			continue
		}
		sign := 1.0
		if k%2 == 0 {
			sign = -1
		}
		for j, v := range BoxV(sides) {
			out[j] += sign * v
		}
	}
	return out
}

// endregion

// Vec is a vector of space.
type Vec [3]float64

func sub(a, b Vec) Vec     { return Vec{a[0] - b[0], a[1] - b[1], a[2] - b[2]} }
func dot(a, b Vec) float64 { return a[0]*b[0] + a[1]*b[1] + a[2]*b[2] }
func cross(a, b Vec) Vec {
	return Vec{a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]}
}

// Edge is an edge of a polytope with its length and the angle between the
// two faces at it.
type Edge struct{ Length, Angle float64 }

// region dehn

// Dihedral finds the facets of the convex hull of the points (planes
// through three points with all points on one side), then the edges (pairs
// of points on two common facets), and the angle at each edge, which is pi
// minus the angle between the two outer normals.
func Dihedral(pts []Vec) []Edge {
	type facet struct {
		u Vec
		c float64
	}
	var F []facet
	m := len(pts)
	for i := 0; i < m; i++ {
		for j := i + 1; j < m; j++ {
			for k := j + 1; k < m; k++ {
				u := cross(sub(pts[j], pts[i]), sub(pts[k], pts[i]))
				l := math.Sqrt(dot(u, u))
				if l < 1e-9 {
					continue
				}
				u = Vec{u[0] / l, u[1] / l, u[2] / l}
				c := dot(u, pts[i])
				pos, neg := 0, 0
				for _, p := range pts {
					d := dot(u, p) - c
					if d > 1e-9 {
						pos++
					} else if d < -1e-9 {
						neg++
					}
				}
				if pos > 0 && neg > 0 {
					continue
				}
				if pos > 0 {
					u, c = Vec{-u[0], -u[1], -u[2]}, -c
				}
				dup := false
				for _, f := range F {
					if dot(f.u, u) > 1-1e-9 {
						dup = true
					}
				}
				if !dup {
					F = append(F, facet{u, c})
				}
			}
		}
	}
	on := func(f facet, p Vec) bool { return math.Abs(dot(f.u, p)-f.c) < 1e-9 }
	var E []Edge
	for i := 0; i < m; i++ {
		for j := i + 1; j < m; j++ {
			var N []Vec
			for _, f := range F {
				if on(f, pts[i]) && on(f, pts[j]) {
					N = append(N, f.u)
				}
			}
			if len(N) != 2 {
				continue
			}
			// No other point may lie strictly between i and j on the line.
			d := sub(pts[j], pts[i])
			l := math.Sqrt(dot(d, d))
			inner := false
			for k, p := range pts {
				if k == i || k == j {
					continue
				}
				q := sub(p, pts[i])
				t := dot(q, d) / (l * l)
				c := cross(q, d)
				if dot(c, c) < 1e-12 && t > 0 && t < 1 {
					inner = true
				}
			}
			if inner {
				continue
			}
			E = append(E, Edge{l, math.Pi - math.Acos(math.Max(-1, math.Min(1, dot(N[0], N[1]))))})
		}
	}
	return E
}

// Dehn groups the edges by the angle in units of pi and adds their lengths.
func Dehn(E []Edge) map[float64]float64 {
	out := map[float64]float64{}
	for _, e := range E {
		key := math.Round(e.Angle/math.Pi*1e9) / 1e9
		out[key] += e.Length
	}
	return out
}

// CosSeq returns the residues mod p of the integers a_k = q^k cos(k theta)
// for k = 0, ..., m, from a_0 = 1, a_1 = c1 and a_{k+1} = 2 c1 a_k - q^2
// a_{k-1}, where cos theta = c1 / q.
func CosSeq(c1, q, p int64, m int) []int64 {
	mod := func(v int64) int64 { return ((v % p) + p) % p }
	a := []int64{1, mod(c1)}
	for k := 2; k <= m; k++ {
		a = append(a, mod(2*c1*a[k-1]-mod(q*q)*a[k-2]))
	}
	return a
}

// endregion

// region needle

// Needle throws n needles of length l on lines at distance d, with a fixed
// seed. It returns the share of needles that meet a line and the mean
// number of crossings.
func Needle(n int, l, d float64, seed int64) (hit, mean float64) {
	rng := rand.New(rand.NewSource(seed))
	hits, total := 0, 0
	for i := 0; i < n; i++ {
		y := rng.Float64() * d        // height of one end
		th := rng.Float64() * math.Pi // direction
		y2 := y + l*math.Sin(th)      // height of the other end
		c := int(math.Floor(y2 / d))  // lines y = kd crossed, k = 1..c
		if c > 0 {
			hits++
		}
		total += c
	}
	return float64(hits) / float64(n), float64(total) / float64(n)
}

// endregion

// region constants

// Kappa returns the volume of the unit ball in R^n.
func Kappa(n int) float64 {
	return math.Pow(math.Pi, float64(n)/2) / math.Gamma(float64(n)/2+1)
}

func fact(n int) float64 { return math.Gamma(float64(n) + 1) }

// KinematicConstant returns c_{n,j,k} = k! kappa_k (n+j-k)! kappa_{n+j-k}
// / (j! kappa_j n! kappa_n).
func KinematicConstant(n, j, k int) float64 {
	return fact(k) * Kappa(k) * fact(n+j-k) * Kappa(n+j-k) /
		(fact(j) * Kappa(j) * fact(n) * Kappa(n))
}

// BallV returns V_m of the ball of radius r in R^n.
func BallV(n, m int, r float64) float64 {
	return fact(n) / (fact(m) * fact(n-m)) * Kappa(n) / Kappa(n-m) * math.Pow(r, float64(m))
}

// endregion

// SliceIntegral computes the integral of (1 - |b|^2)^(j/2) over the unit
// ball of R^m by the midpoint rule in the radius.
func SliceIntegral(m, j, steps int) float64 {
	s := 0.0
	h := 1 / float64(steps)
	for i := 0; i < steps; i++ {
		r := (float64(i) + 0.5) * h
		s += math.Pow(1-r*r, float64(j)/2) * math.Pow(r, float64(m-1)) * h
	}
	return s * float64(m) * Kappa(m)
}

// SegmentMeasure integrates area(K - rho S) over the rotations rho in
// [0, 2 pi), for the unit square K and a segment S of length l. This is the
// measure of the motions g with K meeting gS.
func SegmentMeasure(l float64, steps int) float64 {
	s := 0.0
	for i := 0; i < steps; i++ {
		t := (float64(i) + 0.5) * 2 * math.Pi / float64(steps)
		s += 1 + l*(math.Abs(math.Cos(t))+math.Abs(math.Sin(t)))
	}
	return s * 2 * math.Pi / float64(steps)
}

// SortedKeys returns the keys of a map in increasing order.
func SortedKeys(m map[float64]float64) []float64 {
	var k []float64
	for x := range m {
		k = append(k, x)
	}
	sort.Float64s(k)
	return k
}
