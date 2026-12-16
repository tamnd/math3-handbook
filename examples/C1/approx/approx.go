// Package approx has the programs of Chapter 4 of C1: Chebyshev and Legendre polynomials by their recurrences,
// Chebyshev coefficients from values at Chebyshev points, Clenshaw's evaluation of a Chebyshev sum and the Remez
// algorithm for the best approximation in the max norm.
package approx

import "math"

// ChebyshevT returns T_0(x), ..., T_n(x), computed by the recurrence T_(k+1) = 2x T_k - T_(k-1).
func ChebyshevT(n int, x float64) []float64 {
	// region chebyshev-recurrence
	t := make([]float64, n+1)
	t[0] = 1
	if n > 0 {
		t[1] = x
	}
	for k := 1; k < n; k++ {
		t[k+1] = 2*x*t[k] - t[k-1]
	}
	return t
	// endregion
}

// Legendre returns P_0(x), ..., P_n(x), computed by (k+1) P_(k+1) = (2k+1) x P_k - k P_(k-1).
func Legendre(n int, x float64) []float64 {
	// region legendre
	p := make([]float64, n+1)
	p[0] = 1
	if n > 0 {
		p[1] = x
	}
	for k := 1; k < n; k++ {
		p[k+1] = (float64(2*k+1)*x*p[k] - float64(k)*p[k-1]) / float64(k+1)
	}
	return p
	// endregion
}

// Coeffs returns the coefficients c_0, ..., c_n of the polynomial sum c_k T_k that interpolates f at the n+1
// Chebyshev points cos(j pi/n), n >= 1. It uses O(n^2) operations; Chapter 5 does the same with the FFT.
func Coeffs(f func(float64) float64, n int) []float64 {
	// region chebyshev-coeffs
	fx := make([]float64, n+1)
	for j := range fx {
		fx[j] = f(math.Cos(float64(j) * math.Pi / float64(n)))
	}
	c := make([]float64, n+1)
	for k := 0; k <= n; k++ {
		s := 0.0
		for j := 0; j <= n; j++ {
			term := fx[j] * math.Cos(float64(j*k)*math.Pi/float64(n))
			if j == 0 || j == n {
				term /= 2 // the end points count half
			}
			s += term
		}
		c[k] = 2 * s / float64(n)
	}
	c[0] /= 2
	c[n] /= 2
	return c
	// endregion
}

// Clenshaw returns c_0 T_0(x) + ... + c_n T_n(x) by Clenshaw's recurrence b_k = c_k + 2x b_(k+1) - b_(k+2).
func Clenshaw(c []float64, x float64) float64 {
	// region clenshaw
	var b1, b2 float64
	for k := len(c) - 1; k >= 1; k-- {
		b1, b2 = c[k]+2*x*b1-b2, b1
	}
	return c[0] + x*b1 - b2
	// endregion
}
