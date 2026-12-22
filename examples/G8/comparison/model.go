// Package comparison computes triangles in the model planes of constant curvature, hinges on surfaces in R^3, and short
// generators of lattices (Chapter 9 of G8).
package comparison

import "math"

// region model

// Sn returns sn_k(t): sin(rt)/r for k = r^2, sinh(rt)/r for k = -r^2, and t for k = 0.
func Sn(k, t float64) float64 {
	switch r := math.Sqrt(math.Abs(k)); {
	case k > 0:
		return math.Sin(r*t) / r
	case k < 0:
		return math.Sinh(r*t) / r
	}
	return t
}

// Side returns the distance of the ends of the hinge with the sides a, b and the angle g in the plane of curvature k.
// For k > 0 the sides are at most pi/sqrt(k).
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

// Angle returns the angle opposite the side c of the triangle with the sides a, b, c in the plane of curvature k.
func Angle(k, a, b, c float64) float64 {
	q := Sn(k, (c+a-b)/2) * Sn(k, (c-a+b)/2) / (Sn(k, a) * Sn(k, b))
	return 2 * math.Asin(math.Sqrt(max(0, min(1, q))))
}

// endregion
