// Package polar checks the numbers of G26 Chapter 10, on polar bodies and
// the Blaschke-Santaló inequality.
//
// PolarPolygon returns the polar of a convex polygon about a point, and
// PolarArea and PolarMoment give its area and its first moment. Santalo finds
// the Santaló point of a polygon by Newton's method on the gradient of the
// polar area. SupportIntegral computes the area of the polar of a plane body
// from its support function, by the integral over the circle. MoveVertex
// moves one vertex of a polygon parallel to the line through its two
// neighbours. LpArea computes the area of the unit ball of the p-norm in the
// plane. PolarVolume computes the volume of the polar of a polytope in
// dimension 3 or 4 from its vertices, by a quadrature rule on the sphere.
package polar

import "math"

// Point is a point or a vector of the plane.
type Point struct{ X, Y float64 }

// Add returns p + q.
func (p Point) Add(q Point) Point { return Point{p.X + q.X, p.Y + q.Y} }

// Sub returns p - q.
func (p Point) Sub(q Point) Point { return Point{p.X - q.X, p.Y - q.Y} }

// Scale returns c p.
func (p Point) Scale(c float64) Point { return Point{c * p.X, c * p.Y} }

// Dot returns the scalar product of p and q.
func (p Point) Dot(q Point) float64 { return p.X*q.X + p.Y*q.Y }

// Det returns det(p, q) = p.X q.Y - p.Y q.X.
func (p Point) Det(q Point) float64 { return p.X*q.Y - p.Y*q.X }

// Area returns the area of a convex polygon with its vertices in
// counterclockwise order.
func Area(P []Point) float64 {
	s := 0.0
	for i := range P {
		s += P[i].Det(P[(i+1)%len(P)])
	}
	return s / 2
}

// Centroid returns the centroid of a convex polygon.
func Centroid(P []Point) Point {
	var c Point
	for i := range P {
		p, q := P[i], P[(i+1)%len(P)]
		c = c.Add(p.Add(q).Scale(p.Det(q) / 6))
	}
	return c.Scale(1 / Area(P))
}

// Regular returns the regular polygon with m vertices on the unit circle,
// with the first vertex at the angle phi.
func Regular(m int, phi float64) []Point {
	P := make([]Point, m)
	for k := range P {
		t := phi + 2*math.Pi*float64(k)/float64(m)
		P[k] = Point{math.Cos(t), math.Sin(t)}
	}
	return P
}

// region polar
// PolarPolygon returns the vertices of (P - z)°, for z inside P. The edge
// from P[i] to P[i+1] has the outer normal n = (e.Y, -e.X), and the condition
// <x, n> <= <P[i] - z, n> for x in P - z gives the vertex n / <P[i] - z, n>
// of the polar.
func PolarPolygon(P []Point, z Point) []Point {
	Q := make([]Point, len(P))
	for i := range P {
		e := P[(i+1)%len(P)].Sub(P[i])
		n := Point{e.Y, -e.X}
		Q[i] = n.Scale(1 / P[i].Sub(z).Dot(n))
	}
	return Q
}

// PolarArea returns vol((P - z)°).
func PolarArea(P []Point, z Point) float64 { return Area(PolarPolygon(P, z)) }

// PolarMoment returns the integral of y over (P - z)°.
func PolarMoment(P []Point, z Point) Point {
	Q := PolarPolygon(P, z)
	var m Point
	for i := range Q {
		p, q := Q[i], Q[(i+1)%len(Q)]
		m = m.Add(p.Add(q).Scale(p.Det(q) / 6))
	}
	return m
}

// endregion

// region santalo
// Santalo returns the Santaló point of P. The gradient of the polar area at
// z is 3 times the moment of (P - z)°, and Newton's method uses a Hessian
// from differences of the gradient. The start is the centroid.
func Santalo(P []Point) Point {
	grad := func(z Point) Point { return PolarMoment(P, z).Scale(3) }
	z := Centroid(P)
	const h = 1e-6
	for it := 0; it < 50; it++ {
		g := grad(z)
		if math.Hypot(g.X, g.Y) < 1e-13 {
			break
		}
		gx := grad(z.Add(Point{h, 0})).Sub(grad(z.Sub(Point{h, 0}))).Scale(1 / (2 * h))
		gy := grad(z.Add(Point{0, h})).Sub(grad(z.Sub(Point{0, h}))).Scale(1 / (2 * h))
		d := gx.X*gy.Y - gx.Y*gy.X
		step := Point{(gy.Y*g.X - gy.X*g.Y) / d, (-gx.Y*g.X + gx.X*g.Y) / d}
		z = z.Sub(step)
	}
	return z
}

// Product returns the volume product vol(P) vol((P - s(P))°).
func Product(P []Point) float64 { return Area(P) * PolarArea(P, Santalo(P)) }

// endregion

// region support
// SupportIntegral returns (1/2) times the integral of h(theta)^(-2) over
// [lo, hi], by Simpson's rule with n steps. For lo = 0 and hi = 2 pi and
// the support function h of K - z, this is vol((K - z)°).
func SupportIntegral(h func(float64) float64, lo, hi float64, n int) float64 {
	f := func(t float64) float64 { return math.Pow(h(t), -2) }
	return simpson(f, lo, hi, n) / 2
}

func simpson(f func(float64) float64, lo, hi float64, n int) float64 {
	if n%2 == 1 {
		n++
	}
	d := (hi - lo) / float64(n)
	s := f(lo) + f(hi)
	for i := 1; i < n; i++ {
		w := 2.0
		if i%2 == 1 {
			w = 4
		}
		s += w * f(lo+float64(i)*d)
	}
	return s * d / 3
}

