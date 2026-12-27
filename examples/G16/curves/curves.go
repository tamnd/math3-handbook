// Package curves has the computations of Chapter 9 of G16: areas of holomorphic curves in a complex vector space and in
// the projective space, the quotient of the monotonicity theorem, and the conics that split into two lines.
package curves

import (
	"math"
	"math/cmplx"
)

// region curve

// Curve is a map u from the complex plane to C^n. It returns u(z) and the derivative u'(z).
type Curve func(z complex128) (u, du []complex128)

// Area is the integral of u*omega_0 over the ring a < |z| < b. The density of a holomorphic curve is |u'|^2.
func Area(u Curve, a, b float64) float64 {
	density := func(z complex128) float64 {
		_, du := u(z)
		return norm2(du)
	}
	return simpson(a, b, steps, func(r float64) float64 { return r * circle(r, density) })
}

// endregion

// steps is the number of intervals for the radius, and angles is the number of points on each circle.
const steps, angles = 4000, 64

// simpson integrates g from a to b with m intervals, for an even m.
func simpson(a, b float64, m int, g func(float64) float64) float64 {
	h := (b - a) / float64(m)
	sum := g(a) + g(b)
	for i := 1; i < m; i++ {
		sum += float64(2+2*(i%2)) * g(a+float64(i)*h)
	}
	return sum * h / 3
}

// circle is the integral of f over the angles on the circle |z| = r.
func circle(r float64, f func(complex128) float64) float64 {
	sum := 0.0
	for k := 0; k < angles; k++ {
		sum += f(cmplx.Rect(r, 2*math.Pi*float64(k)/angles))
	}
	return 2 * math.Pi * sum / angles
}

func norm2(v []complex128) float64 {
	s := 0.0
	for _, x := range v {
		s += real(x)*real(x) + imag(x)*imag(x)
	}
	return s
}

// Graph is the curve z -> (z, z^k).
func Graph(k int) Curve {
	return func(z complex128) (u, du []complex128) {
		p := complex(1, 0)
		for i := 1; i < k; i++ {
			p *= z
		}
		return []complex128{z, z * p}, []complex128{1, complex(float64(k), 0) * p}
	}
}

// Quotient is a(s)/s^2 for the curve w = z^2, where a(s) is the area in the ball of radius s.
func Quotient(s float64) float64 {
	t := (math.Sqrt(1+4*s*s) - 1) / 2 // |z|^2 on the boundary
	return Area(Graph(2), 0, math.Sqrt(t)) / (s * s)
}

// region energy

// Density is the Fubini-Study area of the curve [u] in the projective space, for a unit of area of the variable z.
func Density(u Curve, z complex128) float64 {
	f, df := u(z)
	sum := 0.0
	for i := range f {
		for j := 0; j < i; j++ {
			sum += norm2([]complex128{f[i]*df[j] - f[j]*df[i]})
		}
	}
	return sum / (norm2(f) * norm2(f))
}

// Energy integrates the density over the ring e^a < |z| < e^b, with the variable log|z| for the radius.
func Energy(u Curve, a, b float64) float64 {
	density := func(z complex128) float64 { return Density(u, z) }
	return simpson(a, b, steps, func(s float64) float64 {
		r := math.Exp(s)
		return r * r * circle(r, density)
	})
}

// endregion

// Conic is the curve xy = eps z^2 in the projective plane, as the map [z^2 : eps : z].
func Conic(eps float64) Curve {
	return func(z complex128) (u, du []complex128) {
		return []complex128{z * z, complex(eps, 0), z}, []complex128{2 * z, 0, 1}
	}
}

// DoubleLine is the curve x^2 = eps^2 yz, as the map [eps z : z^2 : 1].
func DoubleLine(eps float64) Curve {
	e := complex(eps, 0)
	return func(z complex128) (u, du []complex128) {
		return []complex128{e * z, z * z, 1}, []complex128{e, 2 * z, 0}
	}
}

// Rational is the curve [P : Q] of two polynomials. The coefficient of z^k has the index k.
func Rational(p, q []complex128) Curve {
	horner := func(c []complex128, z complex128) (v, d complex128) {
		for i := len(c) - 1; i >= 0; i-- {
			d = d*z + v
			v = v*z + c[i]
		}
		return v, d
	}
	return func(z complex128) (u, du []complex128) {
		a, da := horner(p, z)
		b, db := horner(q, z)
		return []complex128{a, b}, []complex128{da, db}
	}
}

// Neck is the area of the part of xy = eps in the ball of radius r in C^2, for r^2 > 2 eps. The curve is
// (sqrt(eps) e^w, sqrt(eps) e^(-w)) with w = sigma + i theta, and Simpson's rule with m intervals integrates over sigma.
func Neck(eps, r float64, m int) float64 {
	c := math.Acosh(r*r/(2*eps)) / 2
	return 2 * math.Pi * simpson(-c, c, m, func(s float64) float64 { return 2 * eps * math.Cosh(2*s) })
}
