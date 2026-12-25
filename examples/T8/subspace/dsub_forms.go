// Package subspace computes the numbers of the chapter on Schmidt's subspace
// theorem: the small values of a product of three linear forms and the planes
// that hold them, the integers q with a small product of distances, and the
// successive minima of parametric bodies, found by lattice reduction and a
// search in a box.
package subspace

import "math"

var sqrt3 = math.Sqrt(3)

// region product

// Forms returns L_1(u), L_2(u) and L_3(u) for the forms x + √2 y + √3 z,
// x + √2 y - √3 z and x - √2 y - √3 z of Section 9.1.
func Forms(u [3]int64) [3]float64 {
	x, y, z := float64(u[0]), float64(u[1]), float64(u[2])
	a, b := x+math.Sqrt2*y, sqrt3*z
	return [3]float64{a + b, a - b, x - math.Sqrt2*y - b}
}

// Product returns L_1(u) L_2(u) L_3(u).
func Product(u [3]int64) float64 {
	l := Forms(u)
	return l[0] * l[1] * l[2]
}

// Size returns |u|, the largest absolute value of a coordinate.
func Size(u [3]int64) int64 {
	var m int64
	for _, c := range u {
		m = max(m, c, -c)
	}
	return m
}

// SmallPoints returns the integer points u != 0 with |u| <= b and
// |u| |L_1(u) L_2(u) L_3(u)| < 1, in increasing order of x, then y, then z.
func SmallPoints(b int64) [][3]int64 {
	var s [][3]int64
	for x := -b; x <= b; x++ {
		for y := -b; y <= b; y++ {
			for z := -b; z <= b; z++ {
				u := [3]int64{x, y, z}
				if u == [3]int64{} {
					continue
				}
				if float64(Size(u))*math.Abs(Product(u)) < 1 {
					s = append(s, u)
				}
			}
		}
	}
	return s
}

// OnCoordinatePlane reports whether u lies in one of the planes x = 0,
// y = 0 and z = 0.
func OnCoordinatePlane(u [3]int64) bool {
	return u[0] == 0 || u[1] == 0 || u[2] == 0
}

// endregion

// region simultaneous

// Distance returns the distance from t to the nearest integer.
func Distance(t float64) float64 {
	return math.Abs(t - math.Round(t))
}

// Simultaneous returns the integers 1 <= q <= qmax with
// q^(1+delta) |q√2| |q√3| < 1, where |t| is the distance to the nearest integer.
func Simultaneous(qmax int64, delta float64) []int64 {
	var s []int64
	for q := int64(1); q <= qmax; q++ {
		if SimultaneousValue(q, delta) < 1 {
			s = append(s, q)
		}
	}
	return s
}

// SimultaneousValue returns q^(1+delta) |q√2| |q√3|.
func SimultaneousValue(q int64, delta float64) float64 {
	f := float64(q)
	return math.Pow(f, 1+delta) * Distance(f*math.Sqrt2) * Distance(f*sqrt3)
}

// endregion

// region constants

// Ball returns V_n, the volume of the Euclidean unit ball in R^n.
func Ball(n int) float64 {
	return math.Pow(math.Pi, float64(n)/2) / math.Gamma(float64(n)/2+1)
}

// Second returns C_n = 4^n n^(n/2) / V_n, the constant of the upper bound in
// Minkowski's second theorem for a general convex body.
func Second(n int) float64 {
	f := float64(n)
	return math.Pow(4, f) * math.Pow(f, f/2) / Ball(n)
}

// Dual returns c(n) = n 4^n / V_n^2, the constant for the dual minima.
func Dual(n int) float64 {
	return float64(n) * math.Pow(4, float64(n)) / (Ball(n) * Ball(n))
}

// DavenportConstant returns C_n n! / 2^n, the bound of Davenport's lemma.
func DavenportConstant(n int) float64 {
	return Second(n) * math.Gamma(float64(n)+1) / math.Pow(2, float64(n))
}

// endregion

// NormCubeRoot2 returns the norm x^3 + 2y^3 + 4z^3 - 6xyz of x + y∛2 + z∛4.
func NormCubeRoot2(x, y, z int64) int64 {
	return x*x*x + 2*y*y*y + 4*z*z*z - 6*x*y*z
}