// HalfDisc returns the Santaló point t of the half-disc {x in B : x_2 >= 0}
// on the axis x_1 = 0, the area of its polar about (0, t), and the point c
// where the axis x_2 = 0 halves the polar about (0, c).
func HalfDisc() (t, area, c float64) {
	h := func(th float64) float64 {
		if th <= math.Pi {
			return 1
		}
		return math.Abs(math.Cos(th))
	}
	const n = 200000
	deriv := func(t float64) float64 {
		f := func(th float64) float64 { return math.Sin(th) * math.Pow(h(th)-t*math.Sin(th), -3) }
		return simpson(f, 0, math.Pi, n) + simpson(f, math.Pi, 2*math.Pi, n)
	}
	half := func(c float64) float64 {
		g := func(th float64) float64 { return h(th) - c*math.Sin(th) }
		return SupportIntegral(g, 0, math.Pi, n) - SupportIntegral(g, math.Pi, 2*math.Pi, n)
	}
	t = bisect(deriv, 0.01, 0.99)
	g := func(th float64) float64 { return h(th) - t*math.Sin(th) }
	area = SupportIntegral(g, 0, math.Pi, n) + SupportIntegral(g, math.Pi, 2*math.Pi, n)
	c = bisect(half, 0.01, 0.99)
	return
}

// bisect finds a zero of an increasing function f on [lo, hi].
func bisect(f func(float64) float64, lo, hi float64) float64 {
	for i := 0; i < 60; i++ {
		m := (lo + hi) / 2
		if f(m) < 0 {
			lo = m
		} else {
			hi = m
		}
	}
	return (lo + hi) / 2
}

// endregion

// region vertex
// MoveVertex returns the polygon P with the vertex P[i] replaced by
// P[i] + t (b - a), where a and b are the neighbours of P[i].
func MoveVertex(P []Point, i int, t float64) []Point {
	m := len(P)
	a, b := P[(i+m-1)%m], P[(i+1)%m]
	Q := append([]Point(nil), P...)
	Q[i] = P[i].Add(b.Sub(a).Scale(t))
	return Q
}

// VertexFormula returns the right side of eq:plbd-vertex: the area of the
// polar of P without the vertex P[i], minus the triangle that the line
// <y, v_t> = 1 cuts off.
func VertexFormula(P []Point, i int, t float64) float64 {
	m := len(P)
	a, v, b := P[(i+m-1)%m], P[i], P[(i+1)%m]
	R := append(append([]Point(nil), P[:i]...), P[i+1:]...)
	vt := v.Add(b.Sub(a).Scale(t))
	delta := v.Sub(a).Det(b.Sub(a)) / 2
	return PolarArea(R, Point{}) - 2*delta*delta/(a.Det(b)*vt.Det(b)*a.Det(vt))
}

// endregion

// region lp
// LpArea returns the area of {|x_1|^p + |x_2|^p <= 1}, as the integral of
// rho(theta)^2 / 2 with the radial function rho, by Simpson's rule on
// [0, pi/2] times 4.
func LpArea(p float64) float64 {
	rho := func(th float64) float64 {
		return math.Pow(math.Pow(math.Cos(th), p)+math.Pow(math.Sin(th), p), -1/p)
	}
	f := func(th float64) float64 { r := rho(th); return r * r / 2 }
	return 4 * simpson(f, 0, math.Pi/2, 200000)
}

// LpProduct returns the volume product of the unit ball of the p-norm in the
// plane, whose polar is the ball of the q-norm with 1/p + 1/q = 1.
func LpProduct(p float64) float64 { return LpArea(p) * LpArea(p/(p-1)) }

// endregion

// region sphere
// PolarVolume returns vol(K°) = (1/n) int h_K(u)^(-n) dsigma(u) for the
// polytope K = conv(V) with 0 inside, in dimension n = 3 or 4. The rule is
// the midpoint rule in the angles of the sphere, with k steps for each
// angle in [0, pi].
func PolarVolume(V [][]float64, k int) float64 {
	n := len(V[0])
	h := func(u []float64) float64 {
		best := math.Inf(-1)
		for _, v := range V {
			s := 0.0
			for i := range u {
				s += u[i] * v[i]
			}
			best = math.Max(best, s)
		}
		return best
	}
	d := math.Pi / float64(k)
	u := make([]float64, n)
	sum := 0.0
	switch n {
	case 3:
		for i := 0; i < k; i++ {
			a := (float64(i) + 0.5) * d
			for j := 0; j < 2*k; j++ {
				c := (float64(j) + 0.5) * d
				u[0], u[1], u[2] = math.Cos(a), math.Sin(a)*math.Cos(c), math.Sin(a)*math.Sin(c)
				sum += math.Pow(h(u), -3) * math.Sin(a)
			}
		}
		return sum * d * d / 3
	case 4:
		for i := 0; i < k; i++ {
			a := (float64(i) + 0.5) * d
			for j := 0; j < k; j++ {
				b := (float64(j) + 0.5) * d
				for l := 0; l < 2*k; l++ {
					c := (float64(l) + 0.5) * d
					sa, sb := math.Sin(a), math.Sin(b)
					u[0], u[1] = math.Cos(a), sa*math.Cos(b)
					u[2], u[3] = sa*sb*math.Cos(c), sa*sb*math.Sin(c)
					sum += math.Pow(h(u), -4) * sa * sa * sb
				}
			}
		}
		return sum * d * d * d / 4
	}
	panic("polar: dimension must be 3 or 4")
}

// endregion
