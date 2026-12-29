// Package minkowski checks the numbers of G26 Chapter 11, on the Minkowski
// problem.
//
// Polygon builds the convex polygon whose edges have given outer normal
// vectors, each as long as its edge. Cut computes the polytope
// P(h) = {x : <x, u_i> <= h_i} in space from all triples of planes, with its
// volume and its facet areas. Solve finds the polytope with given unit normals
// and facet areas by gradient steps on the volume over the hyperplane
// sum a_i h_i = 1, as in Section 11.4. Tetrahedron gives the facet normals and
// areas of a tetrahedron, and ProjectionVolume gives the volume of the
// projection body of a polytope in space from its facets, as a zonotope.
package minkowski

import (
	"math"
	"sort"
)

// Point is a point or a vector of the plane.
type Point struct{ X, Y float64 }

// Vec is a point or a vector of space.
type Vec [3]float64

func (p Vec) add(q Vec) Vec       { return Vec{p[0] + q[0], p[1] + q[1], p[2] + q[2]} }
func (p Vec) sub(q Vec) Vec       { return Vec{p[0] - q[0], p[1] - q[1], p[2] - q[2]} }
func (p Vec) scale(s float64) Vec { return Vec{s * p[0], s * p[1], s * p[2]} }
func (p Vec) dot(q Vec) float64   { return p[0]*q[0] + p[1]*q[1] + p[2]*q[2] }
func (p Vec) norm() float64       { return math.Sqrt(p.dot(p)) }
func det(a, b, c Vec) float64     { return a.dot(cross(b, c)) }
func cross(p, q Vec) Vec {
	return Vec{p[1]*q[2] - p[2]*q[1], p[2]*q[0] - p[0]*q[2], p[0]*q[1] - p[1]*q[0]}
}

// region polygon
// Polygon returns the corners of the convex polygon whose edges have the
// outer normal vectors v[i], each as long as its edge, so that sum v[i] = 0.
// The edge with the normal v is the vector Jv = (-v.Y, v.X), and the edges
// follow each other in the order of the angles of their normals.
func Polygon(v []Point) []Point {
	w := append([]Point(nil), v...)
	sort.Slice(w, func(i, j int) bool {
		return math.Atan2(w[i].Y, w[i].X) < math.Atan2(w[j].Y, w[j].X)
	})
	corners := []Point{{0, 0}}
	p := Point{0, 0}
	for _, e := range w[:len(w)-1] {
		p = Point{p.X - e.Y, p.Y + e.X}
		corners = append(corners, p)
	}
	return corners
}

// endregion

// Area returns the area of a polygon with corners in counterclockwise order.
func Area(P []Point) float64 {
	s := 0.0
	for i := range P {
		q := P[(i+1)%len(P)]
		s += P[i].X*q.Y - P[i].Y*q.X
	}
	return s / 2
}

// Cut returns the volume and the facet areas of P(h) = {x : <x, u[i]> <= h[i]}
// for unit vectors u[i] that span space, when P(h) is bounded. A corner is a
// solution of three of the equations that satisfies all the inequalities.
func Cut(u []Vec, h []float64) (vol float64, areas []float64) {
	const eps = 1e-9
	var corners []Vec
	for i := 0; i < len(u); i++ {
		for j := i + 1; j < len(u); j++ {
			for k := j + 1; k < len(u); k++ {
				d := det(u[i], u[j], u[k])
				if math.Abs(d) < 1e-12 {
					continue
				}
				// Cramer's rule for <x, u_i> = h_i, <x, u_j> = h_j, <x, u_k> = h_k.
				x := cross(u[j], u[k]).scale(h[i]).
					add(cross(u[k], u[i]).scale(h[j])).
					add(cross(u[i], u[j]).scale(h[k])).scale(1 / d)
				ok := true
				for l := range u {
					if x.dot(u[l]) > h[l]+eps {
						ok = false
						break
					}
				}
				if ok {
					corners = append(corners, x)
				}
			}
		}
	}
	areas = make([]float64, len(u))
	for i := range u {
		var F []Vec
		for _, x := range corners {
			if math.Abs(x.dot(u[i])-h[i]) < 1e-7 {
				F = append(F, x)
			}
		}
		if len(F) < 3 {
			continue
		}
		c := Vec{}
		for _, x := range F {
			c = c.add(x)
		}
		c = c.scale(1 / float64(len(F)))
		var e1 Vec
		for _, x := range F {
			if d := x.sub(c); d.norm() > 1e-9 {
				e1 = d.scale(1 / d.norm())
				break
			}
		}
		e2 := cross(u[i], e1)
		sort.Slice(F, func(a, b int) bool {
			da, db := F[a].sub(c), F[b].sub(c)
			return math.Atan2(da.dot(e2), da.dot(e1)) < math.Atan2(db.dot(e2), db.dot(e1))
		})
		s := 0.0
		for m := range F {
			s += cross(F[m].sub(c), F[(m+1)%len(F)].sub(c)).dot(u[i])
		}
		areas[i] = s / 2
		vol += areas[i] * h[i] / 3
	}
	return vol, areas
}

