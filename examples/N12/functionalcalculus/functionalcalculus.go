// Package functionalcalculus computes f(A) for A = -d^2/dx^2 by the fast
// Fourier transform. It goes with Chapter 4 of volume N12, Spectral Theory.
//
// On the line, A is the multiplier 4 pi^2 xi^2 of the transform
// u^(xi) = int u(x) e^{-2 pi i x xi} dx, so f(A) is the multiplier
// f(4 pi^2 xi^2). On a periodic box of length L the frequencies are xi = k/L,
// and the transform becomes the discrete one on a grid of N points. On an
// interval (0, a) with the Dirichlet condition, A has the eigenfunctions
// sin(k pi x / a) with eigenvalues (k pi / a)^2, and the coefficients of a
// grid function in this basis come from the transform of its odd extension.
package functionalcalculus

import (
	"errors"
	"math"
	"math/cmplx"
)

// ErrSize reports a grid whose length is not of the form the transform needs.
var ErrSize = errors.New("functionalcalculus: wrong grid length")

// FFT replaces x by its discrete transform X_k = sum_j x_j e^{-2 pi i j k / n},
// or by sum_j x_j e^{+2 pi i j k / n} if inverse is true. The inverse is not
// divided by n. The length n must be a power of two.
func FFT(x []complex128, inverse bool) error {
	n := len(x)
	if n == 0 || n&(n-1) != 0 {
		return ErrSize
	}
	// bit reversal
	for i, j := 1, 0; i < n; i++ {
		bit := n >> 1
		for ; j&bit != 0; bit >>= 1 {
			j ^= bit
		}
		j ^= bit
		if i < j {
			x[i], x[j] = x[j], x[i]
		}
	}
	sign := -1.0
	if inverse {
		sign = 1.0
	}
	for size := 2; size <= n; size <<= 1 {
		w := cmplx.Exp(complex(0, sign*2*math.Pi/float64(size)))
		for start := 0; start < n; start += size {
			wk := complex(1, 0)
			for k := 0; k < size/2; k++ {
				a := x[start+k]
				b := wk * x[start+k+size/2]
				x[start+k] = a + b
				x[start+k+size/2] = a - b
				wk *= w
			}
		}
	}
	return nil
}

// Frequency returns the frequency xi_k of index k on a periodic grid of n
// points and length l: k/l for k < n/2 and (k - n)/l otherwise.
func Frequency(k, n int, l float64) float64 {
	if k < n/2 {
		return float64(k) / l
	}
	return float64(k-n) / l
}

// PeriodicCalculus returns f(A) u for A = -d^2/dx^2 on the periodic box of
// length l, where u holds the values u(x_j) at the n equally spaced points
// x_j = x_0 + j l / n. The length n must be a power of two.
func PeriodicCalculus(f func(float64) float64, u []float64, l float64) ([]float64, error) {
	n := len(u)
	c := make([]complex128, n)
	for j, v := range u {
		c[j] = complex(v, 0)
	}
	if err := FFT(c, false); err != nil {
		return nil, err
	}
	// region periodic
	for k := range c {
		xi := Frequency(k, n, l)
		c[k] *= complex(f(4*math.Pi*math.Pi*xi*xi), 0) // the multiplier f(4 pi^2 xi^2)
	}
	// endregion
	if err := FFT(c, true); err != nil {
		return nil, err
	}
	out := make([]float64, n)
	for j := range out {
		out[j] = real(c[j]) / float64(n)
	}
	return out, nil
}

// SineCalculus returns f(A) u for the Dirichlet operator A = -d^2/dx^2 on
// (0, a), where u holds the values u(x_j) at the interior points
// x_j = j a / m, j = 1, ..., m - 1, with m = len(u) + 1 a power of two. The
// result is exact for the sums of sin(k pi x / a) with k < m.
func SineCalculus(f func(float64) float64, u []float64, a float64) ([]float64, error) {
	m := len(u) + 1
	if m&(m-1) != 0 {
		return nil, ErrSize
	}
	// region sine
	// odd extension of length 2m: v_0 = v_m = 0, v_j = u_j, v_{2m-j} = -u_j
	v := make([]complex128, 2*m)
	for j := 1; j < m; j++ {
		v[j] = complex(u[j-1], 0)
		v[2*m-j] = complex(-u[j-1], 0)
	}
	if err := FFT(v, false); err != nil {
		return nil, err
	}
	// V_k = -2i sum_j u_j sin(pi j k / m), and V_{2m-k} = -V_k
	for k := range v {
		kk := k
		if k > m {
			kk = 2*m - k
		}
		lam := float64(kk) * math.Pi / a
		v[k] *= complex(f(lam*lam), 0)
	}
	if err := FFT(v, true); err != nil {
		return nil, err
	}
	// endregion
	out := make([]float64, m-1)
	for j := range out {
		out[j] = real(v[j+1]) / float64(2*m)
	}
	return out, nil
}

// SpectralMeasure returns the atoms and the weights of the spectral measure of
// the grid function u for A = -d^2/dx^2 on the periodic box of length l: the
// atom 4 pi^2 xi_k^2 carries the weight |u^_k|^2 / l, where
// u^_k = h sum_j u_j e^{-2 pi i j k / n} and h = l / n. The weights add up to
// h sum_j |u_j|^2, the square of the norm of u.
func SpectralMeasure(u []float64, l float64) (atoms, weights []float64, err error) {
	n := len(u)
	c := make([]complex128, n)
	for j, v := range u {
		c[j] = complex(v, 0)
	}
	if err := FFT(c, false); err != nil {
		return nil, nil, err
	}
	h := l / float64(n)
	atoms = make([]float64, n)
	weights = make([]float64, n)
	for k := range c {
		xi := Frequency(k, n, l)
		atoms[k] = 4 * math.Pi * math.Pi * xi * xi
		a := cmplx.Abs(c[k]) * h
		weights[k] = a * a / l
	}
	return atoms, weights, nil
}

// Grid returns the n points x_j = -l/2 + j l / n of the periodic box
// [-l/2, l/2).
func Grid(n int, l float64) []float64 {
	x := make([]float64, n)
	for j := range x {
		x[j] = -l/2 + float64(j)*l/float64(n)
	}
	return x
}
