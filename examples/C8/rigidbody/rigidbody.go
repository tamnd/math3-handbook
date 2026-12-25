// Package rigidbody computes motions of rigid bodies with a fixed point:
// Euler's equations by the classical Runge-Kutta method (alg:rigb-euler), the
// rotation itself by steps in the group SO(3) (alg:rigb-lie-step) or with unit
// quaternions, the time between two flips by an elliptic integral, and the
// heavy symmetric top in Euler angles (alg:rigb-top) (C8 Chapter 6).
package rigidbody

import "math"

// Vec is a vector of R^3, and Mat is a 3 x 3 matrix by rows.
type (
	Vec [3]float64
	Mat [3][3]float64
)

// Cross is the vector product a x b.
func Cross(a, b Vec) Vec {
	return Vec{a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]}
}

// Dot is the scalar product, and Norm the length.
func Dot(a, b Vec) float64 { return a[0]*b[0] + a[1]*b[1] + a[2]*b[2] }

// Norm is the length of a.
func Norm(a Vec) float64 { return math.Sqrt(Dot(a, a)) }

// Add returns a + c b.
func Add(a Vec, c float64, b Vec) Vec {
	return Vec{a[0] + c*b[0], a[1] + c*b[1], a[2] + c*b[2]}
}

// Apply returns R b, and Mul returns the product A B.
func (r Mat) Apply(b Vec) Vec { return Vec{Dot(r[0], b), Dot(r[1], b), Dot(r[2], b)} }

// Mul returns the product A B.
func (r Mat) Mul(b Mat) (c Mat) {
	for i := range c {
		for j := range c[i] {
			c[i][j] = r[i][0]*b[0][j] + r[i][1]*b[1][j] + r[i][2]*b[2][j]
		}
	}
	return c
}

// Identity is the unit matrix.
var Identity = Mat{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}

// Defect is the largest entry of |R^T R - I|.
func Defect(r Mat) float64 {
	worst := 0.0
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			s := r[0][i]*r[0][j] + r[1][i]*r[1][j] + r[2][i]*r[2][j]
			worst = math.Max(worst, math.Abs(s-Identity[i][j]))
		}
	}
	return worst
}

// RK4 makes one step of size h of the classical Runge-Kutta method for y' = f(y).
func RK4(f func([]float64) []float64, y []float64, h float64) []float64 {
	at := func(c float64, k []float64) []float64 {
		z := make([]float64, len(y))
		for i := range z {
			z[i] = y[i] + c*k[i]
		}
		return z
	}
	k1 := f(y)
	k2 := f(at(h/2, k1))
	k3 := f(at(h/2, k2))
	k4 := f(at(h, k3))
	z := make([]float64, len(y))
	for i := range z {
		z[i] = y[i] + h/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i])
	}
	return z
}

// Momentum returns M = (I1 w1, I2 w2, I3 w3).
func Momentum(I, w Vec) Vec { return Vec{I[0] * w[0], I[1] * w[1], I[2] * w[2]} }

// Euler is the right side of Euler's equations, w' = I^(-1)(M x w).
func Euler(I, w Vec) Vec {
	n := Cross(Momentum(I, w), w)
	return Vec{n[0] / I[0], n[1] / I[1], n[2] / I[2]}
}

// EulerStep makes one Runge-Kutta step of size h for Euler's equations.
func EulerStep(I, w Vec, h float64) Vec {
	k1 := Euler(I, w)
	k2 := Euler(I, Add(w, h/2, k1))
	k3 := Euler(I, Add(w, h/2, k2))
	k4 := Euler(I, Add(w, h, k3))
	return Add(Add(Add(Add(w, h/6, k1), h/3, k2), h/3, k3), h/6, k4)
}

// Energy is the kinetic energy (1/2) M.w.
func Energy(I, w Vec) float64 { return Dot(Momentum(I, w), w) / 2 }

// Drift returns the largest changes of E and of |M|^2 over n steps of size h.
func Drift(I, w Vec, h float64, n int) (dE, dM float64) {
	e, m := Energy(I, w), Momentum(I, w)
	m2 := Dot(m, m)
	for i := 0; i < n; i++ {
		w = EulerStep(I, w, h)
		m = Momentum(I, w)
		dE = math.Max(dE, math.Abs(Energy(I, w)-e))
		dM = math.Max(dM, math.Abs(Dot(m, m)-m2))
	}
	return dE, dM
}

