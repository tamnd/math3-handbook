package steepest

import (
	"math"
	"math/cmplx"
)

// region airy
// Airy returns the trapezoidal rule with the step h and the nodes 0, h, ...,
// (n-1)h for the integral of Ai(x) on the path of steepest descent. The
// argument of x must be between -pi/3 and pi/3.
func Airy(x complex128, h float64, n int) complex128 {
	zeta := 2 * x * cmplx.Sqrt(x) / 3
	sum := cmplx.Exp(-zeta) / 2
	for k := 1; k < n; k++ {
		t := complex(float64(k)*h, 0)
		sum += cmplx.Exp(-zeta*cmplx.Cosh(3*t)) * cmplx.Cosh(t)
	}
	return cmplx.Sqrt(3*x) * complex(h/math.Pi, 0) * sum
}

// endregion

// region trace
// Trace follows the path of steepest descent of Re f from the simple saddle
// point z0 to the side of the direction dir. It returns z0 and n more points
// with the distance of about h. The function argument returns the value and
// the first two derivatives.
func Trace(f func(complex128) (w, d1, d2 complex128),
	z0, dir complex128, h float64, n int) []complex128 {
	w0, _, d2 := f(z0)
	u := cmplx.Sqrt(-1 / d2) // now d2 u^2 = -1
	if real(u*cmplx.Conj(dir)) < 0 {
		u = -u
	}
	z := z0 + u*complex(h/cmplx.Abs(u), 0)
	path := []complex128{z0}
	for {
		for i := 0; i < 3; i++ { // Newton steps back to Im f = Im w0
			w, d1, _ := f(z)
			z -= complex(0, imag(w-w0)) / d1
		}
		path = append(path, z)
		if len(path) > n {
			return path
		}
		_, d1, _ := f(z)
		z -= complex(h/cmplx.Abs(d1), 0) * cmplx.Conj(d1)
	}
}

// endregion
