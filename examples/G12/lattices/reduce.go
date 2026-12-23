// Package lattices reduces bases of plane lattices, draws random lattices of
// covolume 1 and follows them under the flow diag(e^t, e^-t).
package lattices

import "math"

// Vec is a vector of the plane.
type Vec [2]float64

// Dot returns the inner product of v and w.
func Dot(v, w Vec) float64 { return v[0]*w[0] + v[1]*w[1] }

// Det returns the determinant with the columns v and w.
func Det(v, w Vec) float64 { return v[0]*w[1] - v[1]*w[0] }

// Reduce returns a reduced basis of the lattice with the basis v, w: the first
// vector is a shortest one, and |<v, w>| <= <v, v>/2.
//
// region reduce
func Reduce(v, w Vec) (Vec, Vec) {
	for {
		if Dot(w, w) < Dot(v, v) {
			v, w = w, v
		}
		m := math.Round(Dot(v, w) / Dot(v, v))
		if m == 0 {
			return v, w
		}
		u := Vec{w[0] - m*v[0], w[1] - m*v[1]}
		if Dot(u, u) >= Dot(w, w) { // a tie, |<v, w>| = <v, v>/2
			return v, w
		}
		w = u
	}
}

// endregion

// Shape returns the point x + iy of the modular domain for a lattice.
func Shape(v, w Vec) (x, y float64) {
	v, w = Reduce(v, w)
	n := Dot(v, v)
	return Dot(v, w) / n, math.Abs(Det(v, w)) / n
}

// Shortest returns the length of a shortest nonzero vector.
func Shortest(v, w Vec) float64 {
	v, _ = Reduce(v, w)
	return math.Sqrt(Dot(v, v))
}

// Orbit returns the length of a shortest vector of g_t Lambda, where Lambda
// has the basis (1, 0), (alpha, 1) and g_t = diag(e^t, e^-t).
func Orbit(alpha, t float64) float64 {
	a := math.Exp(t)
	return Shortest(Vec{a, 0}, Vec{a * alpha, 1 / a})
}