// GrowthRate is the rate of growth of a small error at the rotation (0, c, 0).
func GrowthRate(I Vec, c float64) float64 {
	return math.Abs(c) * math.Sqrt((I[2]-I[1])*(I[1]-I[0])/(I[0]*I[2]))
}

// FlipTimes starts at w with w[2] = 0 and w[1] > 0, a largest value of w[1],
// and returns the first n times at which w[2] changes sign, by linear
// interpolation: there w[1] has its least and its largest values in turn.
func FlipTimes(I, w Vec, h float64, n int) []float64 {
	var out []float64
	t := 0.0
	w = EulerStep(I, w, h)
	t += h
	for len(out) < n {
		v := EulerStep(I, w, h)
		if v[2]*w[2] <= 0 {
			out = append(out, t+h*w[2]/(w[2]-v[2]))
		}
		w, t = v, t+h
	}
	return out
}

// EllipticK is the complete elliptic integral K(k), by the arithmetic-geometric mean.
func EllipticK(k float64) float64 {
	a, b := 1.0, math.Sqrt((1-k)*(1+k))
	for math.Abs(a-b) > 1e-15*a {
		a, b = (a+b)/2, math.Sqrt(a*b)
	}
	return math.Pi / (2 * a)
}

// FlipTime returns the time 2K(k)/(s a) between two turning points of w2 for
// a body with I1 < I2 < I3, from the constants e2 = 2E and m2 = |M|^2.
func FlipTime(I Vec, e2, m2 float64) float64 {
	a := math.Sqrt((e2*I[2] - m2) / (I[1] * (I[2] - I[1])))
	b := math.Sqrt((m2 - e2*I[0]) / (I[1] * (I[1] - I[0])))
	if a < b {
		a, b = b, a
	}
	s := math.Sqrt((I[2] - I[1]) * (I[1] - I[0]) / (I[0] * I[2]))
	return 2 * EllipticK(b/a) / (s * a)
}

// Exp returns the rotation e^(hat w) by Rodrigues' formula.
func Exp(w Vec) Mat {
	t := Norm(w)
	a, b := 1.0, 0.5 // the limits of sin t/t and (1 - cos t)/t^2 at t = 0
	if t > 0 {
		s := math.Sin(t/2) / t
		a, b = math.Sin(t)/t, 2*s*s
	}
	x, y, z := w[0], w[1], w[2]
	c := math.Cos(t)
	return Mat{
		{c + b*x*x, b*x*y - a*z, b*x*z + a*y},
		{b*x*y + a*z, c + b*y*y, b*y*z - a*x},
		{b*x*z - a*y, b*y*z + a*x, c + b*z*z},
	}
}

// region lie

// LieStep moves w and R by the time h: R is multiplied by the rotation with
// the angular velocity w(t + h/2) of the middle of the step.
func LieStep(I, w Vec, r Mat, h float64) (Vec, Mat) {
	mid := EulerStep(I, w, h/2)
	r = r.Mul(Exp(Vec{h * mid[0], h * mid[1], h * mid[2]}))
	return EulerStep(I, mid, h/2), r
}

// endregion

// NaiveStep moves w and the nine entries of R by a Runge-Kutta step for
// w' = Euler, R' = R hat w. It leaves the group SO(3).
func NaiveStep(I, w Vec, r Mat, h float64) (Vec, Mat) {
	y := []float64{w[0], w[1], w[2]}
	for i := range r {
		y = append(y, r[i][:]...)
	}
	y = RK4(func(y []float64) []float64 {
		w := Vec{y[0], y[1], y[2]}
		d := Euler(I, w)
		out := []float64{d[0], d[1], d[2]}
		for i := 0; i < 3; i++ {
			// The row r of R becomes r hat w = r x w.
			c := Cross(Vec{y[3+3*i], y[4+3*i], y[5+3*i]}, w)
			out = append(out, c[0], c[1], c[2])
		}
		return out
	}, y, h)
	w = Vec{y[0], y[1], y[2]}
	for i := range r {
		r[i] = Vec{y[3+3*i], y[4+3*i], y[5+3*i]}
	}
	return w, r
}

// Quat is a quaternion a + b i + c j + d k.
type Quat [4]float64

