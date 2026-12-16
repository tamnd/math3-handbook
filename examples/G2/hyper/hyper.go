// Package hyper computes in the hyperboloid model of the hyperbolic plane:
// the points x of R^3 with <x, x> = -1 and x3 > 0, for the Lorentz form
// <x, y> = x1 y1 + x2 y2 - x3 y3. It finds distances, lines as unit normal
// vectors, reflections, the type of an isometry, the solution of a triangle,
// and writes each isometry as a product of at most three reflections. It goes
// with G2, Chapter 10, Section 10.7, and Chapters 11 and 12 use it.
package hyper

import "math"

// A Vec is a vector of R^3.
type Vec [3]float64

// A Mat is a 3 by 3 matrix. M[i][j] is the entry in row i and column j.
type Mat [3][3]float64

// Add returns x + y.
func Add(x, y Vec) Vec { return Vec{x[0] + y[0], x[1] + y[1], x[2] + y[2]} }

// Scale returns a x.
func Scale(a float64, x Vec) Vec { return Vec{a * x[0], a * x[1], a * x[2]} }

// Cross returns the ordinary cross product x times y.
func Cross(x, y Vec) Vec {
	return Vec{x[1]*y[2] - x[2]*y[1], x[2]*y[0] - x[0]*y[2], x[0]*y[1] - x[1]*y[0]}
}

// Origin is the point (0, 0, 1) of the hyperboloid.
var Origin = Vec{0, 0, 1}

// Point lifts (x1, x2) to the point of the hyperboloid above it.
func Point(x1, x2 float64) Vec {
	return Vec{x1, x2, math.Sqrt(1 + x1*x1 + x2*x2)}
}

// Identity returns the identity matrix.
func Identity() Mat { return Mat{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}} }

// Apply returns the product A x.
func (a Mat) Apply(x Vec) Vec {
	var y Vec
	for i := range 3 {
		y[i] = a[i][0]*x[0] + a[i][1]*x[1] + a[i][2]*x[2]
	}
	return y
}

// Mul returns the product A B.
func Mul(a, b Mat) Mat {
	var c Mat
	for i := range 3 {
		for j := range 3 {
			c[i][j] = a[i][0]*b[0][j] + a[i][1]*b[1][j] + a[i][2]*b[2][j]
		}
	}
	return c
}

// Det returns the determinant of A.
func (a Mat) Det() float64 {
	return a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1]) -
		a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0]) +
		a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0])
}

// Trace returns the sum of the diagonal entries of A.
func (a Mat) Trace() float64 { return a[0][0] + a[1][1] + a[2][2] }

// region reflection
// Form returns the Lorentz form <x, y> = x1 y1 + x2 y2 - x3 y3.
func Form(x, y Vec) float64 {
	return x[0]*y[0] + x[1]*y[1] - x[2]*y[2]
}

// Dist returns the distance of two points of the hyperboloid. It is
// arcosh(-<x, y>), computed as 2 arsinh(|x - y|/2) with |v|^2 = <v, v>,
// which keeps full accuracy when x and y are close.
func Dist(x, y Vec) float64 {
	d := Add(x, Scale(-1, y))
	return 2 * math.Asinh(math.Sqrt(math.Max(0, Form(d, d)))/2)
}

// Reflection returns the matrix of x -> x - 2 <x, n> n, the reflection in
// the line with the spacelike unit normal n.
func Reflection(n Vec) Mat {
	var r Mat
	jn := Vec{n[0], n[1], -n[2]} // <x, n> = jn . x
	for i := range 3 {
		for j := range 3 {
			r[i][j] = -2 * n[i] * jn[j]
		}
		r[i][i]++
	}
	return r
}

// Bisector returns the unit normal of the reflection that swaps the
// distinct points x and y: the vector x - y scaled to <n, n> = 1.
func Bisector(x, y Vec) Vec {
	d := Add(x, Scale(-1, y))
	return Scale(1/math.Sqrt(Form(d, d)), d)
}

// endregion reflection

// Line returns a unit normal of the line through the distinct points x and
// y. It is the vector J(x times y), where J changes the sign of the third
// coordinate, so that <n, x> = <n, y> = 0.
func Line(x, y Vec) Vec {
	c := Cross(x, y)
	n := Vec{c[0], c[1], -c[2]}
	return Scale(1/math.Sqrt(Form(n, n)), n)
}

