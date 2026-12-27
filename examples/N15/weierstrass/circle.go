package weierstrass

import (
	"math"
	"math/cmplx"
)

// region circle

// Circle returns the coefficients a[1], ..., a[k] at one point z' of the
// Weierstrass polynomial of f, from N points on the circle |w| = r. Here f
// and df are the function w -> f(z', w) and its derivative.
func Circle(f, df func(complex128) complex128, k, N int, r float64) []complex128 {
	s := make([]complex128, k+1) // the power sums of the zeros
	for l := range N {
		w := cmplx.Rect(r, 2*math.Pi*float64(l)/float64(N))
		t := w * df(w) / f(w) / complex(float64(N), 0)
		for p := range s {
			s[p] += t
			t *= w
		}
	}
	a := make([]complex128, k+1)
	a[0] = 1
	for m := 1; m <= k; m++ {
		for j := range m {
			a[m] -= a[j] * s[m-j]
		}
		a[m] /= complex(float64(m), 0)
	}
	return a
}

// endregion
