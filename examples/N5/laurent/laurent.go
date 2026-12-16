// Package laurent computes the Laurent coefficients of a function that is
// holomorphic on an annulus, from its values on a circle inside the annulus,
// as in N5 Chapter 5 (alg:laur-coefficients). The coefficient c_n is an
// integral over the circle, and the trapezoid rule with N equally spaced
// points turns it into a discrete Fourier sum. The aliasing error
// sum_{l != 0} c_{n+lN} rho^{lN} falls geometrically with N.
package laurent

import (
	"errors"
	"math"
	"math/cmplx"
)

// Func is a function of one complex variable.
type Func func(z complex128) complex128

// Coefficients returns approximations of the Laurent coefficients c_{-m},
// ..., c_m of f about a, from the values of f at the N points a + rho w^k,
// where w = exp(2 pi i / N). The result has length 2m + 1, and c_j is at
// index j + m. It needs rho > 0, m >= 0 and 2m < N.
func Coefficients(f Func, a complex128, rho float64, n, m int) ([]complex128, error) {
	if rho <= 0 || m < 0 || 2*m >= n {
		return nil, errors.New("laurent: need rho > 0, m >= 0 and 2m < n")
	}
	// region coefficients
	vals := make([]complex128, n)
	for k := 0; k < n; k++ {
		vals[k] = f(a + cmplx.Rect(rho, 2*math.Pi*float64(k)/float64(n)))
	}
	c := make([]complex128, 2*m+1)
	for j := -m; j <= m; j++ {
		var s complex128
		for k := 0; k < n; k++ {
			e := ((-j*k)%n + n) % n // the exponent -jk reduced modulo N
			s += vals[k] * cmplx.Rect(1, 2*math.Pi*float64(e)/float64(n))
		}
		c[j+m] = s / complex(float64(n)*math.Pow(rho, float64(j)), 0)
	}
	// endregion
	return c, nil
}
