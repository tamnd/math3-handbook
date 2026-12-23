// Package restriction computes the extension operator of a curve or surface by
// a sum, and the norm in L^4 of trigonometric polynomials by counting.
package restriction

import (
	"math"
	"math/cmplx"
)

// CircleExtension returns the sum with m equal weights for Eg(x) on the unit
// circle.
func CircleExtension(g func(theta float64) complex128, x [2]float64, m int) complex128 {
	// region extension
	var s complex128
	for j := range m {
		theta := 2 * math.Pi * float64(j) / float64(m)
		phase := 2 * math.Pi * (x[0]*math.Cos(theta) + x[1]*math.Sin(theta))
		s += g(theta) * cmplx.Rect(1, phase)
	}
	return complex(2*math.Pi/float64(m), 0) * s
	// endregion
}

// SphereExtension returns the sum for E1(x) on the unit sphere of R^3. It uses
// nz midpoints for the height and m equal angles.
func SphereExtension(x [3]float64, nz, m int) complex128 {
	var s complex128
	for i := range nz {
		z := -1 + (2*float64(i)+1)/float64(nz)
		r := math.Sqrt(1 - z*z)
		one := func(float64) complex128 { return 1 }
		s += CircleExtension(one, [2]float64{r * x[0], r * x[1]}, m) * cmplx.Rect(1, 2*math.Pi*z*x[2])
	}
	return complex(2/float64(nz), 0) * s
}
