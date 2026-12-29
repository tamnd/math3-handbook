// Package cxgeo computes with points of the plane as complex numbers, with the formulas of the dictionary of
// G24 Chapter 8, and it tests a statement about triangles on random examples.
package cxgeo

import (
	"math"
	"math/cmplx"
	"math/rand/v2"
	"sort"
)

// Omega is the cube root of unity cos 120° + i sin 120°.
var Omega = cmplx.Rect(1, 2*math.Pi/3)

// Conj returns the conjugate of z.
func Conj(z complex128) complex128 { return cmplx.Conj(z) }

// Cross returns Im(conj(b - a) (c - a)). It is positive when a, b, c run counterclockwise, negative when they
// run clockwise, and 0 when they are collinear.
func Cross(a, b, c complex128) float64 { return imag(Conj(b-a) * (c - a)) }

// DirAngle returns the directed angle ABC of lines in degrees, in [0, 180). The quotient q = (c - b)/(a - b)
// gives q/conj(q) = cos 2x + i sin 2x for x = DirAngle(a, b, c).
func DirAngle(a, b, c complex128) float64 {
	q := (c - b) / (a - b)
	x := cmplx.Phase(q/Conj(q)) * 90 / math.Pi
	if x < 0 {
		x += 180
	}
	return x
}

// CrossQuotient returns ((c - a)(d - b))/((c - b)(d - a)). It is real exactly when the four different points
// lie on a circle or on a line.
func CrossQuotient(a, b, c, d complex128) complex128 {
	return (c - a) * (d - b) / ((c - b) * (d - a))
}

// The next functions take points a, b, c, d of the unit circle.

// Foot returns the foot of the perpendicular from any point z to the line through a and b.
func Foot(a, b, z complex128) complex128 { return (a + b + z - a*b*Conj(z)) / 2 }

// TangentsMeet returns the common point of the tangents at a and b. It needs a + b != 0.
func TangentsMeet(a, b complex128) complex128 { return 2 * a * b / (a + b) }

// ChordsMeet returns the common point of the lines ab and cd. It needs ab != cd.
func ChordsMeet(a, b, c, d complex128) complex128 {
	return (a*b*(c+d) - c*d*(a+b)) / (a*b - c*d)
}

// Orthocentre returns a + b + c, the orthocentre when the circumcentre is 0.
func Orthocentre(a, b, c complex128) complex128 { return a + b + c }

// SquareRoots returns u, v, w with u*u = a, v*v = b, w*w = c, chosen so that -vw, -wu, -uv are the midpoints of
// the arcs bc, ca, ab that do not contain the third point. The three points must be different.
func SquareRoots(a, b, c complex128) (u, v, w complex128) {
	half := func(z complex128) float64 { // half the argument, in [0, pi)
		t := cmplx.Phase(z)
		if t < 0 {
			t += 2 * math.Pi
		}
		return t / 2
	}
	pts := []complex128{a, b, c}
	idx := []int{0, 1, 2}
	sort.Slice(idx, func(i, j int) bool { return half(pts[idx[i]]) < half(pts[idx[j]]) })
	r := make([]complex128, 3)
	for k, i := range idx {
		r[i] = cmplx.Rect(1, half(pts[i]))
		if k == 1 {
			r[i] = -r[i]
		}
	}
	return r[0], r[1], r[2]
}

// Incentre returns the incentre of the triangle abc on the unit circle, -(uv + vw + wu).
func Incentre(a, b, c complex128) complex128 {
	u, v, w := SquareRoots(a, b, c)
	return -(u*v + v*w + w*u)
}

// The next functions take any points.

// SimilarityCentre returns the fixed point beta/(1 - alpha) of z -> alpha z + beta. It needs alpha != 1.
func SimilarityCentre(alpha, beta complex128) complex128 { return beta / (1 - alpha) }

// Apex returns the point x that makes b, x, c an equilateral triangle in counterclockwise order, the solution of
// b + Omega x + Omega^2 c = 0.
func Apex(b, c complex128) complex128 { return -(b + Omega*Omega*c) / Omega }

// Napoleon returns the centres of the equilateral triangles bxc, cya, azb, each in counterclockwise order.
func Napoleon(a, b, c complex128) (p, q, r complex128) {
	p = (b + c + Apex(b, c)) / 3
	q = (c + a + Apex(c, a)) / 3
	r = (a + b + Apex(a, b)) / 3
	return p, q, r
}

// region guess

// Guess is a statement about a triangle abc on the unit circle. It returns
// a number that is 0 when the statement holds for this triangle.
type Guess func(a, b, c complex128) complex128

// Worst tries the guess on n random triangles on the unit circle, with a
// fixed seed. It returns the largest modulus of the result. A small value
// is evidence, not a proof.
func Worst(g Guess, n int, seed uint64) float64 {
	r := rand.New(rand.NewPCG(seed, 8))
	on := func() complex128 { return cmplx.Rect(1, 2*math.Pi*r.Float64()) }
	worst := 0.0
	for k := 0; k < n; k++ {
		worst = math.Max(worst, cmplx.Abs(g(on(), on(), on())))
	}
	return worst
}

// endregion
