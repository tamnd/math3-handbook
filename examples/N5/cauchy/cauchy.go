// Package cauchy computes Taylor coefficients and derivatives of a
// holomorphic function from its values on a circle, as in N5 Chapter 4
// (alg:cif-coefficients). Cauchy's formula gives each coefficient as an
// integral over the circle, and the trapezoid rule with N equally spaced
// points turns the integral into a discrete Fourier sum. The error of the
// sum falls geometrically with N.
package cauchy

import (
	"errors"
	"math"
	"math/cmplx"
)

// Func is a function of one complex variable.
type Func func(z complex128) complex128

// Coefficients returns approximations of the Taylor coefficients a_0, ...,
// a_{m} of f about c, from the values of f at the N points c + r w^k, where
// w = exp(2 pi i / N). It needs 0 <= m < N and r > 0.
func Coefficients(f Func, c complex128, r float64, n, m int) ([]complex128, error) {
	if r <= 0 || n < 1 || m < 0 || m >= n {
		return nil, errors.New("cauchy: need r > 0 and 0 <= m < n")
	}
	// region coefficients
	vals := make([]complex128, n)
	for k := 0; k < n; k++ {
		vals[k] = f(c + complex(r, 0)*cmplx.Rect(1, 2*math.Pi*float64(k)/float64(n)))
	}
	a := make([]complex128, m+1)
	for j := 0; j <= m; j++ {
		var s complex128
		for k := 0; k < n; k++ {
			s += vals[k] * cmplx.Rect(1, -2*math.Pi*float64(j*k%n)/float64(n))
		}
		a[j] = s / complex(float64(n)*math.Pow(r, float64(j)), 0)
	}
	// endregion
	return a, nil
}

// Derivative returns an approximation of the m-th derivative of f at c,
// which is m! times the m-th Taylor coefficient.
func Derivative(f Func, c complex128, r float64, n, m int) (complex128, error) {
	a, err := Coefficients(f, c, r, n, m)
	if err != nil {
		return 0, err
	}
	fact := 1.0
	for j := 2; j <= m; j++ {
		fact *= float64(j)
	}
	return a[m] * complex(fact, 0), nil
}