// Solve returns support numbers h with S_P(h) = sum a[i] delta_u[i], and the
// volume of P(h). It climbs on the volume over the hyperplane <a, h> = 1 by
// steps along the projected gradient f - (<f, a>/<a, a>) a, where f is the
// vector of facet areas. A step that lowers the volume is halved. At the top
// f = lambda a with lambda = 3 vol, and the scaling by lambda^(-1/2) gives
// the areas a.
func Solve(u []Vec, a []float64, steps int) (h []float64, vol float64) {
	m := len(u)
	aa, sa := 0.0, 0.0
	for i := range a {
		aa += a[i] * a[i]
		sa += a[i]
	}
	h = make([]float64, m)
	for i := range h {
		h[i] = 1 / sa // P(h) is the polytope around the ball of radius 1/sa
	}
	// region solve
	vol, f := Cut(u, h)
	tau := 1.0
	for s := 0; s < steps; s++ {
		fa := 0.0
		for i := range f {
			fa += f[i] * a[i]
		}
		g := make([]float64, m)
		for i := range g {
			g[i] = f[i] - fa/aa*a[i]
		}
		for {
			k := make([]float64, m)
			for i := range k {
				k[i] = h[i] + tau*g[i]
			}
			v, fk := Cut(u, k)
			if v > vol {
				h, vol, f = k, v, fk
				tau *= 1.5
				break
			}
			tau /= 2
			if tau < 1e-14 {
				break
			}
		}
	}
	// endregion
	lambda := 3 * vol
	r := 1 / math.Sqrt(lambda)
	for i := range h {
		h[i] *= r
	}
	return h, vol * r * r * r
}

// Tetrahedron returns the outer unit normals and the areas of the four facets
// of the tetrahedron with the corners p[0], ..., p[3]. Facet i is opposite p[i].
func Tetrahedron(p [4]Vec) (u []Vec, a []float64) {
	for i := 0; i < 4; i++ {
		q := []Vec{}
		for j := 0; j < 4; j++ {
			if j != i {
				q = append(q, p[j])
			}
		}
		n := cross(q[1].sub(q[0]), q[2].sub(q[0]))
		if n.dot(p[i].sub(q[0])) > 0 {
			n = n.scale(-1)
		}
		u = append(u, n.scale(1/n.norm()))
		a = append(a, n.norm()/2)
	}
	return u, a
}

// region projection
// ProjectionVolume returns the volume of the projection body of a polytope in
// space with the facet normals u[i] and the facet areas a[i]. The support
// function (1/2) sum a_i |<x, u_i>| shows that the projection body is the
// zonotope with the segments [-a_i u_i / 2, a_i u_i / 2], and a zonotope
// sum [-v_i, v_i] has the volume 8 sum |det(v_i, v_j, v_k)| over i < j < k.
func ProjectionVolume(u []Vec, a []float64) float64 {
	v := make([]Vec, len(u))
	for i := range u {
		v[i] = u[i].scale(a[i] / 2)
	}
	s := 0.0
	for i := range v {
		for j := i + 1; j < len(v); j++ {
			for k := j + 1; k < len(v); k++ {
				s += math.Abs(det(v[i], v[j], v[k]))
			}
		}
	}
	return 8 * s
}

// endregion
