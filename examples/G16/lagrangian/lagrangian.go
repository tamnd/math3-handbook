// Package lagrangian computes tangent spaces, areas and Maslov indices of
// Lagrangian submanifolds of R^{2n} = C^n, and small maps of the torus that
// come from a function of the midpoint.
package lagrangian

import (
	"math"
	"math/cmplx"
)

// Omega is the form sum dq_j ^ dp_j on C^n with z_j = q_j + i p_j.
func Omega(v, w []complex128) float64 {
	s := 0.0
	for j := range v {
		s += imag(cmplx.Conj(v[j]) * w[j])
	}
	return s
}

// Defect returns the largest |omega(u, v)| over the coordinate vectors of the
// map f at the point x, with central differences of step h.
func Defect(f func([]float64) []complex128, x []float64, h float64) float64 {
	var vs [][]complex128
	for i := range x {
		a, b := append([]float64{}, x...), append([]float64{}, x...)
		a[i] += h
		b[i] -= h
		fa, fb := f(a), f(b)
		v := make([]complex128, len(fa))
		for j := range v {
			v[j] = (fa[j] - fb[j]) / complex(2*h, 0)
		}
		vs = append(vs, v)
	}
	worst := 0.0
	for i := range vs {
		for j := range vs {
			worst = math.Max(worst, math.Abs(Omega(vs[i], vs[j])))
		}
	}
	return worst
}

// region loop
// AreaAndIndex takes the points of a closed curve in the plane. It returns
// the integral of -p dq and the Maslov index.
func AreaAndIndex(z []complex128) (area float64, index int) {
	n, turn := len(z), 0.0
	for k := range z {
		a, b, c := z[k], z[(k+1)%n], z[(k+2)%n]
		area += imag(cmplx.Conj(a)*b) / 2
		u, v := b-a, c-b
		turn += cmplx.Phase((v * v) / (u * u))
	}
	return area, int(math.Round(turn / (2 * math.Pi)))
}

// endregion

// Curve returns n points of the closed curve f with period 1.
func Curve(f func(t float64) complex128, n int) []complex128 {
	z := make([]complex128, n)
	for k := range z {
		z[k] = f(float64(k) / float64(n))
	}
	return z
}

// IndexOfFrames returns the Maslov index of the loop of the Lagrangian planes
// in C^2 that are spanned over R by the two columns of frame(t).
func IndexOfFrames(frame func(t float64) [2][2]complex128, n int) int {
	rho := func(t float64) complex128 {
		m := frame(t)
		d := m[0][0]*m[1][1] - m[0][1]*m[1][0]
		return d * d / complex(cmplx.Abs(d)*cmplx.Abs(d), 0)
	}
	turn := 0.0
	for k := 0; k < n; k++ {
		turn += cmplx.Phase(rho(float64(k+1)/float64(n)) / rho(float64(k)/float64(n)))
	}
	return int(math.Round(turn / (2 * math.Pi)))
}

// Flow moves z along the field of the pendulum p^2/2 - cos q with the
// friction c for the time T, with n Runge-Kutta steps.
func Flow(z complex128, c, T float64, n int) complex128 {
	field := func(z complex128) complex128 {
		return complex(imag(z), -math.Sin(real(z))-c*imag(z))
	}
	d := complex(T/float64(n), 0)
	for i := 0; i < n; i++ {
		k1 := field(z)
		k2 := field(z + d*k1/2)
		k3 := field(z + d*k2/2)
		k4 := field(z + d*k3)
		z += d * (k1 + 2*k2 + 2*k3 + k4) / 6
	}
	return z
}

// Three is the function cos 2 pi X + cos 2 pi Y + cos 2 pi (X + Y), with its
// two partial derivatives.
func Three(X, Y float64) (f, fx, fy float64) {
	const c = 2 * math.Pi
	s := math.Sin(c * (X + Y))
	return math.Cos(c*X) + math.Cos(c*Y) + math.Cos(c*(X+Y)), -c * (math.Sin(c*X) + s), -c * (math.Sin(c*Y) + s)
}

// Midpoint solves Q = q + eps f_Y, P = p - eps f_X, where the derivatives of
// f are taken at the midpoint of (q, p) and (Q, P).
func Midpoint(f func(X, Y float64) (v, fx, fy float64), eps, q, p float64) (Q, P float64) {
	Q, P = q, p
	for i := 0; i < 200; i++ {
		_, fx, fy := f((q+Q)/2, (p+P)/2)
		Q, P = q+eps*fy, p-eps*fx
	}
	return Q, P
}
