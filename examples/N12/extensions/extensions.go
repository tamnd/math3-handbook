// Package extensions computes the examples of N12 Chapter 2: the
// eigenvalues of the Robin extensions of -d^2/dx^2 on (0, 1) by bisection
// (alg:sadj-robin-eigenvalues), and the center and radius of Weyl's circle
// at b for -d^2/dx^2 + q on (0, infinity) by the Runge-Kutta method
// (alg:sadj-weyl-circle).
//
// The Robin condition is u'(0) = h u(0), u'(1) = -h u(1). It is symmetric
// under x -> 1 - x, so the eigenfunctions are even or odd about 1/2. For
// lambda = k^2 > 0 the even function cos k(x - 1/2) is an eigenfunction
// when F_e = k sin(k/2) - h cos(k/2) = 0, and the odd function
// sin k(x - 1/2) when F_o = cos(k/2) + (h/k) sin(k/2) = 0. For
// lambda = -kappa^2 < 0, cosh and sinh give
// F_e = -kappa sinh(kappa/2) - h cosh(kappa/2) and
// F_o = cosh(kappa/2) + (h/kappa) sinh(kappa/2), and at lambda = 0,
// F_e = -h and F_o = 1 + h/2.
//
// Weyl's circle uses the solutions theta and phi of -(u')' + q u = z u with
// theta(0) = cos(alpha), theta'(0) = -sin(alpha), phi(0) = sin(alpha),
// phi'(0) = cos(alpha), and P = the integral of |phi|^2 over [0, b]. With
// e = (conj(theta) phi' - conj(theta') phi)(b) / (2i) and y = Im z, the
// circle has the center conj(e) / (y P) and the radius 1 / (2 y P).
package extensions

import (
	"math"
	"math/cmplx"
	"sort"
)

// RobinEven is F_e(lambda) for the parameter h.
func RobinEven(h, lambda float64) float64 {
	switch {
	case lambda > 0:
		k := math.Sqrt(lambda)
		return k*math.Sin(k/2) - h*math.Cos(k/2)
	case lambda < 0:
		k := math.Sqrt(-lambda)
		return -k*math.Sinh(k/2) - h*math.Cosh(k/2)
	}
	return -h
}

// RobinOdd is F_o(lambda) for the parameter h.
func RobinOdd(h, lambda float64) float64 {
	switch {
	case lambda > 0:
		k := math.Sqrt(lambda)
		return math.Cos(k/2) + h*math.Sin(k/2)/k
	case lambda < 0:
		k := math.Sqrt(-lambda)
		return math.Cosh(k/2) + h*math.Sinh(k/2)/k
	}
	return 1 + h/2
}

// bisect returns a root of f in [a, b], where f(a) = 0 or f changes sign,
// to the width 1e-12.
func bisect(f func(float64) float64, a, b float64) float64 {
	fa := f(a)
	if fa == 0 {
		return a
	}
	for i := 0; i < 200 && b-a > 1e-12; i++ {
		m := (a + b) / 2
		fm := f(m)
		if fm == 0 {
			return m
		}
		if fa*fm < 0 {
			b = m
		} else {
			a, fa = m, fm
		}
	}
	return (a + b) / 2
}

// RobinEigenvalues returns the n smallest eigenvalues of -d^2/dx^2 on
// (0, 1) with u'(0) = h u(0) and u'(1) = -h u(1), found by walking with
// the given step and bisecting.
func RobinEigenvalues(h float64, n int, step float64) []float64 {
	evenFn := func(l float64) float64 { return RobinEven(h, l) }
	oddFn := func(l float64) float64 { return RobinOdd(h, l) }
	// region robin
	lo := -1.0
	if h < 0 {
		lo = -(2*math.Abs(h)+2)*(2*math.Abs(h)+2) - 1
	}
	var roots []float64
	for _, f := range []func(float64) float64{evenFn, oddFn} {
		found := 0
		for a := lo; found < n; a += step {
			b := a + step
			if fa, fb := f(a), f(b); fa == 0 || fa*fb < 0 {
				roots = append(roots, bisect(f, a, b))
				found++
			}
		}
	}
	sort.Float64s(roots)
	return roots[:n]
	// endregion
}

// state is (theta, theta', phi, phi', P).
type state [5]complex128

// weylRHS is the right side of the system (theta')' = (q - z) theta,
// (phi')' = (q - z) phi, P' = |phi|^2.
func weylRHS(q func(float64) float64, z complex128, x float64, s state) state {
	c := complex(q(x), 0) - z
	a := cmplx.Abs(s[2])
	return state{s[1], c * s[0], s[3], c * s[2], complex(a*a, 0)}
}

// axpy returns s + t d.
func axpy(s state, t float64, d state) state {
	var r state
	for i := range s {
		r[i] = s[i] + complex(t, 0)*d[i]
	}
	return r
}

// WeylCircle returns the center and the radius of Weyl's circle at b for
// -(u')' + q u = z u with Im z > 0 and the angle alpha at 0, computed with n
// steps of the classical Runge-Kutta method.
func WeylCircle(q func(float64) float64, z complex128, alpha, b float64, n int) (complex128, float64) {
	s := state{
		complex(math.Cos(alpha), 0), complex(-math.Sin(alpha), 0),
		complex(math.Sin(alpha), 0), complex(math.Cos(alpha), 0), 0,
	}
	h := b / float64(n)
	for j := 0; j < n; j++ {
		x := float64(j) * h
		k1 := weylRHS(q, z, x, s)
		k2 := weylRHS(q, z, x+h/2, axpy(s, h/2, k1))
		k3 := weylRHS(q, z, x+h/2, axpy(s, h/2, k2))
		k4 := weylRHS(q, z, x+h, axpy(s, h, k3))
		for i := range s {
			s[i] += complex(h/6, 0) * (k1[i] + 2*k2[i] + 2*k3[i] + k4[i])
		}
	}
	y := imag(z)
	p := real(s[4])
	e := (cmplx.Conj(s[0])*s[3] - cmplx.Conj(s[1])*s[2]) / complex(0, 2)
	return cmplx.Conj(e) / complex(y*p, 0), 1 / (2 * y * p)
}
