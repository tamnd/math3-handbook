// Package connection computes the Levi-Civita connection of a Riemannian metric that is given in coordinates, and
// the parallel transport along a curve. The derivatives of the metric come from dual numbers, so they have no
// error of a difference quotient (Section 2.9 of G8).
//
// The convention is that of the book: nabla_{d_i} d_j = Gamma^k_{ij} d_k, and Christoffel returns the array with
// the entries [k][i][j].
package connection

import "math"

// Dim is the largest number of coordinates.
const Dim = 3

// region dual

// Dual is the number V + D[0] e_0 + ... + D[Dim-1] e_{Dim-1}, with e_i e_j = 0 for all i and j.
// If V is the value of a function at x, then D holds its partial derivatives at x.
type Dual struct {
	V float64
	D [Dim]float64
}

// chain returns the dual number h(a), from the value h and the derivative dh of the function at a.V.
func (a Dual) chain(h, dh float64) Dual {
	for i := range a.D {
		a.D[i] *= dh
	}
	a.V = h
	return a
}

// Mul returns a times b, by the product rule.
func (a Dual) Mul(b Dual) Dual {
	c := Dual{V: a.V * b.V}
	for i := range c.D {
		c.D[i] = a.D[i]*b.V + a.V*b.D[i]
	}
	return c
}

// endregion

// Const returns the constant c.
func Const(c float64) Dual { return Dual{V: c} }

// Var returns the coordinate number i with the value v.
func Var(v float64, i int) Dual {
	a := Dual{V: v}
	a.D[i] = 1
	return a
}

// Add returns a + b.
func (a Dual) Add(b Dual) Dual {
	a.V += b.V
	for i := range a.D {
		a.D[i] += b.D[i]
	}
	return a
}

// Scale returns c a.
func (a Dual) Scale(c float64) Dual { return a.chain(c*a.V, c) }

// Sub returns a - b.
func (a Dual) Sub(b Dual) Dual { return a.Add(b.Scale(-1)) }

// Inv returns 1/a.
func (a Dual) Inv() Dual { return a.chain(1/a.V, -1/(a.V*a.V)) }

// Sin returns the sine of a.
func (a Dual) Sin() Dual { return a.chain(math.Sin(a.V), math.Cos(a.V)) }

// Cos returns the cosine of a.
func (a Dual) Cos() Dual { return a.chain(math.Cos(a.V), -math.Sin(a.V)) }

// Exp returns the exponential of a.
func (a Dual) Exp() Dual { return a.chain(math.Exp(a.V), math.Exp(a.V)) }

// Metric gives the matrix g_ij at the point x. It works on dual numbers, so it gives the derivatives too.
type Metric func(x []Dual) [][]Dual

// Curve gives the coordinates of a curve at the time t. The derivative with respect to t is in the entry D[0].
type Curve func(t Dual) []Dual

// region christoffel

// Christoffel returns the symbols G[k][i][j] of the Levi-Civita connection of the metric g at the point x.
func Christoffel(g Metric, x []float64) [][][]float64 {
	n := len(x)
	at := make([]Dual, n)
	for i, v := range x {
		at[i] = Var(v, i)
	}
	h := g(at) // h[i][j].D[l] is the derivative of g_ij in the direction l
	inv := inverse(h)
	G := make([][][]float64, n)
	for k := range G {
		G[k] = make([][]float64, n)
		for i := range G[k] {
			G[k][i] = make([]float64, n)
			for j := range G[k][i] {
				for l := range n {
					G[k][i][j] += inv[k][l] * (h[j][l].D[i] + h[i][l].D[j] - h[i][j].D[l]) / 2
				}
			}
		}
	}
	return G
}

// endregion

