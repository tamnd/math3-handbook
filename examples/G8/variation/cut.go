package variation

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/G8/jacobi"
)

// Exp gives the point exp_p(t u(a)) of a surface in R^m, where u(a) is the unit vector with the angle a.
type Exp func(a, t float64) []float64

// Torus is the exponential map of R^2/Z^2 at 0. The torus lies in R^4 as the product of two circles of length 1.
func Torus(a, t float64) []float64 {
	k := 2 * math.Pi
	x, y := k*t*math.Cos(a), k*t*math.Sin(a)
	return []float64{math.Cos(x) / k, math.Sin(x) / k, math.Cos(y) / k, math.Sin(y) / k}
}

// flow moves the point s[0:3] with the velocity s[3:6] along its geodesic of the ellipsoid for the time t, by steps of
// order 4 with a length of at most h.
func flow(e jacobi.Ellipsoid, s [6]float64, t, h float64) [6]float64 {
	rate := func(s [6]float64) (d [6]float64) {
		vv, mm := 0.0, 0.0
		for i := range 3 {
			w := 1 / (e[i] * e[i])
			vv, mm = vv+w*s[3+i]*s[3+i], mm+w*w*s[i]*s[i]
		}
		for i := range 3 {
			d[i], d[3+i] = s[3+i], -vv/mm*s[i]/(e[i]*e[i])
		}
		return d
	}
	plus := func(s [6]float64, t float64, d [6]float64) [6]float64 {
		for i := range s {
			s[i] += t * d[i]
		}
		return s
	}
	n := int(math.Ceil(t / h))
	q := t / float64(max(n, 1))
	for range n {
		k1 := rate(s)
		k2 := rate(plus(s, q/2, k1))
		k3 := rate(plus(s, q/2, k2))
		k4 := rate(plus(s, q, k3))
		s = plus(plus(plus(plus(s, q/6, k1), q/3, k2), q/3, k3), q/6, k4)
	}
	return s
}

// Ellipsoid is the exponential map at the point p of an ellipsoid, by steps with a length of at most h.
func Ellipsoid(e jacobi.Ellipsoid, p [3]float64, h float64) Exp {
	return func(a, t float64) []float64 {
		v := e.Direction(p, a)
		s := flow(e, [6]float64{p[0], p[1], p[2], v[0], v[1], v[2]}, t, h)
		return s[:3]
	}
}

// CurvatureAlong returns the curvature of the ellipsoid along the geodesic from p with the direction a, as a matrix
// with one entry, for calls with growing times.
func CurvatureAlong(e jacobi.Ellipsoid, p [3]float64, a, h float64) func(t float64) [][]float64 {
	v := e.Direction(p, a)
	s, now := [6]float64{p[0], p[1], p[2], v[0], v[1], v[2]}, 0.0
	return func(t float64) [][]float64 {
		s, now = flow(e, s, t-now, h), t
		return [][]float64{{e.Curvature([3]float64{s[0], s[1], s[2]})}}
	}
}

// region cut

// Fan holds the points at the times h, 2h, ... of the geodesics from p in equally many directions between 0 and 2 pi.
type Fan struct {
	F Exp
	H float64
	P [][][]float64 // P[j][k] is the point of the direction j at the time (k + 1)h
}

// NewFan computes the points for n directions up to the time end, with k times on each geodesic.
func NewFan(f Exp, end float64, n, k int) Fan {
	fan := Fan{F: f, H: end / float64(k), P: make([][][]float64, n)}
	for j := range fan.P {
		for i := range k {
			fan.P[j] = append(fan.P[j], f(2*math.Pi*float64(j)/float64(n), float64(i+1)*fan.H))
		}
	}
	return fan
}

// Cut returns the cut distance c in the direction a, and the direction b of a second shortest geodesic to the cut point.
// The points after the cut point, and only these, have a shorter geodesic. So a bisection over the times of the fan
// finds a time soon after the cut point. Then c and b solve F(a, c) = F(b, c).
func (f Fan) Cut(a float64) (c, b float64, ok bool) {
	lo, hi, b, s := 0, len(f.P[0])+1, 0.0, 0.0 // no shorter geodesic at the time lo, a shorter one at hi
	for hi-lo > 1 {
		m := (lo + hi) / 2
		if x, y, found := f.shorter(a, m); found {
			hi, b, s = m, x, y
		} else {
			lo = m
		}
	}
	if hi > len(f.P[0]) {
		return 0, 0, false
	}
	t := float64(hi) * f.H
	b, c, ok = solve(func(b, c float64) []float64 { return diff(f.F(a, c), f.F(b, c)) }, b, (s+t)/2)
	return c, b, ok && c > 0 && c <= t && apart(a, b) > 1e-3
}

// shorter looks for a direction b and a time s < mH with F(b, s) = F(a, mH). It starts Newton's method at each point
// of the fan that is nearer to F(a, mH) than its neighbours.
func (f Fan) shorter(a float64, m int) (b, s float64, ok bool) {
	t, n := float64(m)*f.H, len(f.P)
	q := f.F(a, t)
	d := func(j, k int) float64 {
		if k < 0 || k >= m {
			return math.Inf(1)
		}
		return dist(f.P[(j+n)%n][k], q)
	}
	for j := range n {
		for k := range m {
			if r := d(j, k); r > 2*f.H || r > d(j-1, k) || r > d(j+1, k) || r > d(j, k-1) || r > d(j, k+1) {
				continue
			}
			g := func(b, s float64) []float64 { return diff(f.F(b, s), q) }
			b, s, ok = solve(g, 2*math.Pi*float64(j)/float64(n), float64(k+1)*f.H)
			if ok && s > 0 && s < t-1e-9 && apart(a, b) > 1e-3 {
				return b, s, true
			}
		}
	}
	return 0, 0, false
}

// solve looks for a zero of g near (x, y) by the method of Gauss and Newton, with derivatives from central differences.
func solve(g func(x, y float64) []float64, x, y float64) (float64, float64, bool) {
	const e = 1e-5
	for range 20 {
		m := g(x, y)
		u, v := diff(g(x+e, y), g(x-e, y)), diff(g(x, y+e), g(x, y-e))
		uu, uv, vv := dot(u, u), dot(u, v), dot(v, v)
		D := (uu*vv - uv*uv) / (2 * e)
		dx, dy := (dot(m, u)*vv-dot(m, v)*uv)/D, (dot(m, v)*uu-dot(m, u)*uv)/D
		if D == 0 || math.Abs(dx) > 1 || math.Abs(dy) > 1 {
			return x, y, false
		}
		x, y = x-dx, y-dy
		if math.Hypot(dx, dy) < 1e-10 {
			return x, y, size(m) < 1e-6
		}
	}
	return x, y, false
}

// endregion

// apart returns the angle between the directions a and b, in [0, pi].
func apart(a, b float64) float64 { return math.Abs(math.Remainder(a-b, 2*math.Pi)) }

func diff(u, v []float64) []float64 {
	w := make([]float64, len(u))
	for i := range u {
		w[i] = u[i] - v[i]
	}
	return w
}

func dot(u, v []float64) float64 {
	s := 0.0
	for i := range u {
		s += u[i] * v[i]
	}
	return s
}

func dist(u, v []float64) float64 {
	s := 0.0
	for i := range u {
		s += (u[i] - v[i]) * (u[i] - v[i])
	}
	return math.Sqrt(s)
}

func size(u []float64) float64 { return math.Sqrt(dot(u, u)) }
