// Package mobius computes with Möbius transformations as 2 x 2 complex
// matrices, and with the Schwarz-Christoffel map of the upper half plane onto
// a rectangle, as in N5 Chapter 9 (alg:conf-three-points and
// alg:conf-schwarz-christoffel).
package mobius

import (
	"math"
	"math/cmplx"
)

// Map is the Möbius transformation z -> (a z + b)/(c z + d), stored as the
// matrix [[a, b], [c, d]]. Two matrices that differ by a nonzero factor give
// the same map.
type Map [2][2]complex128

// Inf is the point at infinity of the Riemann sphere.
var Inf = cmplx.Inf()

// Apply returns T(z), with T(infinity) = a/c and T(-d/c) = infinity.
func (m Map) Apply(z complex128) complex128 {
	a, b, c, d := m[0][0], m[0][1], m[1][0], m[1][1]
	if cmplx.IsInf(z) {
		if c == 0 {
			return Inf
		}
		return a / c
	}
	den := c*z + d
	if den == 0 {
		return Inf
	}
	return (a*z + b) / den
}

// Compose returns the matrix of m after n, that is z -> m(n(z)).
func (m Map) Compose(n Map) Map {
	var p Map
	for i := 0; i < 2; i++ {
		for j := 0; j < 2; j++ {
			p[i][j] = m[i][0]*n[0][j] + m[i][1]*n[1][j]
		}
	}
	return p
}

// Inverse returns the matrix [[d, -b], [-c, a]] of the inverse map.
func (m Map) Inverse() Map {
	return Map{{m[1][1], -m[0][1]}, {-m[1][0], m[0][0]}}
}

// Det returns ad - bc.
func (m Map) Det() complex128 {
	return m[0][0]*m[1][1] - m[0][1]*m[1][0]
}

// ToZeroOneInf returns the map that sends z1, z2, z3 to 0, 1 and infinity:
// S(z) = (z - z1)(z2 - z3) / ((z - z3)(z2 - z1)). One of the points may be
// infinity, and then the factors that contain it are left out.
func ToZeroOneInf(z1, z2, z3 complex128) Map {
	switch {
	case cmplx.IsInf(z1):
		return Map{{0, z2 - z3}, {1, -z3}}
	case cmplx.IsInf(z2):
		return Map{{1, -z1}, {1, -z3}}
	case cmplx.IsInf(z3):
		return Map{{1, -z1}, {0, z2 - z1}}
	}
	return Map{{z2 - z3, -z1 * (z2 - z3)}, {z2 - z1, -z3 * (z2 - z1)}}
}

// ThreePoints returns the Möbius map that sends z1, z2, z3 to w1, w2, w3.
// Both triples must consist of distinct points.
func ThreePoints(z1, z2, z3, w1, w2, w3 complex128) Map {
	// region three
	s := ToZeroOneInf(z1, z2, z3)
	t := ToZeroOneInf(w1, w2, w3)
	return t.Inverse().Compose(s)
	// endregion
}

// CrossRatio returns (z, z1, z2, z3), the image of z under the map that sends
// z1, z2, z3 to 0, 1 and infinity.
func CrossRatio(z, z1, z2, z3 complex128) complex128 {
	return ToZeroOneInf(z1, z2, z3).Apply(z)
}

// CircleThrough returns the centre and the radius of the circle through three
// points that are not on a line. It returns ok = false when they lie on a line.
func CircleThrough(p, q, r complex128) (c complex128, rad float64, ok bool) {
	// The centre c solves |c - p| = |c - q| = |c - r|, two linear equations.
	a1, b1 := real(q-p), imag(q-p)
	a2, b2 := real(r-p), imag(r-p)
	d := 2 * (a1*b2 - a2*b1)
	if math.Abs(d) < 1e-14*(cmplx.Abs(q-p)*cmplx.Abs(r-p)+1e-300) {
		return 0, 0, false
	}
	s1 := a1*a1 + b1*b1
	s2 := a2*a2 + b2*b2
	x := (s1*b2 - s2*b1) / d
	y := (a1*s2 - a2*s1) / d
	return p + complex(x, y), math.Hypot(x, y), true
}

// AGM returns the arithmetic-geometric mean of a > 0 and b > 0.
func AGM(a, b float64) float64 {
	for math.Abs(a-b) > 1e-15*a {
		a, b = (a+b)/2, math.Sqrt(a*b)
	}
	return a
}

// EllipticK returns the complete elliptic integral of the first kind,
// K(k) = pi / (2 AGM(1, sqrt(1 - k^2))), for 0 <= k < 1.
func EllipticK(k float64) float64 {
	return math.Pi / (2 * AGM(1, math.Sqrt(1-k*k)))
}

// Simpson returns Simpson's rule for g on [a, b] with n (even) pieces.
func Simpson(g func(float64) float64, a, b float64, n int) float64 {
	h := (b - a) / float64(n)
	s := g(a) + g(b)
	for i := 1; i < n; i++ {
		w := 2.0
		if i%2 == 1 {
			w = 4
		}
		s += w * g(a+float64(i)*h)
	}
	return s * h / 3
}

// Sides returns the two integrals that give the corners of the rectangle: the
// integral of 1/sqrt((1 - t^2)(1 - k^2 t^2)) over [0, 1], and the integral of
// 1/sqrt((t^2 - 1)(1 - k^2 t^2)) over [1, 1/k]. The substitutions t = sin u
// and t = 1 + (1/k - 1) sin^2 u remove the square roots that vanish at the
// ends, and Simpson's rule with n pieces does the rest.
func Sides(k float64, n int) (float64, float64) {
	// region sides
	first := Simpson(func(u float64) float64 {
		s := math.Sin(u)
		return 1 / math.Sqrt(1-k*k*s*s)
	}, 0, math.Pi/2, n)
	second := Simpson(func(u float64) float64 {
		s := math.Sin(u)
		t := 1 + (1/k-1)*s*s
		return 2 / (k * math.Sqrt((t+1)*(1/k+t)))
	}, 0, math.Pi/2, n)
	return first, second
	// endregion
}

// Integrand is (1 - z^2)^{-1/2} (1 - k^2 z^2)^{-1/2} with principal square
// roots. It is holomorphic on the upper half plane.
func Integrand(z complex128, k float64) complex128 {
	kk := complex(k*k, 0)
	return 1 / (cmplx.Sqrt(1-z*z) * cmplx.Sqrt(1-kk*z*z))
}

// SC returns the Schwarz-Christoffel map f(z), the integral of the Integrand
// along the segment from 0 to z, by Simpson's rule with n pieces. The point z
// lies in the closed upper half plane, away from 1, -1, 1/k and -1/k.
func SC(z complex128, k float64, n int) complex128 {
	h := z / complex(float64(n), 0)
	s := Integrand(0, k) + Integrand(z, k)
	for i := 1; i < n; i++ {
		w := complex(2, 0)
		if i%2 == 1 {
			w = 4
		}
		s += w * Integrand(complex(float64(i), 0)*h, k)
	}
	return s * h / 3
}
