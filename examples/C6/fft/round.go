package fft

import "math"

// Single32 returns the transform of x with the length 2^t in single precision by radix 2. Each product and each sum is
// rounded, and the twiddle factors are the exact ones to double precision, rounded to single precision.
func Single32(x []complex64) []complex64 {
	N := len(x)
	if N == 1 {
		return []complex64{x[0]}
	}
	h := N / 2
	a, b := make([]complex64, h), make([]complex64, h)
	for n := range h {
		a[n], b[n] = x[2*n], x[2*n+1]
	}
	E, O := Single32(a), Single32(b)
	X := make([]complex64, N)
	for k := range h {
		w := complex64(root(k, N))
		c, s, u, v := real(w), imag(w), real(O[k]), imag(O[k])
		re := float32(float32(c*u) - float32(s*v))
		im := float32(float32(c*v) + float32(s*u))
		X[k] = complex(real(E[k])+re, imag(E[k])+im)
		X[k+h] = complex(real(E[k])-re, imag(E[k])-im)
	}
	return X
}

// SingleError returns the relative error in the 2-norm of Single32 for a signal of the length N with normal values
// from the seed. The reference is the transform in double precision.
func SingleError(N int, seed uint64) float64 {
	r := NewRand(seed)
	x, y := make([]complex64, N), make([]complex128, N)
	for n := range x {
		re := r.Normal()
		x[n] = complex64(complex(re, r.Normal()))
		y[n] = complex128(x[n])
	}
	X, Y := Single32(x), Mixed(y)
	var e, s float64
	for k := range Y {
		d := complex128(X[k]) - Y[k]
		e += real(d)*real(d) + imag(d)*imag(d)
		s += real(Y[k])*real(Y[k]) + imag(Y[k])*imag(Y[k])
	}
	return math.Sqrt(e / s)
}

// RoundingBound returns tη/(1 − tη) with η = (1 + μ)(1 + √2γ₂)(1 + u) − 1 and γ₂ = 2u/(1 − 2u), the bound of the
// chapter for the length 2^t, the unit roundoff u and twiddle factors with errors at most mu.
func RoundingBound(t int, u, mu float64) float64 {
	g := 2 * u / (1 - 2*u)
	eta := float64(t) * (mu + (1+mu)*(math.Sqrt2*g*(1+u)+u))
	return eta / (1 - eta)
}
