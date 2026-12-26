// Package enriched works with finite Lawvere metric spaces, the finite
// categories enriched over [0, ∞]. A space with n points is an n × n table d,
// where d[x][y] is the distance from x to y and may be math.Inf(1).
package enriched

import "math"

// Closure returns the largest Lawvere metric below the table w: the lengths of
// the best trips when w[x][y] is the length of the street from x to y.
func Closure(w [][]float64) [][]float64 {
	t := make([][]float64, len(w))
	for x := range w {
		t[x] = append([]float64(nil), w[x]...)
		t[x][x] = 0
	}
	for y := range t {
		for x := range t {
			for z := range t {
				t[x][z] = min(t[x][z], t[x][y]+t[y][z])
			}
		}
	}
	return t
}

// IsSpace tells if d has zeros on the diagonal and satisfies the triangle
// inequality.
func IsSpace(d [][]float64) bool {
	for x := range d {
		if d[x][x] != 0 {
			return false
		}
		for y := range d {
			for z := range d {
				if d[x][z] > d[x][y]+d[y][z] {
					return false
				}
			}
		}
	}
	return true
}

// Hom is the internal hom [u, v] = (v - u)⁺ of [0, ∞]. It is the least s with
// s + u ≥ v, so it is 0 for u = ∞.
func Hom(u, v float64) float64 {
	if u >= v {
		return 0
	}
	return v - u
}

// Yoneda returns the terms (d(z, y) - d(z, x))⁺ for all z and their supremum,
// which is d(x, y) in a Lawvere metric space.
func Yoneda(d [][]float64, x, y int) (terms []float64, sup float64) {
	for z := range d {
		s := Hom(d[z][x], d[z][y])
		terms = append(terms, s)
		sup = max(sup, s)
	}
	return terms, sup
}

// Pair tests functions f and g on a space with finite distances. The first
// answer is the largest amount by which one of the rules
//
//	f(x) ≤ d(x, y) + f(y), g(y) ≤ g(x) + d(x, y), d(x, y) ≤ f(x) + g(y)
//
// fails, and 0 if none fails. The second is the minimum of g + f. An adjoint
// pair has 0 and 0. A pair at a gap of an infinite space has 0 and, on more
// and more points, a minimum that tends to 0.
func Pair(d [][]float64, f, g []float64) (fail, unit float64) {
	unit = math.Inf(1)
	for x := range d {
		unit = min(unit, g[x]+f[x])
		for y, dxy := range d[x] {
			fail = max(fail, f[x]-dxy-f[y], g[y]-g[x]-dxy, dxy-f[x]-g[y])
		}
	}
	return fail, unit
}
