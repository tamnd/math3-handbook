// Package fft has the programs of Chapter 3 of C6: the discrete Fourier transform by its definition, by the factors of
// the length and by Bluestein's convolution, the overlap-add method for long convolutions, windows and their measures,
// Toeplitz systems with a circulant preconditioner, a transform in single precision, and the periodogram with its
// average over segments. All transforms are X[k] = Σ x[n]e^{−2πikn/N} without a factor.
package fft

import (
	"math"
	"math/bits"
	"math/cmplx"
)

// root returns e^{−2πik/n} for k ≥ 0. The values 1 and −1 are exact.
func root(k, n int) complex128 {
	switch 2 * (k % n) {
	case 0:
		return 1
	case n:
		return -1
	}
	s, c := math.Sincos(-2 * math.Pi * float64(k%n) / float64(n))
	return complex(c, s)
}

// DFT returns the discrete Fourier transform of x by its definition, with len(x)² products.
func DFT(x []complex128) []complex128 {
	n := len(x)
	y := make([]complex128, n)
	for k := range y {
		for j, v := range x {
			y[k] += v * root(j*k, n)
		}
	}
	return y
}

// factor returns the smallest prime factor of n, and 1 for n = 1.
func factor(n int) int {
	for p := 2; p*p <= n; p++ {
		if n%p == 0 {
			return p
		}
	}
	return n
}

// Mixed returns the discrete Fourier transform of x by the prime factors of the length.
func Mixed(x []complex128) []complex128 {
	// region mixed
	N, p := len(x), factor(len(x))
	if p == N {
		return DFT(x)
	}
	m := N / p
	parts := make([][]complex128, p)
	for a := range parts {
		s := make([]complex128, m)
		for b := range s {
			s[b] = x[a+p*b]
		}
		parts[a] = Mixed(s)
	}
	X, c := make([]complex128, N), make([]complex128, p)
	for k := range m {
		for a := range c {
			c[a] = root(a*k, N) * parts[a][k]
		}
		for j, v := range DFT(c) {
			X[k+m*j] = v
		}
	}
	return X
	// endregion
}

// Inverse returns the inverse transform (1/N)Σ X[k]e^{2πikn/N}.
func Inverse(X []complex128) []complex128 {
	N := len(X)
	y := make([]complex128, N)
	for k, v := range X {
		y[k] = cmplx.Conj(v)
	}
	y = Mixed(y)
	for n, v := range y {
		y[n] = cmplx.Conj(v) / complex(float64(N), 0)
	}
	return y
}

// CircularConvolve returns the circular convolution of two signals of the same length by three transforms.
func CircularConvolve(a, b []complex128) []complex128 {
	A, B := Mixed(a), Mixed(b)
	for k := range A {
		A[k] *= B[k]
	}
	return Inverse(A)
}

// Bluestein returns the discrete Fourier transform of x for any length by a convolution.
func Bluestein(x []complex128) []complex128 {
	// region bluestein
	N := len(x)
	L := PowerOfTwo(2*N - 1)
	c := make([]complex128, N)
	a, b := make([]complex128, L), make([]complex128, L)
	for n := range c {
		c[n] = root(n*n, 2*N)
		a[n] = x[n] * c[n]
		b[n] = cmplx.Conj(c[n])
		b[(L-n)%L] = b[n]
	}
	X := CircularConvolve(a, b)[:N]
	for k := range X {
		X[k] *= c[k]
	}
	return X
	// endregion
}

// PowerOfTwo returns the smallest power of 2 that is at least n.
func PowerOfTwo(n int) int { return 1 << bits.Len(uint(n-1)) }

// Real returns the transform of a real signal of even length from one complex transform of half the length.
func Real(x []float64) []complex128 {
	N, h := len(x), len(x)/2
	z := make([]complex128, h)
	for n := range z {
		z[n] = complex(x[2*n], x[2*n+1])
	}
	Z := Mixed(z)
	X := make([]complex128, N)
	for k := range Z {
		a, b := Z[k], cmplx.Conj(Z[(h-k)%h])
		even, odd := (a+b)/2, (a-b)/2i
		X[k] = even + root(k, N)*odd
		X[k+h] = even - root(k, N)*odd
	}
	return X
}

// MixedCount returns the number of complex products in Mixed for the length n, products by 1 included.
func MixedCount(n int) int {
	p := factor(n)
	if p == n {
		return n * n
	}
	return p*MixedCount(n/p) + n + n/p*p*p
}

// BluesteinCount returns the number of complex products in Bluestein for the length n when each transform of the
// length L costs (L/2)log₂ L products and the transform of the conjugate chirp is stored.
func BluesteinCount(n int) int {
	L := PowerOfTwo(2*n - 1)
	return 2*L/2*bits.Len(uint(L-1)) + L + 2*n
}

// SplitRadixCount returns the number of real additions and multiplications of the split radix transform of length n,
// a power of 2, from its recursion. Products by 1 and by ±i are free, and a product by (±1 ± i)/√2 costs four.
func SplitRadixCount(n int) int {
	switch n {
	case 1:
		return 0
	case 2:
		return 4
	case 4:
		return SplitRadixCount(2) + 12
	}
	return SplitRadixCount(n/2) + 2*SplitRadixCount(n/4) + 6*n - 16
}

// Radix2Count returns the same count for radix 2.
func Radix2Count(n int) int {
	switch n {
	case 1:
		return 0
	case 2:
		return 4
	case 4:
		return 16
	}
	return 2*Radix2Count(n/2) + 5*n - 16
}

// complexes returns x as a complex signal of the length L, with zeros after its last value.
func complexes(x []float64, L int) []complex128 {
	y := make([]complex128, L)
	for n, v := range x {
		y[n] = complex(v, 0)
	}
	return y
}