// Mul is the product p q of quaternions.
func (p Quat) Mul(q Quat) Quat {
	return Quat{
		p[0]*q[0] - p[1]*q[1] - p[2]*q[2] - p[3]*q[3],
		p[0]*q[1] + p[1]*q[0] + p[2]*q[3] - p[3]*q[2],
		p[0]*q[2] - p[1]*q[3] + p[2]*q[0] + p[3]*q[1],
		p[0]*q[3] + p[1]*q[2] - p[2]*q[1] + p[3]*q[0],
	}
}

// QuatStep is LieStep with a unit quaternion in place of the matrix. It
// divides by the length at the end, which removes the rounding error.
func QuatStep(I, w Vec, q Quat, h float64) (Vec, Quat) {
	mid := EulerStep(I, w, h/2)
	n := Norm(mid)
	f := h / 2 // the limit of sin(h n/2)/n at n = 0
	if n > 0 {
		f = math.Sin(h*n/2) / n
	}
	q = q.Mul(Quat{math.Cos(h * n / 2), f * mid[0], f * mid[1], f * mid[2]})
	l := math.Sqrt(q[0]*q[0] + q[1]*q[1] + q[2]*q[2] + q[3]*q[3])
	for i := range q {
		q[i] /= l
	}
	return EulerStep(I, mid, h/2), q
}

// Rotation is the matrix of v -> q v q^(-1) for a unit quaternion q.
func (p Quat) Rotation() Mat {
	a, b, c, d := p[0], p[1], p[2], p[3]
	return Mat{
		{1 - 2*(c*c+d*d), 2 * (b*c - a*d), 2 * (b*d + a*c)},
		{2 * (b*c + a*d), 1 - 2*(b*b+d*d), 2 * (c*d - a*b)},
		{2 * (b*d - a*c), 2 * (c*d + a*b), 1 - 2*(b*b+c*c)},
	}
}

// Top is a Lagrange top: the moments I1 = I2 and I3 about the fixed point, the
// product m g l, and the two constants Mz and M3 of the motion.
type Top struct{ I1, I3, MGL, Mz, M3 float64 }

// Potential is the effective potential of the angle a of the axis.
func (t Top) Potential(a float64) float64 {
	s, c := math.Sincos(a)
	d := t.Mz - t.M3*c
	return d*d/(2*t.I1*s*s) + t.MGL*c
}

// Field is the right side for y = (phi, theta, psi, theta').
func (t Top) Field(y []float64) []float64 {
	s, c := math.Sincos(y[1])
	p := (t.Mz - t.M3*c) / (t.I1 * s * s) // phi'
	return []float64{p, y[3], t.M3/t.I3 - p*c,
		p*(t.I1*p*c-t.M3)*s/t.I1 + t.MGL*s/t.I1}
}

// Energy is the energy without the constant part M3^2/(2 I3).
func (t Top) Energy(y []float64) float64 {
	return t.I1*y[3]*y[3]/2 + t.Potential(y[1])
}

// Range returns the least and the largest angle of the axis over n steps from y.
func (t Top) Range(y []float64, h float64, n int) (lo, hi float64) {
	lo, hi = y[1], y[1]
	for i := 0; i < n; i++ {
		y = RK4(t.Field, y, h)
		lo, hi = math.Min(lo, y[1]), math.Max(hi, y[1])
	}
	return lo, hi
}

// Heavy is the field of a heavy rigid body for y = (w, g): w is the angular
// velocity and g the upward unit vector, both in the body, and mgc is m g
// times the vector to the center of mass.
func Heavy(I, mgc Vec) func([]float64) []float64 {
	return func(y []float64) []float64 {
		w, g := Vec{y[0], y[1], y[2]}, Vec{y[3], y[4], y[5]}
		n := Add(Cross(Momentum(I, w), w), -1, Cross(mgc, g))
		d := Cross(g, w)
		return []float64{n[0] / I[0], n[1] / I[1], n[2] / I[2], d[0], d[1], d[2]}
	}
}

// Kovalevskaya is the fourth integral for I = (2, 2, 1) and mgc = (mu, 0, 0).
func Kovalevskaya(mu float64, y []float64) float64 {
	a := y[0]*y[0] - y[1]*y[1] - mu*y[3]
	b := 2*y[0]*y[1] - mu*y[4]
	return a*a + b*b
}