// Angle returns the angle at the point p between the lines toward x and y.
func Angle(p, x, y Vec) float64 {
	u := Add(x, Scale(Form(x, p), p)) // the part of x in the plane p-perp
	v := Add(y, Scale(Form(y, p), p))
	c := Form(u, v) / math.Sqrt(Form(u, u)*Form(v, v))
	return math.Acos(math.Max(-1, math.Min(1, c)))
}

// InGroup reports whether A is in O+(2,1) to the tolerance tol: whether
// A^T J A = J and A keeps the upper sheet.
func InGroup(a Mat, tol float64) bool {
	var col [3]Vec
	for j := range 3 {
		col[j] = Vec{a[0][j], a[1][j], a[2][j]}
	}
	j := Mat{{1, 0, 0}, {0, 1, 0}, {0, 0, -1}}
	for r := range 3 {
		for s := range 3 {
			if math.Abs(Form(col[r], col[s])-j[r][s]) > tol {
				return false
			}
		}
	}
	return a[2][2] > 0
}

// Rotation returns the rotation by the angle t about the point (0, 0, 1).
func Rotation(t float64) Mat {
	c, s := math.Cos(t), math.Sin(t)
	return Mat{{c, -s, 0}, {s, c, 0}, {0, 0, 1}}
}

// Boost returns the translation by the distance t along the line x2 = 0.
func Boost(t float64) Mat {
	c, s := math.Cosh(t), math.Sinh(t)
	return Mat{{c, 0, s}, {0, 1, 0}, {s, 0, c}}
}

// Parabolic returns the parabolic isometry I + sN + (s^2/2)N^2 that fixes
// the lightlike vector (-1, 0, 1).
func Parabolic(s float64) Mat {
	h := s * s / 2
	return Mat{{1 - h, -s, -h}, {s, 1, s}, {h, s, 1 + h}}
}

// A Kind is the type of an isometry.
type Kind int

// The types of isometries.
const (
	IdentityKind   Kind = iota // the identity
	EllipticKind               // a rotation about a point
	ParabolicKind              // fixes one ideal point and no point
	HyperbolicKind             // a translation along a line
	ReversingKind              // reverses orientation (determinant -1)
)

func (k Kind) String() string {
	return [...]string{"identity", "elliptic", "parabolic", "hyperbolic", "reversing"}[k]
}

// Classify returns the type of an element A of O+(2,1) by its determinant
// and its trace, with the tolerance tol.
func Classify(a Mat, tol float64) Kind {
	if a.Det() < 0 {
		return ReversingKind
	}
	t := a.Trace()
	switch {
	case t < 3-tol:
		return EllipticKind
	case t > 3+tol:
		return HyperbolicKind
	}
	for i := range 3 {
		for j := range 3 {
			if math.Abs(a[i][j]-Identity()[i][j]) > tol {
				return ParabolicKind
			}
		}
	}
	return IdentityKind
}

// region decompose
// Decompose returns at most three unit normals n1, ..., nk such that
// A = R(n1) ... R(nk), for A in O+(2,1) and R = Reflection.
func Decompose(a Mat, tol float64) []Vec {
	var ns []Vec
	p := a.Apply(Origin)
	if Dist(p, Origin) > tol {
		n := Bisector(p, Origin) // R(n) swaps p and the origin
		ns = append(ns, n)
		a = Mul(Reflection(n), a) // now a fixes the origin
	}
	// a acts on the plane x3 = 0 by the 2 by 2 block q.
	q00, q01, q10 := a[0][0], a[0][1], a[1][0]
	if q00*a[1][1]-q01*q10 < 0 { // one reflection
		t := math.Atan2(q10, q00) / 2 // the mirror is at the angle t
		return append(ns, Vec{-math.Sin(t), math.Cos(t), 0})
	}
	t := math.Atan2(q10, q00) // a rotation by t
	if math.Abs(t) > tol {
		ns = append(ns, Vec{-math.Sin(t / 2), math.Cos(t / 2), 0}, Vec{0, 1, 0})
	}
	return ns
}

// endregion decompose

// Solve returns the angles alpha, beta, gamma of the hyperbolic triangle
// with the sides a, b, c, opposite to them, by the law of cosines. The
// sides must satisfy the strict triangle inequalities.
func Solve(a, b, c float64) (alpha, beta, gamma float64) {
	ang := func(a, b, c float64) float64 { // the angle opposite a
		x := (math.Cosh(b)*math.Cosh(c) - math.Cosh(a)) / (math.Sinh(b) * math.Sinh(c))
		return math.Acos(math.Max(-1, math.Min(1, x)))
	}
	return ang(a, b, c), ang(b, c, a), ang(c, a, b)
}
