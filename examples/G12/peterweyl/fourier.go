// Package peterweyl computes Fourier series on the group SO(3) and on the
// sphere, and the distance of a random walk of rotations from Haar measure.
package peterweyl

import "math"

// simpson is Simpson's rule with n steps, n even.
func simpson(f func(float64) float64, a, b float64, n int) float64 {
	h := (b - a) / float64(n)
	s := f(a) + f(b)
	for i := 1; i < n; i++ {
		s += float64(2+2*(i%2)) * f(a+float64(i)*h)
	}
	return s * h / 3
}

// Legendre returns P_l(x).
func Legendre(l int, x float64) float64 {
	p, q := 1.0, 0.0
	for k := 1; k <= l; k++ {
		p, q = (float64(2*k-1)*x*p-float64(k-1)*q)/float64(k), p
	}
	return p
}

// ClassCoefficients returns the numbers c_0, ..., c_L of the class function on
// SO(3) with the value f(t) at each turn by the angle t.
//
// region class
func ClassCoefficients(f func(float64) float64, L int) []float64 {
	c := make([]float64, L+1)
	for l := range c {
		a, b := float64(l), float64(l+1)
		c[l] = simpson(func(t float64) float64 {
			return f(t) * (math.Cos(a*t) - math.Cos(b*t)) / math.Pi
		}, 0, math.Pi, 2000)
	}
	return c
}

// endregion

// SpherePart returns the value at the unit vector x of the part of degree l
// of the function f on the sphere.
//
// region sphere
func SpherePart(f func([3]float64) float64, l int, x [3]float64) float64 {
	const m = 64
	circle := func(z float64) float64 { // the mean at the height z
		r, s := math.Sqrt(math.Max(0, 1-z*z)), 0.0
		for j := range m {
			phi := 2 * math.Pi * float64(j) / m
			y := [3]float64{r * math.Cos(phi), r * math.Sin(phi), z}
			s += f(y) * Legendre(l, x[0]*y[0]+x[1]*y[1]+x[2]*y[2])
		}
		return s / m
	}
	return float64(2*l+1) / 2 * simpson(circle, -1, 1, 400)
}

// endregion
