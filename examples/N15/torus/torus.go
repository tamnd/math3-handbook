// Package torus computes Cauchy's integral over a torus in the space of two
// complex variables. It belongs to N15, Chapter 1.
package torus

import "math/cmplx"

// Func is a function of two complex variables.
type Func func(z, w complex128) complex128

// Circle returns N points with equal distances on the circle of radius r
// around 0. The first one is r.
func Circle(r float64, N int) []complex128 {
	p := make([]complex128, N)
	for k := range p {
		p[k] = cmplx.Rect(r, 2*cmplx.Phase(-1)*float64(k)/float64(N))
	}
	return p
}

// region cauchy

// Value returns the sum for Cauchy's integral of f at (z, w).
// The torus has the radii r1 and r2 and carries N*N points.
func Value(f Func, r1, r2 float64, N int, z, w complex128) complex128 {
	var sum complex128
	for _, a := range Circle(r1, N) {
		for _, b := range Circle(r2, N) {
			sum += f(a, b) * a / (a - z) * b / (b - w)
		}
	}
	return sum / complex(float64(N*N), 0)
}

// endregion

// Coefficient returns the sum for the coefficient of z^j w^k in the power
// series of f at the origin. It is a discrete Fourier sum on the torus.
func Coefficient(f Func, r1, r2 float64, N, j, k int) complex128 {
	var sum complex128
	for _, a := range Circle(r1, N) {
		for _, b := range Circle(r2, N) {
			sum += f(a, b) / power(a, j) / power(b, k)
		}
	}
	return sum / complex(float64(N*N), 0)
}

func power(a complex128, k int) complex128 {
	p := complex128(1)
	for ; k > 0; k-- {
		p *= a
	}
	return p
}