// inverse returns the inverse of the matrix of values of h, by the elimination of Gauss and Jordan. The matrix is
// positive definite, so no exchange of rows is needed.
func inverse(h [][]Dual) [][]float64 {
	n := len(h)
	a := make([][]float64, n)
	for i := range a {
		a[i] = make([]float64, 2*n)
		for j := range n {
			a[i][j] = h[i][j].V
		}
		a[i][n+i] = 1
	}
	for p := range n {
		d := a[p][p]
		for j := range a[p] {
			a[p][j] /= d
		}
		for i := range a {
			if i == p {
				continue
			}
			f := a[i][p]
			for j := range a[i] {
				a[i][j] -= f * a[p][j]
			}
		}
	}
	for i := range a {
		a[i] = a[i][n:]
	}
	return a
}

// region transport

// rate returns the derivative of the components of a parallel field v along c at the time t:
// dv^k/dt = -G^k_ij (dc^i/dt) v^j.
func rate(g Metric, c Curve, t float64, v []float64) []float64 {
	p := c(Var(t, 0))
	x := make([]float64, len(p))
	for i := range p {
		x[i] = p[i].V
	}
	G := Christoffel(g, x)
	w := make([]float64, len(v))
	for k := range G {
		for i := range G[k] {
			for j := range G[k][i] {
				w[k] -= G[k][i][j] * p[i].D[0] * v[j]
			}
		}
	}
	return w
}

// Transport carries the vector v along the curve c from the time a to the time b, in n steps of order 4.
func Transport(g Metric, c Curve, v []float64, a, b float64, n int) []float64 {
	h := (b - a) / float64(n)
	for s := range n {
		t := a + float64(s)*h
		k1 := rate(g, c, t, v)
		k2 := rate(g, c, t+h/2, plus(v, h/2, k1))
		k3 := rate(g, c, t+h/2, plus(v, h/2, k2))
		k4 := rate(g, c, t+h, plus(v, h, k3))
		w := plus(plus(k1, 2, k2), 1, plus(k4, 2, k3))
		v = plus(v, h/6, w)
	}
	return v
}

// endregion

// plus returns v + s w.
func plus(v []float64, s float64, w []float64) []float64 {
	u := make([]float64, len(v))
	for i := range v {
		u[i] = v[i] + s*w[i]
	}
	return u
}

// Inner returns the inner product of v and w in the metric g at the point x.
func Inner(g Metric, x, v, w []float64) float64 {
	at := make([]Dual, len(x))
	for i := range x {
		at[i] = Const(x[i])
	}
	h, s := g(at), 0.0
	for i := range v {
		for j := range w {
			s += h[i][j].V * v[i] * w[j]
		}
	}
	return s
}

// Angle returns the angle in (-pi, pi] from v to w at the point x of a surface with the metric g, positive in the
// direction from the first coordinate vector to the second one.
func Angle(g Metric, x, v, w []float64) float64 {
	e1, e2 := []float64{1, 0}, []float64{0, 1}
	a, b, d := Inner(g, x, e1, e1), Inner(g, x, e1, e2), Inner(g, x, e2, e2)
	area := math.Sqrt(a*d - b*b)
	return math.Atan2(area*(v[0]*w[1]-v[1]*w[0]), Inner(g, x, v, w))
}

// Diagonal returns the metric of a surface with the coefficients a and b on the diagonal.
func Diagonal(a, b func(x []Dual) Dual) Metric {
	return func(x []Dual) [][]Dual { return [][]Dual{{a(x), {}}, {{}, b(x)}} }
}

func one([]Dual) Dual { return Const(1) }

// Sphere is the metric dphi^2 + sin^2(phi) dtheta^2 of the unit sphere; phi is the angle from the north pole.
var Sphere = Diagonal(one, func(x []Dual) Dual { return x[0].Sin().Mul(x[0].Sin()) })

// HalfPlane is the metric (dx^2 + dy^2)/y^2.
var HalfPlane = Diagonal(invSquare, invSquare)

func invSquare(x []Dual) Dual { return x[1].Mul(x[1]).Inv() }

