package fft

import (
	"math"
	"math/cmplx"
)

// Cosine returns the values a[0] − a[1]cos(2πn/N) + a[2]cos(4πn/N) − ... for n = 0, ..., N − 1.
func Cosine(N int, a ...float64) []float64 {
	w := make([]float64, N)
	for n := range w {
		sign := 1.0
		for j, v := range a {
			w[n] += sign * v * math.Cos(2*math.Pi*float64(j*n%N)/float64(N))
			sign = -sign
		}
	}
	return w
}

// Rectangular, Hann, Hamming and Blackman return the four cosine windows of the chapter.
func Rectangular(N int) []float64 { return Cosine(N, 1) }

// Hann returns the Hann window.
func Hann(N int) []float64 { return Cosine(N, 0.5, 0.5) }

// Hamming returns the Hamming window.
func Hamming(N int) []float64 { return Cosine(N, 0.54, 0.46) }

// Blackman returns the Blackman window.
func Blackman(N int) []float64 { return Cosine(N, 0.42, 0.5, 0.08) }

// Bessel returns I₀(x) = Σ ((x/2)^j/j!)².
func Bessel(x float64) float64 {
	sum, term := 1.0, 1.0
	for j := 1.0; term > 1e-17*sum; j++ {
		term *= x / (2 * j) * x / (2 * j)
		sum += term
	}
	return sum
}

// Kaiser returns the Kaiser window with the parameter beta.
func Kaiser(N int, beta float64) []float64 {
	w := make([]float64, N)
	for n := range w {
		u := 2*float64(n)/float64(N) - 1
		w[n] = Bessel(beta*math.Sqrt(1-u*u)) / Bessel(beta)
	}
	return w
}

// At returns the transform of x at the position p in bins, Σ x[n]e^{−2πipn/N}.
func At(x []float64, p float64) complex128 {
	var s complex128
	for n, v := range x {
		s += complex(v, 0) * cmplx.Rect(1, -2*math.Pi*p*float64(n)/float64(len(x)))
	}
	return s
}

// Measures are the four measures of a window: the width of the main lobe in bins, the largest side lobe in decibels
// relative to the main peak, the loss half a bin from the peak in decibels, and the noise bandwidth in bins.
type Measures struct{ Width, SideLobe, Loss, Noise float64 }

// Measure returns the measures of w. It reads the transform at 1000 points per bin.
func Measure(w []float64) Measures {
	const fine = 1000
	N := len(w)
	size := func(i int) float64 { return cmplx.Abs(At(w, float64(i)/fine)) }
	peak := size(0)
	i, last := 1, peak
	for v := size(i); v < last; v = size(i) {
		i, last = i+1, v
	}
	edge, side := i-1, 0.0
	for ; i <= N/2*fine; i++ {
		side = max(side, size(i))
	}
	var sum, square float64
	for _, v := range w {
		sum += v
		square += v * v
	}
	return Measures{2 * float64(edge) / fine, DB(side / peak), DB(size(fine/2) / peak), float64(N) * square / (sum * sum)}
}

// DB returns 20 log₁₀ g, the decibels of a gain g.
func DB(g float64) float64 { return 20 * math.Log10(g) }

// Tone returns N samples of a·cos(2πνn/F + φ).
func Tone(N int, a, nu, F, phi float64) []float64 {
	x := make([]float64, N)
	for n := range x {
		x[n] = a * math.Cos(2*math.Pi*nu*float64(n)/F+phi)
	}
	return x
}

// Times returns the product x[n]w[n].
func Times(x, w []float64) []float64 {
	y := make([]float64, len(x))
	for n := range y {
		y[n] = x[n] * w[n]
	}
	return y
}
