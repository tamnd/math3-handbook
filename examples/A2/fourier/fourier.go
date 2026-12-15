// Package fourier computes the discrete Fourier transform of a vector of
// C^N in its unitary form: the coefficients X_k = <f_k, x> of x in the
// orthonormal Fourier basis f_k(j) = exp(2 pi i jk/N)/sqrt N. It holds the
// listings of A2 Advanced Linear Algebra, Chapter 8 (Complex inner product
// spaces), Section 8.7, and the fast transform of Exercise exr:cip-fft.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package fourier

import (
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/A2/cmat"
)

// Basis returns the N by N matrix U whose column k is the Fourier vector f_k,
// with entries U[j][k] = exp(2 pi i jk/N)/sqrt N.
func Basis(n int) cmat.Matrix {
	u := cmat.Zero(n, n)
	s := 1 / math.Sqrt(float64(n))
	for j := 0; j < n; j++ {
		for k := 0; k < n; k++ {
			u[j][k] = cmplx.Rect(s, 2*math.Pi*float64(j*k%n)/float64(n))
		}
	}
	return u
}

// DFT returns X = U^* x, so X_k = <f_k, x> = (1/sqrt N) sum_j exp(-2 pi i jk/N) x_j.
// It costs N^2 complex multiplications.
func DFT(x []complex128) []complex128 {
	// region dft
	n := len(x)
	w := make([]complex128, n) // w[m] = exp(-2 pi i m/N)/sqrt N
	for m := range w {
		w[m] = cmplx.Rect(1/math.Sqrt(float64(n)), -2*math.Pi*float64(m)/float64(n))
	}
	X := make([]complex128, n)
	for k := 0; k < n; k++ {
		var sum complex128
		for j := 0; j < n; j++ {
			sum += w[j*k%n] * x[j] // conj(f_k(j)) x_j
		}
		X[k] = sum
	}
	return X
	// endregion
}

// Inverse returns x = U X, the vector with the coefficients X.
func Inverse(X []complex128) []complex128 {
	return cmat.Apply(Basis(len(X)), X)
}

// FFT returns the same vector as DFT when N is a power of 2, with about
// N log2 N multiplications. It splits x into its entries of even and of odd
// index, as Cooley and Tukey did.
func FFT(x []complex128) []complex128 {
	y := fft(x)
	s := complex(1/math.Sqrt(float64(len(x))), 0)
	for k := range y {
		y[k] *= s
	}
	return y
}

// fft returns sum_j exp(-2 pi i jk/N) x_j for each k, without the factor 1/sqrt N.
func fft(x []complex128) []complex128 {
	// region fft
	n := len(x)
	if n == 1 {
		return []complex128{x[0]}
	}
	if n%2 != 0 {
		panic("fourier: FFT needs a power of 2")
	}
	even, odd := make([]complex128, n/2), make([]complex128, n/2)
	for j := 0; j < n/2; j++ {
		even[j], odd[j] = x[2*j], x[2*j+1]
	}
	e, o := fft(even), fft(odd)
	y := make([]complex128, n)
	for k := 0; k < n/2; k++ {
		t := cmplx.Rect(1, -2*math.Pi*float64(k)/float64(n)) * o[k]
		y[k], y[k+n/2] = e[k]+t, e[k]-t
	}
	return y
	// endregion
}
