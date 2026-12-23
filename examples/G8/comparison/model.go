// Package comparison computes triangles in the model planes of constant curvature, hinges on surfaces in R^3, and short
// generators of lattices (Chapter 9 of G8).
package comparison

import "math"

// region model

// Sn returns sn_k(t).
func Sn(k, t float64) float64 {
	switch r := math.Sqrt(math.Abs(k)); {
	case k > 0:
		return math.Sin(r*t) / r
	case k < 0:
		return math.Sinh(r*t) / r
	}
	return t
}

// Side returns side_k(a, b, g) for sides a, b of at most D_k.
func Side(k, a, b, g float64) float64 {
	u, v := Sn(k, (a-b)/2), math.Sin(g/2)
	s := math.Sqrt(u*u + Sn(k, a)*Sn(k, b)*v*v) // s = Sn(k, c/2)
	switch r := math.Sqrt(math.Abs(k)); {
	case k > 0:
		return 2 / r * math.Asin(min(1, r*s))
	case k < 0:
		return 2 / r * math.Asinh(r*s)
	}
	return 2 * s
}

// Angle returns the angle opposite c in the model triangle with the sides a, b, c.
func Angle(k, a, b, c float64) float64 {
	q := Sn(k, (c+a-b)/2) * Sn(k, (c-a+b)/2) / (Sn(k, a) * Sn(k, b))
	return 2 * math.Asin(math.Sqrt(max(0, min(1, q))))
}

// endregion
