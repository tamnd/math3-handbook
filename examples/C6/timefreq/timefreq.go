// Package timefreq computes the examples of C6 Chapter 6: the frames of a
// periodic record and their overlap-add, a record from given moduli by the
// iteration of Griffin and Lim (alg:tfrq-griffin-lim), the inverse of a frame
// operator by iteration (alg:tfrq-frame), and the modified discrete cosine
// transform (alg:tfrq-mdct).
//
// The discrete Fourier transform is X[k] = sum of x[n] exp(-2 pi i kn/N).
package timefreq

import (
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/N8/fft"
)

// Hann returns the periodic Hann window 1/2 - 1/2 cos(2 pi n/N).
func Hann(N int) []float64 {
	w := make([]float64, N)
	for n := range w {
		w[n] = 0.5 - 0.5*math.Cos(2*math.Pi*float64(n)/float64(N))
	}
	return w
}

// Sine returns the sine window sin(pi (n + 1/2)/(2N)) of length 2N.
func Sine(N int) []float64 {
	w := make([]float64, 2*N)
	for n := range w {
		w[n] = math.Sin(math.Pi * (float64(n) + 0.5) / float64(2*N))
	}
	return w
}

// Analyze returns the transforms X_m[k] of the frames x[n + mH] w[n], for a
// record x whose indices are read modulo its length. H divides the length.
func Analyze(x []complex128, w []float64, H int) [][]complex128 {
	L := len(x)
	Y := make([][]complex128, L/H)
	for m := range Y {
		f := make([]complex128, len(w))
		for n := range w {
			f[n] = x[(n+m*H)%L] * complex(w[n], 0)
		}
		Y[m], _ = fft.FFT(f)
	}
	return Y
}

// Overlap returns the sums c[n] of w[n - mH] v[n - mH] over m, modulo L.
func Overlap(w, v []float64, H, L int) []float64 {
	c := make([]float64, L)
	for m := range L / H {
		for n := range w {
			c[(n+m*H)%L] += w[n] * v[n]
		}
	}
	return c
}

// Synthesize adds the inverse transforms of the frames Y, each multiplied by
// the window v, and divides by the sums of w v. With v = w it is the record
// whose frames are nearest to Y in the sense of least squares.
func Synthesize(Y [][]complex128, w, v []float64, H int) []complex128 {
	N, L := len(w), H*len(Y)
	c := Overlap(w, v, H, L)
	x := make([]complex128, L)
	for m := range Y {
		conj := make([]complex128, N)
		for k := range conj {
			conj[k] = cmplx.Conj(Y[m][k])
		}
		f, _ := fft.FFT(conj)
		for n := range v {
			x[(n+m*H)%L] += cmplx.Conj(f[n]) * complex(v[n]/float64(N), 0)
		}
	}
	for n := range x {
		x[n] /= complex(c[n], 0)
	}
	return x
}

// realPart drops the imaginary parts of x.
func realPart(x []complex128) []complex128 {
	for n, v := range x {
		x[n] = complex(real(v), 0)
	}
	return x
}

// GriffinLim changes a real x in K steps so that the moduli of its frames come
// close to A. In exact arithmetic the records stay real; the imaginary parts
// that rounding leaves can grow, so they are dropped. It returns the last record and the errors d_0, ..., d_K.
func GriffinLim(A [][]float64, w []float64, H, K int, x []complex128) ([]complex128, []float64) {
	var d []float64
	// region griffinlim
	for i := 0; ; i++ {
		Y, s := Analyze(x, w, H), 0.0
		for m := range Y {
			for k, y := range Y[m] {
				r := cmplx.Abs(y)
				s += (A[m][k] - r) * (A[m][k] - r)
				if r == 0 {
					y, r = 1, 1
				}
				Y[m][k] = y * complex(A[m][k]/r, 0)
			}
		}
		d = append(d, math.Sqrt(s))
		if i == K {
			return x, d
		}
		x = realPart(Synthesize(Y, w, w, H))
	}
	// endregion
}

func dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

// FrameSolve solves T u = h for the frame operator T of the vectors phi, with
// frame bounds a and b, in K steps from u = 0. It returns u and the numbers
// <phi_n, u>.
func FrameSolve(phi [][]float64, a, b float64, h []float64, K int) (u, c []float64) {
	u = make([]float64, len(h))
	c = make([]float64, len(phi))
	// region frame
	for range K {
		r := append([]float64(nil), h...)
		for _, p := range phi {
			q := dot(p, u)
			for i := range r {
				r[i] -= q * p[i]
			}
		}
		for i := range u {
			u[i] += 2 / (a + b) * r[i]
		}
	}
	for n, p := range phi {
		c[n] = dot(p, u)
	}
	return u, c
	// endregion
}

// cosine is the cosine of the basis at the place n of a block and the
// frequency k, with its factor sqrt(2/N).
func cosine(N, n, k int) float64 {
	t := (float64(n) + 0.5 + float64(N)/2) * (float64(k) + 0.5)
	return math.Sqrt(2/float64(N)) * math.Cos(math.Pi/float64(N)*t)
}

// MDCT returns the coefficients of x, which is 0 outside its MN entries, for
// the blocks -1, ..., M-1, block m from mN to mN + 2N - 1.
func MDCT(x, w []float64) [][]float64 {
	N := len(w) / 2
	// region mdct
	M := len(x) / N
	y := make([][]float64, M+1)
	for m := range y {
		y[m] = make([]float64, N)
		for n := range 2 * N {
			p := (m-1)*N + n
			if p < 0 || p >= len(x) {
				continue
			}
			for k := range N {
				y[m][k] += w[n] * cosine(N, n, k) * x[p]
			}
		}
	}
	return y
	// endregion
}

// IMDCT rebuilds the record from its coefficients.
func IMDCT(y [][]float64, w []float64) []float64 {
	N := len(w) / 2
	x := make([]float64, (len(y)-1)*N)
	for m := range y {
		for n := range 2 * N {
			p := (m-1)*N + n
			if p < 0 || p >= len(x) {
				continue
			}
			for k := range N {
				x[p] += w[n] * cosine(N, n, k) * y[m][k]
			}
		}
	}
	return x
}
