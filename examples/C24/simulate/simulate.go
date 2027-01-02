// Package simulate computes the examples of C24 Chapter 1, "Feedback and
// the control problem".
//
// It solves x' = f(x, u) by Runge-Kutta steps for a control that is
// constant on each sampling step, computes the endpoint map and its
// derivative, the matrix exponential and the sampled system (A_d, B_d), and
// runs Routh's step and the minors of Hurwitz in exact rational arithmetic.
package simulate

import "math"

// Field is the right side f(x, u) of a control system.
type Field func(x, u []float64) []float64

// axpy returns x + a y.
func axpy(x []float64, a float64, y []float64) []float64 {
	z := make([]float64, len(x))
	for i := range x {
		z[i] = x[i] + a*y[i]
	}
	return z
}

// RK4Step makes one classical Runge-Kutta step of length dt for
// x' = f(x, u) with the control value u held fixed.
func RK4Step(f Field, x, u []float64, dt float64) []float64 {
	k1 := f(x, u)
	k2 := f(axpy(x, dt/2, k1), u)
	k3 := f(axpy(x, dt/2, k2), u)
	k4 := f(axpy(x, dt, k3), u)
	y := make([]float64, len(x))
	for i := range x {
		y[i] = x[i] + dt*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6
	}
	return y
}

// Endpoint returns x(N h) for the control that equals us[k] on
// [k h, (k + 1) h), with sub Runge-Kutta steps in each sampling step.
func Endpoint(f Field, x0 []float64, us [][]float64, h float64, sub int) []float64 {
	x := x0
	for _, u := range us {
		for j := 0; j < sub; j++ {
			x = RK4Step(f, x, u, h/float64(sub))
		}
	}
	return x
}

// Jacobians gives the matrices A = D_x f(x, u) and B = D_u f(x, u).
type Jacobians func(x, u []float64) (A, B [][]float64)

// EndpointDerivative returns D E_T(x0, u)(eta, v) for the controls us and
// the direction vs, both constant on the sampling steps. It solves the
// system for x together with the variational equation
// z' = A(t) z + B(t) v(t), z(0) = eta.
func EndpointDerivative(f Field, jac Jacobians, x0 []float64, us [][]float64,
	eta []float64, vs [][]float64, h float64, sub int) []float64 {
	n := len(x0)
	g := func(w, uv []float64) []float64 {
		m := len(uv) / 2
		u, v := uv[:m], uv[m:]
		x, z := w[:n], w[n:]
		A, B := jac(x, u)
		out := append([]float64{}, f(x, u)...)
		for i := 0; i < n; i++ {
			s := 0.0
			for j := 0; j < n; j++ {
				s += A[i][j] * z[j]
			}
			for j := 0; j < m; j++ {
				s += B[i][j] * v[j]
			}
			out = append(out, s)
		}
		return out
	}
	w0 := append(append([]float64{}, x0...), eta...)
	uvs := make([][]float64, len(us))
	for k := range us {
		uvs[k] = append(append([]float64{}, us[k]...), vs[k]...)
	}
	return Endpoint(g, w0, uvs, h, sub)[n:]
}

// FirstCrossing integrates x' = f(x, u0) from x0 with the step dt and
// returns the first time at which component i reaches the level c, found by
// linear interpolation in the last step. It returns NaN if this does not
// happen before tmax.
func FirstCrossing(f Field, x0, u0 []float64, i int, c, dt, tmax float64) float64 {
	x := x0
	for t := 0.0; t < tmax; t += dt {
		y := RK4Step(f, x, u0, dt)
		if y[i] >= c {
			return t + dt*(c-x[i])/(y[i]-x[i])
		}
		x = y
	}
	return math.NaN()
}
