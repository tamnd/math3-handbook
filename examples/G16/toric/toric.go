// Package toric tests the lattice condition of Delzant polygons, cuts their
// corners, reads areas and self-intersections from them, and samples the
// diagonals of Hermitian matrices with a given spectrum.
package toric

import (
	"math"
	"math/cmplx"
	"math/rand/v2"
)

// Vec is a vector of Z^2.
type Vec [2]int

// Det returns the determinant of the matrix with the columns u and v.
func Det(u, v Vec) int { return u[0]*v[1] - u[1]*v[0] }

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	if a < 0 {
		return -a
	}
	return a
}

// Primitive returns the primitive vector in the direction from p to q and the
// lattice length of the segment. The points must be different.
func Primitive(p, q Vec) (Vec, int) {
	u := Vec{q[0] - p[0], q[1] - p[1]}
	l := gcd(u[0], u[1])
	return Vec{u[0] / l, u[1] / l}, l
}

// region delzant

// IsDelzant tests a convex polygon with integer corners in counterclockwise order.
func IsDelzant(p []Vec) bool {
	d := len(p)
	for i := range p {
		in, _ := Primitive(p[(i+d-1)%d], p[i])
		out, _ := Primitive(p[i], p[(i+1)%d])
		if Det(in, out) != 1 {
			return false
		}
	}
	return true
}

// endregion

// Normals returns the primitive inward normals. Normal i belongs to the side
// from p[i] to p[i+1].
func Normals(p []Vec) []Vec {
	n := make([]Vec, len(p))
	for i := range p {
		u, _ := Primitive(p[i], p[(i+1)%len(p)])
		n[i] = Vec{-u[1], u[0]}
	}
	return n
}

// Lengths returns the lattice lengths of the sides.
func Lengths(p []Vec) []int {
	l := make([]int, len(p))
	for i := range p {
		_, l[i] = Primitive(p[i], p[(i+1)%len(p)])
	}
	return l
}

// region selfint

// SelfIntersections returns the numbers e[i] with nu[i-1] + nu[i+1] = -e[i] nu[i].
func SelfIntersections(p []Vec) []int {
	nu, d := Normals(p), len(p)
	e := make([]int, d)
	for i := range nu {
		// det(nu[i-1], nu[i+1]) = -e[i] det(nu[i-1], nu[i]), and the last factor is 1
		e[i] = -Det(nu[(i+d-1)%d], nu[(i+1)%d])
	}
	return e
}

// endregion

// CutCorner removes the simplex of size c at the corner number i. The number c
// must be positive and smaller than the lattice lengths of both sides there.
func CutCorner(p []Vec, i, c int) []Vec {
	d := len(p)
	back, _ := Primitive(p[i], p[(i+d-1)%d])
	next, _ := Primitive(p[i], p[(i+1)%d])
	q := append([]Vec{}, p[:i]...)
	q = append(q, Vec{p[i][0] + c*back[0], p[i][1] + c*back[1]})
	q = append(q, Vec{p[i][0] + c*next[0], p[i][1] + c*next[1]})
	return append(q, p[i+1:]...)
}

// DoubleArea returns twice the area of the polygon.
func DoubleArea(p []Vec) int {
	s := 0
	for i := range p {
		s += Det(p[i], p[(i+1)%len(p)])
	}
	return s
}

// Trapezoid returns the corners of the trapezoid with 0 <= x <= b and
// 0 <= y <= a + k(b - x).
func Trapezoid(a, b, k int) []Vec {
	return []Vec{{0, 0}, {b, 0}, {b, a}, {0, a + k*b}}
}

// Diagonal returns the diagonal of U diag(l) U*, for a random unitary U.
func Diagonal(l []float64, r *rand.Rand) []float64 {
	n := len(l)
	u := make([][]complex128, n) // u[j] is the column j of U
	for j := range u {
		u[j] = make([]complex128, n)
		for i := range u[j] {
			u[j][i] = complex(r.NormFloat64(), r.NormFloat64())
		}
		for _, v := range u[:j] {
			s := dot(v, u[j])
			for i := range v {
				u[j][i] -= s * v[i]
			}
		}
		s := complex(math.Sqrt(real(dot(u[j], u[j]))), 0)
		for i := range u[j] {
			u[j][i] /= s
		}
	}
	a := make([]float64, n)
	for i := range a {
		for j := range u {
			a[i] += l[j] * real(u[j][i]*cmplx.Conj(u[j][i]))
		}
	}
	return a
}

// dot returns the sum of conj(u[i]) v[i].
func dot(u, v []complex128) complex128 {
	var s complex128
	for i := range u {
		s += cmplx.Conj(u[i]) * v[i]
	}
	return s
}
