// Package varifolds has the programs of N20, Chapter 10: networks of segments
// and triangulated surfaces that move against the gradient of their length or
// area, the first variation of a polygon, and area ratios of the catenoid.
package varifolds

import "math"

// Vec is a point or a vector of the space. Plane figures have Vec[2] = 0.
type Vec [3]float64

func add(a, b Vec, t float64) Vec { return Vec{a[0] + t*b[0], a[1] + t*b[1], a[2] + t*b[2]} }
func sub(a, b Vec) Vec            { return add(a, b, -1) }
func dot(a, b Vec) float64        { return a[0]*b[0] + a[1]*b[1] + a[2]*b[2] }
func norm(a Vec) float64          { return math.Sqrt(dot(a, a)) }

func cross(a, b Vec) Vec {
	return Vec{a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]}
}

// region gradient

// Shape is a network of segments or a surface of triangles. A cell has the
// numbers of its 2 or 3 corners in P. The corners in Fixed do not move.
type Shape struct {
	P     []Vec
	Fixed []bool
	Cells [][]int
}

// Measure returns the length or area of the shape at the corners p, its
// gradient for the free corners, and the smallest length or area of a cell.
func (s Shape) Measure(p []Vec) (total float64, grad []Vec, least float64) {
	grad, least = make([]Vec, len(p)), math.Inf(1)
	for _, c := range s.Cells {
		size := 0.0
		if len(c) == 2 {
			e := sub(p[c[1]], p[c[0]])
			size = norm(e)
			grad[c[0]] = add(grad[c[0]], e, -1/size)
			grad[c[1]] = add(grad[c[1]], e, 1/size)
		} else {
			n := cross(sub(p[c[1]], p[c[0]]), sub(p[c[2]], p[c[0]]))
			size = norm(n) / 2
			for i := range 3 {
				across := sub(p[c[(i+2)%3]], p[c[(i+1)%3]]) // the side opposite to corner i
				grad[c[i]] = add(grad[c[i]], cross(n, across), 1/(4*size))
			}
		}
		total, least = total+size, min(least, size)
	}
	for i := range grad {
		if s.Fixed[i] {
			grad[i] = Vec{}
		}
	}
	return total, grad, least
}

// endregion

// region descend

// Descend moves the free corners against the gradient until its length is at
// most tol. It stops with done = false if a cell gets smaller than tiny, or
// after the given number of steps.
func (s *Shape) Descend(tol, tiny float64, steps int) (total float64, done bool) {
	total, grad, least := s.Measure(s.P)
	for t := 1.0; steps > 0 && least >= tiny; steps-- {
		g2 := 0.0
		for _, g := range grad {
			g2 += dot(g, g)
		}
		if g2 <= tol*tol {
			return total, true
		}
		for {
			q := make([]Vec, len(s.P))
			for i := range q {
				q[i] = add(s.P[i], grad[i], -t)
			}
			if m, g, l := s.Measure(q); m <= total-t*g2/2 {
				s.P, total, grad, least = q, m, g, l
				break
			}
			t /= 2
		}
		t *= 2
	}
	return total, false
}

// endregion

// Network returns the shape of the points p, the first fixed of which do not
// move, and of the segments between the pairs in edges.
func Network(p []Vec, fixed int, edges [][]int) Shape {
	f := make([]bool, len(p))
	for i := range fixed {
		f[i] = true
	}
	return Shape{p, f, edges}
}

// Tube returns the cylinder of radius 1 between the heights -h/2 and h/2 with
// k corners on each of the j+1 circles. The first and the last circle are fixed.
func Tube(h float64, k, j int) Shape {
	var s Shape
	for i := range j + 1 {
		for a := range k {
			w := 2 * math.Pi * (float64(a) + float64(i%2)/2) / float64(k)
			s.P = append(s.P, Vec{math.Cos(w), math.Sin(w), h * (float64(i)/float64(j) - 0.5)})
			s.Fixed = append(s.Fixed, i == 0 || i == j)
		}
	}
	for i := range j {
		for a := range k {
			u, v := i*k+a, i*k+(a+1)%k
			x, y := u+k, v+k
			if i%2 == 0 {
				s.Cells = append(s.Cells, []int{u, v, x}, []int{v, y, x})
			} else {
				s.Cells = append(s.Cells, []int{u, v, y}, []int{u, y, x})
			}
		}
	}
	return s
}

