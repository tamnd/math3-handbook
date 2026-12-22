package comparison

import "math"

// Surface is a level set of the function A1 x^2 + A2 y^2 + A3 z^2 + B z in R^3.
type Surface struct {
	A [3]float64
	B float64
}

// Ellipsoid returns the ellipsoid with the half axes a, b, c.
func Ellipsoid(a, b, c float64) Surface {
	return Surface{A: [3]float64{1 / (a * a), 1 / (b * b), 1 / (c * c)}}
}

// Paraboloid is the surface z = (x^2 + y^2)/2.
var Paraboloid = Surface{A: [3]float64{1, 1, 0}, B: -2}

// normal returns half of the gradient of the function at x.
func (s Surface) normal(x [3]float64) [3]float64 {
	return [3]float64{s.A[0] * x[0], s.A[1] * x[1], s.A[2]*x[2] + s.B/2}
}

// Curvature returns K at the point x.
func (s Surface) Curvature(x [3]float64) float64 {
	m := s.normal(x)
	mm := dot(m, m)
	return (m[0]*m[0]*s.A[1]*s.A[2] + m[1]*m[1]*s.A[2]*s.A[0] + m[2]*m[2]*s.A[0]*s.A[1]) / (mm * mm)
}

// turn returns the tangent vector v at x after a quarter turn in the tangent plane.
func (s Surface) turn(x, v [3]float64) [3]float64 {
	m := s.normal(x)
	r := 1 / math.Sqrt(dot(m, m))
	return [3]float64{r * (m[1]*v[2] - m[2]*v[1]), r * (m[2]*v[0] - m[0]*v[2]), r * (m[0]*v[1] - m[1]*v[0])}
}

// tangent returns the unit vector in the direction of the tangential part of w at x.
func (s Surface) tangent(x, w [3]float64) [3]float64 {
	m := s.normal(x)
	w = add(w, -dot(m, w)/dot(m, m), m)
	return add([3]float64{}, 1/math.Sqrt(dot(w, w)), w)
}

// state holds a point, the velocity, and a solution j of Jacobi's equation with the derivative k.
type state struct {
	x, v [3]float64
	j, k float64
}

func (s Surface) rate(q state) state {
	m, w := s.normal(q.x), 0.0
	for i := range 3 {
		w += s.A[i] * q.v[i] * q.v[i]
	}
	return state{q.v, add([3]float64{}, -w/dot(m, m), m), q.k, -s.Curvature(q.x) * q.j}
}

func (q state) plus(t float64, d state) state {
	return state{add(q.x, t, d.x), add(q.v, t, d.v), q.j + t*d.j, q.k + t*d.k}
}

// flow follows the geodesic from x with the unit velocity v for the time t, by steps of order 4 of at most h.
func (s Surface) flow(x, v [3]float64, t, h float64) state {
	n := max(1, int(math.Ceil(t/h)))
	q, h := state{x: x, v: v, k: 1}, t/float64(n)
	for range n {
		k1 := s.rate(q)
		k2 := s.rate(q.plus(h/2, k1))
		k3 := s.rate(q.plus(h/2, k2))
		k4 := s.rate(q.plus(h, k3))
		q = q.plus(h/6, k1).plus(h/3, k2).plus(h/3, k3).plus(h/6, k4)
	}
	return q
}

// region hinge

// Shoot looks for a geodesic from x to y by Newton's method, from the unit vector v at x and the length t. The
// derivative of the end is the velocity for t, and j times the normal vector for the angle of v.
func (s Surface) Shoot(x, y, v [3]float64, t, h float64) (float64, [3]float64, bool) {
	for range 30 {
		q := s.flow(x, v, t, h)
		d := add(y, -1, q.x)
		along, across := dot(d, q.v), dot(d, s.turn(q.x, q.v))/q.j
		if math.Abs(along)+math.Abs(across) < 1e-11 {
			return t, v, dot(d, d) < 1e-10
		}
		a := max(-0.5, min(0.5, across))
		v = s.tangent(x, add(add([3]float64{}, math.Cos(a), v), math.Sin(a), s.turn(x, v)))
		t = max(t/2, t+max(-0.5, min(0.5, along)))
	}
	return 0, v, false
}

// Hinge returns the ends x and y of the geodesics from p with the lengths a, b. The first has the direction u, and
// the angle at p is g. The last result is the length of a geodesic from x to y, which starts near the chord.
func (s Surface) Hinge(p, u [3]float64, a, b, g, h float64) (x, y [3]float64, d float64, ok bool) {
	u = s.tangent(p, u)
	w := add(add([3]float64{}, math.Cos(g), u), math.Sin(g), s.turn(p, u))
	x, y = s.flow(p, u, a, h).x, s.flow(p, w, b, h).x
	c := add(y, -1, x)
	d, _, ok = s.Shoot(x, y, s.tangent(x, c), math.Sqrt(dot(c, c)), h)
	return x, y, d, ok
}

// endregion

func dot(u, v [3]float64) float64 { return u[0]*v[0] + u[1]*v[1] + u[2]*v[2] }

func add(u [3]float64, t float64, v [3]float64) [3]float64 {
	return [3]float64{u[0] + t*v[0], u[1] + t*v[1], u[2] + t*v[2]}
}
