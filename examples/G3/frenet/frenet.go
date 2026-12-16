// Package frenet computes the Frenet frame, the curvature and the torsion of a space curve from its first three
// derivatives (G3 Chapter 1, alg:scv-frame), and rebuilds a unit speed curve from given curvature and torsion by
// the classical Runge-Kutta method with a repair of the frame (alg:scv-rebuild).
package frenet

import "math"

// Vec is a vector of R^3.
type Vec [3]float64

// Add returns u + v.
func (u Vec) Add(v Vec) Vec { return Vec{u[0] + v[0], u[1] + v[1], u[2] + v[2]} }

// Sub returns u - v.
func (u Vec) Sub(v Vec) Vec { return Vec{u[0] - v[0], u[1] - v[1], u[2] - v[2]} }

// Scale returns c u.
func (u Vec) Scale(c float64) Vec { return Vec{c * u[0], c * u[1], c * u[2]} }

// Dot returns the dot product u . v.
func (u Vec) Dot(v Vec) float64 { return u[0]*v[0] + u[1]*v[1] + u[2]*v[2] }

// Cross returns the cross product u x v.
func (u Vec) Cross(v Vec) Vec {
	return Vec{u[1]*v[2] - u[2]*v[1], u[2]*v[0] - u[0]*v[2], u[0]*v[1] - u[1]*v[0]}
}

// Norm returns the length of u.
func (u Vec) Norm() float64 { return math.Sqrt(u.Dot(u)) }

// Frame is the Frenet frame of a curve at one parameter, with the curvature and the torsion there.
type Frame struct {
	T, N, B    Vec
	Kappa, Tau float64
}

// region frame

// FrameOf returns the Frenet frame, the curvature and the torsion at a point where the curve has the derivatives
// d1, d2 and d3. The second result is false when d1 x d2 is 0 (to the tolerance eps), so that the frame is not
// defined there.
func FrameOf(d1, d2, d3 Vec, eps float64) (Frame, bool) {
	v := d1.Norm()
	c := d1.Cross(d2)
	cn := c.Norm()
	if v <= eps || cn <= eps*v*v {
		return Frame{}, false
	}
	t := d1.Scale(1 / v)
	b := c.Scale(1 / cn)
	n := b.Cross(t)
	kappa := cn / (v * v * v)
	tau := c.Dot(d3) / (cn * cn)
	return Frame{T: t, N: n, B: b, Kappa: kappa, Tau: tau}, true
}

// endregion

// Derivatives returns central difference approximations of the first three derivatives of the curve g at t, with
// the step h. The errors are of order h^2.
func Derivatives(g func(float64) Vec, t, h float64) (d1, d2, d3 Vec) {
	p2, p1, p0, m1, m2 := g(t+2*h), g(t+h), g(t), g(t-h), g(t-2*h)
	d1 = p1.Sub(m1).Scale(1 / (2 * h))
	d2 = p1.Sub(p0.Scale(2)).Add(m1).Scale(1 / (h * h))
	d3 = p2.Sub(p1.Scale(2)).Add(m1.Scale(2)).Sub(m2).Scale(1 / (2 * h * h * h))
	return d1, d2, d3
}

// State is a point of a curve with its frame: the unknowns of the Frenet system.
type State struct {
	P, T, N, B Vec
}

// rate returns the right side of the Frenet system at s: P' = T, T' = k N, N' = -k T + t B, B' = -t N.
func rate(x State, k, t float64) State {
	return State{
		P: x.T,
		T: x.N.Scale(k),
		N: x.T.Scale(-k).Add(x.B.Scale(t)),
		B: x.N.Scale(-t),
	}
}

func (x State) step(d State, h float64) State {
	return State{x.P.Add(d.P.Scale(h)), x.T.Add(d.T.Scale(h)), x.N.Add(d.N.Scale(h)), x.B.Add(d.B.Scale(h))}
}

// Repair makes the frame of x orthonormal again by the Gram-Schmidt process on T and N, and B = T x N.
func Repair(x State) State {
	t := x.T.Scale(1 / x.T.Norm())
	n := x.N.Sub(t.Scale(x.N.Dot(t)))
	n = n.Scale(1 / n.Norm())
	return State{P: x.P, T: t, N: n, B: t.Cross(n)}
}

// Drift returns the largest entry of |F F^T - I| for the frame F of x, the distance of the frame from an
// orthonormal one.
func Drift(x State) float64 {
	f := [3]Vec{x.T, x.N, x.B}
	worst := 0.0
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			d := f[i].Dot(f[j])
			if i == j {
				d--
			}
			worst = math.Max(worst, math.Abs(d))
		}
	}
	return worst
}

// region rk4

// Rebuild solves the Frenet system with the curvature kappa and the torsion tau on [0, L] by n steps of the
// classical Runge-Kutta method, from the state x0 at s = 0. If repair is true, it repairs the frame after each
// step. It returns the n + 1 states at s = 0, h, ..., L.
func Rebuild(kappa, tau func(float64) float64, x0 State, L float64, n int, repair bool) []State {
	h := L / float64(n)
	out := make([]State, n+1)
	out[0] = x0
	x := x0
	for i := 0; i < n; i++ {
		s := float64(i) * h
		k1 := rate(x, kappa(s), tau(s))
		k2 := rate(x.step(k1, h/2), kappa(s+h/2), tau(s+h/2))
		k3 := rate(x.step(k2, h/2), kappa(s+h/2), tau(s+h/2))
		k4 := rate(x.step(k3, h), kappa(s+h), tau(s+h))
		x = State{
			P: x.P.Add(k1.P.Add(k2.P.Scale(2)).Add(k3.P.Scale(2)).Add(k4.P).Scale(h / 6)),
			T: x.T.Add(k1.T.Add(k2.T.Scale(2)).Add(k3.T.Scale(2)).Add(k4.T).Scale(h / 6)),
			N: x.N.Add(k1.N.Add(k2.N.Scale(2)).Add(k3.N.Scale(2)).Add(k4.N).Scale(h / 6)),
			B: x.B.Add(k1.B.Add(k2.B.Scale(2)).Add(k3.B.Scale(2)).Add(k4.B).Scale(h / 6)),
		}
		if repair {
			x = Repair(x)
		}
		out[i+1] = x
	}
	return out
}

// endregion

// Standard is the state at the origin with the standard basis as frame.
func Standard() State {
	return State{T: Vec{1, 0, 0}, N: Vec{0, 1, 0}, B: Vec{0, 0, 1}}
}