// Neck returns the largest c with c cosh(h/(2c)) = 1, the radius of the neck of
// the outer catenoid between two unit circles at the distance h, or 0 if there
// is none.
func Neck(h float64) float64 {
	f := func(c float64) float64 { return c*math.Cosh(h/(2*c)) - 1 }
	// f is convex in c, so first find its lowest point
	lo, hi := h/40, 1.0
	for range 200 {
		a, b := lo+(hi-lo)/3, hi-(hi-lo)/3
		if f(a) < f(b) {
			hi = b
		} else {
			lo = a
		}
	}
	if f(lo) > 0 {
		return 0
	}
	hi = 1
	for range 200 {
		if m := (lo + hi) / 2; f(m) > 0 {
			hi = m
		} else {
			lo = m
		}
	}
	return lo
}

// CatenoidArea returns the area of the catenoid with the neck c between two
// planes at the distance h.
func CatenoidArea(c, h float64) float64 {
	return math.Pi * c * (h + c*math.Sinh(h/c))
}

// Farthest returns the largest distance of two unit circles between which there
// is a catenoid.
func Farthest() float64 {
	lo, hi := 1.0, 2.0
	for range 60 {
		if m := (lo + hi) / 2; Neck(m) > 0 {
			lo = m
		} else {
			hi = m
		}
	}
	return lo
}

// CatenoidRatio returns the area of x^2 + y^2 = cosh(z)^2 in the ball of
// radius r around the point (1, 0, 0), divided by pi r^2. The midpoint rule has
// n heights.
func CatenoidRatio(r float64, n int) float64 {
	sum, dz := 0.0, 2*r/float64(n)
	for i := range n {
		z := -r + (float64(i)+0.5)*dz
		c := math.Cosh(z)
		// |p - (1,0,0)|^2 = c^2 - 2 c cos(w) + 1 + z^2 < r^2
		if q := (c*c + 1 + z*z - r*r) / (2 * c); q < 1 {
			sum += 2 * math.Acos(max(q, -1)) * c * c * dz
		}
	}
	return sum / (math.Pi * r * r)
}

// PolygonVariation returns the sum of the unit tangents that leave the corners of
// a closed polygon, dotted with the values of the field x there. This is
// minus the first variation of the polygon.
func PolygonVariation(p []Vec, x func(Vec) Vec) float64 {
	sum := 0.0
	for i := range p {
		a, b := p[(i+len(p)-1)%len(p)], p[(i+1)%len(p)]
		u, v := sub(a, p[i]), sub(b, p[i])
		sum += dot(add(Vec{}, u, 1/norm(u)), x(p[i])) + dot(add(Vec{}, v, 1/norm(v)), x(p[i]))
	}
	return sum
}

// SaddleExcess returns the excess on the ball of radius r around 0 of the graph
// of e x y with respect to the horizontal plane, by a polar midpoint rule.
func SaddleExcess(e, r float64, n int) float64 {
	sum := 0.0
	ds, dw := r/float64(n), 2*math.Pi/float64(n)
	for i := range n {
		s := (float64(i) + 0.5) * ds
		for j := range n {
			w := (float64(j) + 0.5) * dw
			u := e * s * s * math.Sin(2*w) / 2
			if s*s+u*u < r*r {
				g := e * e * s * s // the square of the gradient
				sum += 2 * g / math.Sqrt(1+g) * s * ds * dw
			}
		}
	}
	return sum / (r * r)
}