// Ellipsoid returns the metric that R^3 induces on the ellipsoid with the half axes a, b, c, in the coordinates
// phi (the angle from the pole on the unit sphere) and theta: the point is (a sin phi cos theta, b sin phi sin
// theta, c cos phi).
func Ellipsoid(a, b, c float64) Metric {
	return func(x []Dual) [][]Dual {
		sp, cp, st, ct := x[0].Sin(), x[0].Cos(), x[1].Sin(), x[1].Cos()
		u := []Dual{cp.Mul(ct).Scale(a), cp.Mul(st).Scale(b), sp.Scale(-c)}
		v := []Dual{sp.Mul(st).Scale(-a), sp.Mul(ct).Scale(b), {}}
		return [][]Dual{{dot(u, u), dot(u, v)}, {dot(v, u), dot(v, v)}}
	}
}

// dot returns the inner product in R^3 of u and v.
func dot(u, v []Dual) Dual {
	s := Dual{}
	for i := range u {
		s = s.Add(u[i].Mul(v[i]))
	}
	return s
}

// Circle returns the closed curve (x0 + r cos t, y0 + r sin t), 0 <= t <= 2 pi, in the plane of the coordinates.
func Circle(x0, y0, r float64) Curve {
	return func(t Dual) []Dual {
		return []Dual{t.Cos().Scale(r).Add(Const(x0)), t.Sin().Scale(r).Add(Const(y0))}
	}
}

// Latitude returns the circle of latitude phi = p, with theta = t.
func Latitude(p float64) Curve {
	return func(t Dual) []Dual { return []Dual{Const(p), t} }
}

// Segment returns the segment from p, at t = 0, to q, at t = 1.
func Segment(p, q []float64) Curve {
	return func(t Dual) []Dual {
		x := make([]Dual, len(p))
		for i := range p {
			x[i] = t.Scale(q[i] - p[i]).Add(Const(p[i]))
		}
		return x
	}
}

// Square carries v around the square with the corner x and the sides s and t in the first two coordinates. The
// path goes along the first coordinate, along the second one, and back in the same order.
func Square(g Metric, x, v []float64, s, t float64, n int) []float64 {
	a, b := []float64{x[0] + s, x[1]}, []float64{x[0] + s, x[1] + t}
	d := []float64{x[0], x[1] + t}
	v = Transport(g, Segment(x, a), v, 0, 1, n)
	v = Transport(g, Segment(a, b), v, 0, 1, n)
	v = Transport(g, Segment(b, d), v, 0, 1, n)
	return Transport(g, Segment(d, x), v, 0, 1, n)
}

// EllipsoidCurvature returns the integral of the Gaussian curvature of the ellipsoid over the disc of centre
// (x0, y0) and radius r in the coordinates phi and theta, by the midpoint rule in the angle and Simpson's rule in
// the radius. The curvature times the area form is the area form of the Gauss map (G3).
func EllipsoidCurvature(a, b, c, x0, y0, r float64, n int) float64 {
	k := func(p, q float64) float64 {
		x, y, z := math.Sin(p)*math.Cos(q)/a, math.Sin(p)*math.Sin(q)/b, math.Cos(p)/c
		// K dA = sin(phi)/(abc (x^2 + y^2 + z^2)^(3/2)) dphi dtheta
		return math.Sin(p) / (a * b * c * math.Pow(x*x+y*y+z*z, 1.5))
	}
	sum := 0.0
	for i := range 2 * n {
		q := 2 * math.Pi * (float64(i) + 0.5) / float64(2*n)
		for j := range 2*n + 1 {
			w := 2.0
			if j%2 == 1 {
				w = 4
			}
			if j == 0 || j == 2*n {
				w = 1
			}
			s := r * float64(j) / float64(2*n)
			sum += w * s * k(x0+s*math.Cos(q), y0+s*math.Sin(q))
		}
	}
	return sum * (r / float64(2*n) / 3) * (2 * math.Pi / float64(2*n))
}
