// Package mellin computes Mellin and Hankel transforms on a grid in ln x, and sums over divisors with their
// expansion at 0. It belongs to Chapter 11 of N23.
package mellin

import (
	"math"
	"math/cmplx"
)

// Sum returns the trapezoidal sum for the Mellin transform of f at s. The nodes are exp(u0 + jh) for 0 <= j < n.
func Sum(f func(float64) float64, s complex128, u0, h float64, n int) complex128 {
	var sum complex128
	for j := 0; j < n; j++ {
		u := u0 + float64(j)*h
		sum += complex(f(math.Exp(u)), 0) * cmplx.Exp(complex(u, 0)*s)
	}
	return sum * complex(h, 0)
}

// Line returns the same sums at the n points s = c + 2 pi i k/(nh) for -n/2 <= k < n/2, with one fast Fourier
// transform. The entry of the result with index k + n/2 belongs to k, and n must be a power of 2.
func Line(f func(float64) float64, c, u0, h float64, n int) []complex128 {
	a := make([]complex128, n)
	for j := range a {
		u := u0 + float64(j)*h
		a[j] = complex(h*f(math.Exp(u))*math.Exp(c*u), 0)
	}
	fft(a, 1)
	out := make([]complex128, n)
	for k := -n / 2; k < n/2; k++ {
		t := 2 * math.Pi * float64(k) / (float64(n) * h)
		out[k+n/2] = a[(k+n)%n] * cmplx.Rect(1, t*u0)
	}
	return out
}

// Hankel takes the values f[j] of a function at the points x = exp(u0 + jh). It returns the approximate values of its
// Hankel transform with the Bessel function J at the points y = exp(w0 + kh), for 0 <= j, k < len(f).
func Hankel(f []float64, J func(float64) float64, u0, w0, h float64) []float64 {
	n := len(f)
	// region hankel
	size := 1
	for size < 2*n {
		size *= 2
	}
	a, b := make([]complex128, size), make([]complex128, size)
	for j, v := range f {
		a[(size-j)%size] = complex(h*v*math.Exp(2*(u0+float64(j)*h)), 0)
	}
	for m := 0; m < 2*n-1; m++ {
		b[m] = complex(J(math.Exp(u0+w0+float64(m)*h)), 0)
	}
	fft(a, 1)
	fft(b, 1)
	for i := range a {
		a[i] *= b[i]
	}
	fft(a, -1)
	g := make([]float64, n)
	for k := range g {
		g[k] = real(a[k]) / float64(size)
	}
	return g
	// endregion
}

// fft replaces a by the sums of a[j] exp(2 pi i sign jk/n) over j. The length n must be a power of 2.
func fft(a []complex128, sign float64) {
	n := len(a)
	if n == 1 {
		return
	}
	even, odd := make([]complex128, n/2), make([]complex128, n/2)
	for i := range even {
		even[i], odd[i] = a[2*i], a[2*i+1]
	}
	fft(even, sign)
	fft(odd, sign)
	for k := range even {
		t := cmplx.Rect(1, sign*2*math.Pi*float64(k)/float64(n)) * odd[k]
		a[k], a[k+n/2] = even[k]+t, even[k]-t
	}
}
