// Package uncertainty computes the examples of N8 Chapter 11: the spreads of a
// function and of its transform by quadrature (alg:uncp-spreads), the
// spectrogram with a Gaussian window (alg:uncp-stft), and the supports of a
// function on Z/NZ and of its transform (alg:uncp-supports).
//
// The transform on the line is f^(xi) = integral of f(x) exp(-2 pi i x xi) dx,
// and on Z/NZ it is f^(k) = (1/N) sum of f(j) exp(-2 pi i jk/N).
package uncertainty

import (
	"math"
	"math/cmplx"
)

// Spreads returns the spreads of f and of its transform, from the values of f
// at the n+1 points -r + j h, h = 2r/n. Both means are assumed to be 0. The
// second spread is the norm of f' over 2 pi, with difference quotients in
// place of f'.
func Spreads(f func(float64) float64, r float64, n int) (dx, dxi float64) {
	// region spreads
	h := 2 * r / float64(n)
	var n0, n1, n2 float64
	for j := 0; j <= n; j++ {
		x := -r + float64(j)*h
		y := f(x)
		n0 += h * y * y
		n1 += h * x * x * y * y
		if j < n {
			d := f(x+h) - y
			n2 += d * d / h
		}
	}
	return math.Sqrt(n1 / n0), math.Sqrt(n2/n0) / (2 * math.Pi)
	// endregion
}

// Spectrogram returns |V_g f(x, xi)|^2 for the window g(t) = 2^(1/4) exp(-pi
// t^2), cut off outside [-t, t], with n steps.
func Spectrogram(f func(float64) complex128, x, xi, t float64, n int) float64 {
	// region stft
	h := 2 * t / float64(n)
	var v complex128
	for j := 0; j <= n; j++ {
		s := -t + float64(j)*h
		g := math.Pow(2, 0.25) * math.Exp(-math.Pi*s*s)
		v += complex(h*g, 0) * f(x+s) * cmplx.Exp(complex(0, -2*math.Pi*(x+s)*xi))
	}
	return real(v)*real(v) + imag(v)*imag(v)
	// endregion
}

// Supports returns the points of Z/NZ, N = len(f), where |f| and |f^| are
// larger than tau.
func Supports(f []complex128, tau float64) (s, t []int) {
	// region supports
	n := len(f)
	for k := range f {
		var c complex128
		for j, y := range f {
			c += y * cmplx.Exp(complex(0, -2*math.Pi*float64(j*k%n)/float64(n)))
		}
		if cmplx.Abs(f[k]) > tau {
			s = append(s, k)
		}
		if cmplx.Abs(c)/float64(n) > tau {
			t = append(t, k)
		}
	}
	return s, t
	// endregion
}
