// Package sphere solves spherical triangles on the unit sphere: the sides and
// the angles from the vertices, the area by Girard's theorem and by a sum of
// small flat triangles, and the stereographic projection and its inverse. It
// goes with G2, Chapter 7, Section 7.7.
package sphere

import "math"

// A Vec is a vector of R^3. The points of the sphere are the vectors of length 1.
type Vec [3]float64

// Dot returns the inner product of u and v.
func Dot(u, v Vec) float64 { return u[0]*v[0] + u[1]*v[1] + u[2]*v[2] }

// Cross returns the cross product of u and v.
func Cross(u, v Vec) Vec {
	return Vec{u[1]*v[2] - u[2]*v[1], u[2]*v[0] - u[0]*v[2], u[0]*v[1] - u[1]*v[0]}
}

// Norm returns the length of v.
func Norm(v Vec) float64 { return math.Sqrt(Dot(v, v)) }

// Unit returns v divided by its length.
func Unit(v Vec) Vec {
	n := Norm(v)
	return Vec{v[0] / n, v[1] / n, v[2] / n}
}

// FromLatLon returns the point with latitude lat and longitude lon, in degrees.
func FromLatLon(lat, lon float64) Vec {
	f, l := lat*math.Pi/180, lon*math.Pi/180
	return Vec{math.Cos(f) * math.Cos(l), math.Cos(f) * math.Sin(l), math.Sin(f)}
}

// region solve
// Dist returns the spherical distance arccos <x, y> of two points. It uses
// atan2, which keeps its precision for points that are close together.
func Dist(x, y Vec) float64 {
	return math.Atan2(Norm(Cross(x, y)), Dot(x, y))
}

// Angle returns the angle at the vertex c of the triangle abc: the angle
// between the planes through 0, c, a and through 0, c, b.
func Angle(a, b, c Vec) float64 {
	n1, n2 := Cross(c, a), Cross(c, b)
	return math.Atan2(Norm(Cross(n1, n2)), Dot(n1, n2))
}

// endregion solve

// A Triangle holds the sides a, b, c opposite the vertices A, B, C and the
// angles at A, B, C, all in radians.
type Triangle struct {
	SideA, SideB, SideC    float64
	AngleA, AngleB, AngleC float64
}

// Solve returns the sides and the angles of the triangle with vertices A, B, C.
func Solve(A, B, C Vec) Triangle {
	return Triangle{
		SideA: Dist(B, C), SideB: Dist(C, A), SideC: Dist(A, B),
		AngleA: Angle(B, C, A), AngleB: Angle(C, A, B), AngleC: Angle(A, B, C),
	}
}

// Area returns the area of the triangle by Girard's theorem: the angle sum
// minus pi.
func (t Triangle) Area() float64 {
	return t.AngleA + t.AngleB + t.AngleC - math.Pi
}

// region area
// FlatArea cuts the triangle ABC k times into four, with the midpoints of the
// sides pushed out to the sphere, and returns the sum of the areas of the
// 4^k flat triangles with the same corners.
func FlatArea(A, B, C Vec, k int) float64 {
	if k == 0 {
		return Norm(Cross(Vec{B[0] - A[0], B[1] - A[1], B[2] - A[2]},
			Vec{C[0] - A[0], C[1] - A[1], C[2] - A[2]})) / 2
	}
	mid := func(u, v Vec) Vec { return Unit(Vec{u[0] + v[0], u[1] + v[1], u[2] + v[2]}) }
	ab, bc, ca := mid(A, B), mid(B, C), mid(C, A)
	return FlatArea(A, ab, ca, k-1) + FlatArea(ab, B, bc, k-1) +
		FlatArea(ca, bc, C, k-1) + FlatArea(ab, bc, ca, k-1)
}

// endregion area

// Stereo returns the stereographic projection (x1, x2) / (1 - x3) of a point
// x of the sphere other than the north pole (0, 0, 1).
func Stereo(x Vec) (u, v float64) {
	return x[0] / (1 - x[2]), x[1] / (1 - x[2])
}

// InvStereo returns the point of the sphere that Stereo maps to (u, v).
func InvStereo(u, v float64) Vec {
	r2 := u*u + v*v
	return Vec{2 * u / (r2 + 1), 2 * v / (r2 + 1), (r2 - 1) / (r2 + 1)}
}
