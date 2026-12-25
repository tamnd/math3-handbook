package imaging

import (
	"math"
	"math/cmplx"
)

// DFT returns the transform of f in both directions, without a factor. With
// inverse it returns the inverse transform.
func DFT(f [][]complex128, inverse bool) [][]complex128 {
	lines := func(f [][]complex128) [][]complex128 { // transforms the rows, returns them as columns
		n := len(f[0])
		w := make([]complex128, n)
		for k := range w {
			a := -2 * math.Pi * float64(k) / float64(n)
			if inverse {
				a = -a
			}
			w[k] = cmplx.Rect(1, a)
		}
		g := make([][]complex128, n)
		for k := range g {
			g[k] = make([]complex128, len(f))
			for i, row := range f {
				for j, v := range row {
					g[k][i] += v * w[k*j%n]
				}
				if inverse {
					g[k][i] /= complex(float64(n), 0)
				}
			}
		}
		return g
	}
	return lines(lines(f))
}

// Complex returns f with complex values.
func Complex(f Image) [][]complex128 {
	g := make([][]complex128, len(f))
	for i, row := range f {
		for _, v := range row {
			g[i] = append(g[i], complex(v, 0))
		}
	}
	return g
}

// Restore multiplies the transform of g by v(H, k, l), where H is the transform
// of the blur h at the frequency (k, l). The indices wrap around.
func Restore(g, h Image, v func(H complex128, k, l int) complex128) Image {
	a, b := DFT(Complex(g), false), DFT(Complex(h), false)
	for k := range a {
		for l := range a[k] {
			a[k][l] *= v(b[k][l], k, l)
		}
	}
	a = DFT(a, true)
	return New(len(g), len(g[0]), func(i, j int) float64 { return real(a[i][j]) })
}

// Wiener returns the response of the best linear filter for the power spectra
// sf of the image and sw of the noise.
func Wiener(H complex128, sf, sw float64) complex128 {
	return cmplx.Conj(H) * complex(sf/(real(H*cmplx.Conj(H))*sf+sw), 0)
}
