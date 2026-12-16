// Package fourier has the programs of Chapter 5 of C1: the discrete Fourier transform by the direct sum, the
// radix-2 fast Fourier transform in recursive and in iterative form, circular and linear convolution, spectral
// differentiation of periodic samples and the Chebyshev coefficients of a function by one transform.
//
// The transform here has no scaling: F_k = sum_j f_j w^(-jk) with w = exp(2 pi i/N). It is sqrt(N) times the
// unitary transform of A2, and F_k/N is the discrete Fourier coefficient of the text.
package fourier

import (
	"math"
	"math/bits"
	"math/cmplx"
	"strings"
)

// DFT returns the transform of f by the direct sum, with N^2 complex multiplications.
func DFT(f []complex128) []complex128 {
	// region dft
	n := len(f)
	w := make([]complex128, n) // w[m] = exp(-2 pi i m/N)
	for m := range w {
		w[m] = cmplx.Rect(1, -2*math.Pi*float64(m)/float64(n))
	}
	F := make([]complex128, n)
	for k := 0; k < n; k++ {
		var s complex128
		for j := 0; j < n; j++ {
			s += f[j] * w[j*k%n]
		}
		F[k] = s
	}
	return F
	// endregion
}

// FFTRecursive returns the transform of f; len(f) must be a power of 2.
func FFTRecursive(f []complex128) []complex128 {
	// region fft-recursive
	n := len(f)
	if n == 1 {
		return []complex128{f[0]}
	}
	even := make([]complex128, n/2)
	odd := make([]complex128, n/2)
	for j := 0; j < n/2; j++ {
		even[j], odd[j] = f[2*j], f[2*j+1]
	}
	E, O := FFTRecursive(even), FFTRecursive(odd)
	F := make([]complex128, n)
	for k := 0; k < n/2; k++ {
		t := cmplx.Rect(1, -2*math.Pi*float64(k)/float64(n)) * O[k]
		F[k], F[k+n/2] = E[k]+t, E[k]-t // the butterfly
	}
	return F
	// endregion
}

// BitReverse permutes f in place: the entry at index j moves to the index whose log2(N) bits are those of j
// in reverse order. len(f) must be a power of 2.
func BitReverse(f []complex128) {
	// region bit-reverse
	n := len(f)
	shift := 64 - bits.Len(uint(n-1))
	for j := 0; j < n; j++ {
		r := int(bits.Reverse64(uint64(j)) >> shift)
		if j < r {
			f[j], f[r] = f[r], f[j]
		}
	}
	// endregion
}

// FFT replaces f by its transform; len(f) must be a power of 2.
func FFT(f []complex128) {
	// region fft-iterative
	n := len(f)
	if n <= 1 {
		return
	}
	BitReverse(f)
	for m := 2; m <= n; m *= 2 { // the length of the transforms built in this stage
		for k := 0; k < m/2; k++ {
			w := cmplx.Rect(1, -2*math.Pi*float64(k)/float64(m))
			for s := 0; s < n; s += m {
				t := w * f[s+k+m/2]
				f[s+k], f[s+k+m/2] = f[s+k]+t, f[s+k]-t
			}
		}
	}
	// endregion
}

// IFFT replaces F by the inverse transform (1/N) sum_k F_k w^(jk); len(F) must be a power of 2.
func IFFT(F []complex128) {
	for i := range F {
		F[i] = cmplx.Conj(F[i])
	}
	FFT(F)
	n := float64(len(F))
	for i := range F {
		F[i] = cmplx.Conj(F[i]) / complex(n, 0)
	}
}

// Circular returns the circular convolution of a and b, which have the same length N, a power of 2.
func Circular(a, b []float64) []float64 {
	n := len(a)
	A, B := make([]complex128, n), make([]complex128, n)
	for j := range a {
		A[j], B[j] = complex(a[j], 0), complex(b[j], 0)
	}
	FFT(A)
	FFT(B)
	for k := range A {
		A[k] *= B[k]
	}
	IFFT(A)
	c := make([]float64, n)
	for j := range c {
		c[j] = real(A[j])
	}
	return c
}

// Convolve returns the linear convolution of a and b, of length len(a)+len(b)-1, by zero padding.
func Convolve(a, b []float64) []float64 {
	// region convolve
	m := len(a) + len(b) - 1
	n := 1
	for n < m {
		n *= 2 // the padded length: a power of 2 that is at least m
	}
	pa, pb := make([]float64, n), make([]float64, n)
	copy(pa, a)
	copy(pb, b)
	return Circular(pa, pb)[:m]
	// endregion
}

// SpectralDerivative returns the derivative of the trigonometric interpolant of the samples v_j = f(2 pi j/N)
// at the same points. N must be an even power of 2.
func SpectralDerivative(v []float64) []float64 {
	// region spectral-derivative
	n := len(v)
	F := make([]complex128, n)
	for j := range v {
		F[j] = complex(v[j], 0)
	}
	FFT(F)
	for k := 0; k < n; k++ {
		switch {
		case k < n/2:
			F[k] *= complex(0, float64(k)) // multiply c_k by ik
		case k == n/2:
			F[k] = 0 // the halved top term cos(Nx/2) has derivative 0 at the points
		default:
			F[k] *= complex(0, float64(k-n)) // index k stands for k - N
		}
	}
	IFFT(F)
	d := make([]float64, n)
	for j := range d {
		d[j] = real(F[j])
	}
	return d
	// endregion
}

// ChebCoeffsFFT returns the coefficients a_0, ..., a_n of the polynomial of degree n that interpolates f at the
// points cos(j pi/n), j = 0, ..., n, computed with one FFT of length 2n. n must be a power of 2.
func ChebCoeffsFFT(f func(float64) float64, n int) []float64 {
	// region chebyshev-coeffs-fft
	g := make([]complex128, 2*n) // g_j = f(cos(j pi/n)), an even sequence of period 2n
	for j := 0; j <= n; j++ {
		g[j] = complex(f(math.Cos(float64(j)*math.Pi/float64(n))), 0)
	}
	for j := n + 1; j < 2*n; j++ {
		g[j] = g[2*n-j]
	}
	FFT(g)
	a := make([]float64, n+1)
	for k := 0; k <= n; k++ {
		a[k] = real(g[k]) / float64(n)
	}
	a[0] /= 2
	a[n] /= 2
	return a
	// endregion
}

// Multiply returns the product of two nonnegative integers given as decimal strings. The digits are split into
// blocks of 3, the blocks are convolved with the FFT, and the rounded products are carried.
func Multiply(x, y string) string {
	const base = 1000
	blocks := func(s string) []float64 {
		var b []float64 // the least significant block first
		for end := len(s); end > 0; end -= 3 {
			start := max(end-3, 0)
			v := 0
			for _, ch := range s[start:end] {
				v = 10*v + int(ch-'0')
			}
			b = append(b, float64(v))
		}
		return b
	}
	c := Convolve(blocks(x), blocks(y))
	out := make([]int64, len(c)+1)
	var carry int64
	for i, v := range c {
		t := int64(math.Round(v)) + carry
		out[i], carry = t%base, t/base
	}
	out[len(c)] = carry
	var sb strings.Builder
	top := len(out) - 1
	for top > 0 && out[top] == 0 {
		top--
	}
	for i := top; i >= 0; i-- {
		d := []byte{byte('0' + out[i]/100), byte('0' + out[i]/10%10), byte('0' + out[i]%10)}
		if i == top {
			sb.WriteString(strings.TrimLeft(string(d), "0"))
		} else {
			sb.Write(d)
		}
	}
	if sb.Len() == 0 {
		return "0"
	}
	return sb.String()
}
