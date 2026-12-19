// Package integrate integrates differential forms over manifolds by quadrature in charts, for G4, Chapter 9. It has
// Gauss-Legendre quadrature, the integral of a 2-form over the sphere S^2 by the two stereographic charts and a smooth
// partition of unity, integrals over the torus, and both sides of Stokes's theorem for polynomial forms on a
// hemisphere, a cylinder, a solid torus and a torus with a disc removed. It also computes Riemannian volumes and the
// divergence theorem on a cap of S^2, and the volume of the rotation group SO(3) with the metric of R^9.
package integrate

import (
	"math"
	"math/rand"
)

// GaussLegendre returns the n nodes and weights of the Gauss-Legendre rule on [-1, 1], by Newton's method on the
// Legendre polynomial P_n.
func GaussLegendre(n int) (x, w []float64) {
	x, w = make([]float64, n), make([]float64, n)
	for i := 0; i < (n+1)/2; i++ {
		z := math.Cos(math.Pi * (float64(i) + 0.75) / (float64(n) + 0.5))
		var dp float64
		for it := 0; it < 100; it++ {
			p0, p1 := 1.0, z
			for k := 2; k <= n; k++ {
				p0, p1 = p1, ((2*float64(k)-1)*z*p1-(float64(k)-1)*p0)/float64(k)
			}
			if n == 1 {
				p0, p1 = 1.0, z
			}
			dp = float64(n) * (z*p1 - p0) / (z*z - 1)
			dz := p1 / dp
			z -= dz
			if math.Abs(dz) < 1e-16 {
				break
			}
		}
		x[i], x[n-1-i] = -z, z
		w[i] = 2 / ((1 - z*z) * dp * dp)
		w[n-1-i] = w[i]
	}
	return x, w
}

// Quad1 integrates f over [a, b] with m panels of the n-point Gauss-Legendre rule.
func Quad1(f func(float64) float64, a, b float64, m, n int) float64 {
	x, w := GaussLegendre(n)
	h := (b - a) / float64(m)
	s := 0.0
	for j := 0; j < m; j++ {
		c := a + h*(float64(j)+0.5)
		for i := range x {
			s += w[i] * f(c+h/2*x[i])
		}
	}
	return s * h / 2
}

// Quad2 integrates f over the rectangle [a, b] x [c, d] with the product of two composite rules.
func Quad2(f func(u, v float64) float64, a, b, c, d float64, m, n int) float64 {
	return Quad1(func(u float64) float64 {
		return Quad1(func(v float64) float64 { return f(u, v) }, c, d, m, n)
	}, a, b, m, n)
}

// Vec is a point or a vector of R^3.
type Vec [3]float64

func (p Vec) Add(q Vec) Vec       { return Vec{p[0] + q[0], p[1] + q[1], p[2] + q[2]} }
func (p Vec) Scale(c float64) Vec { return Vec{c * p[0], c * p[1], c * p[2]} }
func (p Vec) Dot(q Vec) float64   { return p[0]*q[0] + p[1]*q[1] + p[2]*q[2] }
func (p Vec) Norm() float64       { return math.Sqrt(p.Dot(p)) }
func Cross(p, q Vec) Vec {
	return Vec{p[1]*q[2] - p[2]*q[1], p[2]*q[0] - p[0]*q[2], p[0]*q[1] - p[1]*q[0]}
}
func (p Vec) Sub(q Vec) Vec { return p.Add(q.Scale(-1)) }

// Field is a vector field F on R^3. It stands for the 1-form F . dx and the 2-form
// Phi_F = F1 dy^dz + F2 dz^dx + F3 dx^dy, whose pullback by a map psi(u, v) is F(psi) . (psi_u x psi_v) du^dv.
type Field func(p Vec) Vec

// Step is a smooth step: 0 for x <= 0, 1 for x >= 1, from h(x) = exp(-1/x).
func Step(x float64) float64 {
	h := func(t float64) float64 {
		if t <= 0 {
			return 0
		}
		return math.Exp(-1 / t)
	}
	return h(x) / (h(x) + h(1-x))
}

// RhoSouth is the function of the partition of unity that goes with the chart from the south pole: 0 for
// z <= -1/2, 1 for z >= 1/2. RhoNorth = 1 - RhoSouth goes with the chart from the north pole.
func RhoSouth(p Vec) float64 { return Step(p[2] + 0.5) }

// Stereo returns the inverse of the stereographic chart from the north pole (s = 1) or the south pole (s = -1) at
// (u, v), with its two partial derivatives.
func Stereo(s, u, v float64) (p, pu, pv Vec) {
	D := 1 + u*u + v*v
	p = Vec{2 * u / D, 2 * v / D, s * (1 - 2/D)}
	pu = Vec{2/D - 4*u*u/(D*D), -4 * u * v / (D * D), s * 4 * u / (D * D)}
	pv = Vec{-4 * u * v / (D * D), 2/D - 4*v*v/(D*D), s * 4 * v / (D * D)}
	return
}

// StereoSign is the orientation of the chart from the pole s relative to the outward normal of S^2: +1 if the
// chart is positive, -1 if it reverses the orientation. It is read off at u = v = 0.
func StereoSign(s float64) float64 {
	p, pu, pv := Stereo(s, 0, 0)
	return math.Copysign(1, Cross(pu, pv).Dot(p))
}

// region chart
// ChartPart is the integral of rho * Phi_F over S^2 in the chart from the pole s, where rho is the function of the
// partition of unity that vanishes near that pole. The support lies in the disc u^2 + v^2 <= 3, which the
// computation covers in polar coordinates. The sign of the chart is applied.
func ChartPart(F Field, s float64, m, n int) float64 {
	rho := func(p Vec) float64 {
		if s > 0 {
			return 1 - RhoSouth(p)
		}
		return RhoSouth(p)
	}
	sg := StereoSign(s)
	return sg * Quad2(func(r, t float64) float64 {
		u, v := r*math.Cos(t), r*math.Sin(t)
		p, pu, pv := Stereo(s, u, v)
		return rho(p) * F(p).Dot(Cross(pu, pv)) * r
	}, 0, math.Sqrt(3), 0, 2*math.Pi, m, n)
}

// SphereIntegral is the integral of Phi_F over S^2 with the outward orientation, as the sum of the two chart parts
// (alg:stk-integrate). It returns the total and the parts from the north and the south charts.
func SphereIntegral(F Field, m, n int) (total, north, south float64) {
	north, south = ChartPart(F, 1, m, n), ChartPart(F, -1, m, n)
	return north + south, north, south
}

// endregion

// Torus returns the point of the torus of revolution with the radii R > r at the angles (u, v), with its partial
// derivatives. The normal psi_u x psi_v = r (R + r cos v) N points outward.
func Torus(R, r, u, v float64) (p, pu, pv Vec) {
	c := R + r*math.Cos(v)
	p = Vec{c * math.Cos(u), c * math.Sin(u), r * math.Sin(v)}
	pu = Vec{-c * math.Sin(u), c * math.Cos(u), 0}
	pv = Vec{-r * math.Sin(v) * math.Cos(u), -r * math.Sin(v) * math.Sin(u), r * math.Cos(v)}
	return
}

// TorusArea is the integral of the area form of the torus, |psi_u x psi_v| du dv over the square of the angles.
func TorusArea(R, r float64, m, n int) float64 {
	return Quad2(func(u, v float64) float64 {
		_, pu, pv := Torus(R, r, u, v)
		return Cross(pu, pv).Norm()
	}, 0, 2*math.Pi, 0, 2*math.Pi, m, n)
}

// TorusFlux is the integral of Phi_F over the torus with the outward orientation.
func TorusFlux(F Field, R, r float64, m, n int) float64 {
	return Quad2(func(u, v float64) float64 {
		p, pu, pv := Torus(R, r, u, v)
		return F(p).Dot(Cross(pu, pv))
	}, 0, 2*math.Pi, 0, 2*math.Pi, m, n)
}

// Exp3 is the exponent vector of a monomial x^a y^b z^c.
type Exp3 [3]int

// Poly3 is a polynomial in x, y, z with real coefficients.
type Poly3 map[Exp3]float64

// Eval evaluates the polynomial at p.
func (f Poly3) Eval(p Vec) float64 {
	s := 0.0
	for e, c := range f {
		s += c * math.Pow(p[0], float64(e[0])) * math.Pow(p[1], float64(e[1])) * math.Pow(p[2], float64(e[2]))
	}
	return s
}

// Deriv is the partial derivative in the coordinate i.
func (f Poly3) Deriv(i int) Poly3 {
	g := Poly3{}
	for e, c := range f {
		if e[i] > 0 {
			d := e
			d[i]--
			g[d] += c * float64(e[i])
		}
	}
	return g
}

// Sub is f - g.
func (f Poly3) Sub(g Poly3) Poly3 {
	h := Poly3{}
	for e, c := range f {
		h[e] += c
	}
	for e, c := range g {
		h[e] -= c
	}
	return h
}

// PolyField is a vector field with polynomial coordinates.
type PolyField [3]Poly3

// Field returns the field as a function.
func (F PolyField) Field() Field {
	return func(p Vec) Vec { return Vec{F[0].Eval(p), F[1].Eval(p), F[2].Eval(p)} }
}

// Curl is the curl of F. The form d(F . dx) is Phi_{curl F}.
func (F PolyField) Curl() PolyField {
	return PolyField{F[2].Deriv(1).Sub(F[1].Deriv(2)), F[0].Deriv(2).Sub(F[2].Deriv(0)), F[1].Deriv(0).Sub(F[0].Deriv(1))}
}

// Div is the divergence of F. The form d(Phi_F) is (div F) dx^dy^dz.
func (F PolyField) Div() Poly3 {
	g := Poly3{}
	for i := 0; i < 3; i++ {
		for e, c := range F[i].Deriv(i) {
			g[e] += c
		}
	}
	return g
}

// RandomPoly3 returns a polynomial of degree at most deg with integer coefficients in [-3, 3].
func RandomPoly3(r *rand.Rand, deg int) Poly3 {
	f := Poly3{}
	for a := 0; a <= deg; a++ {
		for b := 0; a+b <= deg; b++ {
			for c := 0; a+b+c <= deg; c++ {
				if k := r.Intn(7) - 3; k != 0 {
					f[Exp3{a, b, c}] = float64(k)
				}
			}
		}
	}
	return f
}

// RandomField returns a polynomial field of degree at most deg.
func RandomField(r *rand.Rand, deg int) PolyField {
	return PolyField{RandomPoly3(r, deg), RandomPoly3(r, deg), RandomPoly3(r, deg)}
}

// LineIntegral is the integral of F . dx along the curve c on [a, b], where dc is the derivative of c.
func LineIntegral(F Field, c, dc func(t float64) Vec, a, b float64, m, n int) float64 {
	return Quad1(func(t float64) float64 { return F(c(t)).Dot(dc(t)) }, a, b, m, n)
}

func circle(rad, h float64) (func(float64) Vec, func(float64) Vec) {
	return func(t float64) Vec { return Vec{rad * math.Cos(t), rad * math.Sin(t), h} },
		func(t float64) Vec { return Vec{-rad * math.Sin(t), rad * math.Cos(t), 0} }
}

// region stokes
// HemisphereStokes returns both sides of Stokes's theorem for the 1-form F . dx on the upper hemisphere z >= 0 of
// S^2 with the outward normal (alg:stk-stokes-check): the integral of d(F . dx) = Phi_{curl F} over the hemisphere,
// in spherical coordinates, and the integral of F . dx along the equator run counterclockwise seen from above.
func HemisphereStokes(F PolyField, m, n int) (lhs, rhs float64) {
	G := F.Curl().Field()
	lhs = Quad2(func(phi, th float64) float64 {
		p := Vec{math.Sin(phi) * math.Cos(th), math.Sin(phi) * math.Sin(th), math.Cos(phi)}
		return G(p).Dot(p) * math.Sin(phi)
	}, 0, math.Pi/2, 0, 2*math.Pi, m, n)
	c, dc := circle(1, 0)
	rhs = LineIntegral(F.Field(), c, dc, 0, 2*math.Pi, m, n)
	return
}

// endregion

// CylinderStokes returns both sides of Stokes's theorem for F . dx on the cylinder x^2 + y^2 = 1, 0 <= z <= h, with
// the outward normal. Its boundary orientation runs the bottom circle counterclockwise seen from above and the top
// circle clockwise.
func CylinderStokes(F PolyField, h float64, m, n int) (lhs, rhs float64) {
	G := F.Curl().Field()
	lhs = Quad2(func(th, z float64) float64 {
		p := Vec{math.Cos(th), math.Sin(th), z}
		N := Vec{math.Cos(th), math.Sin(th), 0}
		return G(p).Dot(N)
	}, 0, 2*math.Pi, 0, h, m, n)
	c0, d0 := circle(1, 0)
	c1, d1 := circle(1, h)
	rhs = LineIntegral(F.Field(), c0, d0, 0, 2*math.Pi, m, n) - LineIntegral(F.Field(), c1, d1, 0, 2*math.Pi, m, n)
	return
}

// SolidTorusStokes returns both sides of Stokes's theorem for the 2-form Phi_F on the solid torus with the radii
// R > r: the integral of d(Phi_F) = (div F) dx^dy^dz over the solid torus, in the coordinates (rho, u, v) with the
// Jacobian rho (R + rho cos v), and the flux of F through the torus with the outward normal.
func SolidTorusStokes(F PolyField, R, r float64, m, n int) (lhs, rhs float64) {
	div := F.Div()
	lhs = Quad1(func(rho float64) float64 {
		return Quad2(func(u, v float64) float64 {
			c := R + rho*math.Cos(v)
			p := Vec{c * math.Cos(u), c * math.Sin(u), rho * math.Sin(v)}
			return div.Eval(p) * rho * c
		}, 0, 2*math.Pi, 0, 2*math.Pi, m, n)
	}, 0, r, m, n)
	rhs = TorusFlux(F.Field(), R, r, m, n)
	return
}

// PuncturedTorusStokes returns both sides of Stokes's theorem for F . dx on the torus M with the radii R > r from
// which the disc (u - pi)^2 + (v - pi)^2 < a^2 of the angle chart is removed. The left side is the integral of
// Phi_{curl F} over the square minus the integral over the disc. The boundary of M is the circle of radius a in the
// chart, run clockwise, because M lies outside it.
func PuncturedTorusStokes(F PolyField, R, r, a float64, m, n int) (lhs, rhs float64) {
	G := F.Curl().Field()
	dens := func(u, v float64) float64 {
		p, pu, pv := Torus(R, r, u, v)
		return G(p).Dot(Cross(pu, pv))
	}
	full := Quad2(dens, 0, 2*math.Pi, 0, 2*math.Pi, m, n)
	disc := Quad2(func(s, t float64) float64 {
		return dens(math.Pi+s*math.Cos(t), math.Pi+s*math.Sin(t)) * s
	}, 0, a, 0, 2*math.Pi, m, n)
	lhs = full - disc
	Ff := F.Field()
	rhs = -Quad1(func(t float64) float64 {
		u, v := math.Pi+a*math.Cos(t), math.Pi+a*math.Sin(t)
		p, pu, pv := Torus(R, r, u, v)
		return Ff(p).Dot(pu.Scale(-a * math.Sin(t)).Add(pv.Scale(a * math.Cos(t))))
	}, 0, 2*math.Pi, m, n)
	return
}

// CapDivergence returns both sides of the divergence theorem on the cap z >= c of the unit sphere for the gradient Y
// of the height z: the integral of div Y = -2z over the cap, computed from the formula
// div Y = (1/sqrt g) d_phi(sqrt g Y^phi) in spherical coordinates with Y = -sin(phi) d_phi and sqrt g = sin(phi),
// and the flux of Y through the boundary circle with the outward conormal, which points south.
func CapDivergence(c float64, m, n int) (lhs, rhs float64) {
	p0 := math.Acos(c)
	flux := func(phi float64) float64 { return math.Sin(phi) * (-math.Sin(phi)) }
	const h = 1e-5
	lhs = Quad2(func(phi, th float64) float64 {
		div := (flux(phi+h) - flux(phi-h)) / (2 * h) / math.Sin(phi)
		return div * math.Sin(phi)
	}, 0, p0, 0, 2*math.Pi, m, n)
	// Along the circle phi = p0 the conormal is d_phi, of length 1, and <Y, d_phi> = -sin(p0); the circle has the
	// length 2 pi sin(p0).
	rhs = -math.Sin(p0) * 2 * math.Pi * math.Sin(p0)
	return
}

// Rodrigues returns the rotation exp(hat w), by the angle |w| about the axis w/|w|.
func Rodrigues(w Vec) [3][3]float64 {
	t := w.Norm()
	K := [3][3]float64{{0, -w[2], w[1]}, {w[2], 0, -w[0]}, {-w[1], w[0], 0}}
	var R [3][3]float64
	a, b := 1.0, 0.5
	if t > 1e-8 {
		a, b = math.Sin(t)/t, (1-math.Cos(t))/(t*t)
	}
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			kk := 0.0
			for k := 0; k < 3; k++ {
				kk += K[i][k] * K[k][j]
			}
			R[i][j] = a*K[i][j] + b*kk
			if i == j {
				R[i][j]++
			}
		}
	}
	return R
}

// SO3Density is the Riemannian volume density sqrt(det g) of SO(3), with the metric tr(A^T B) of R^9, in the
// exponential coordinates w at a point, from the partial derivatives of Rodrigues(w) by central differences.
func SO3Density(w Vec) float64 {
	const h = 1e-5
	var D [3][3][3]float64
	for i := 0; i < 3; i++ {
		e := Vec{}
		e[i] = h
		Rp, Rm := Rodrigues(w.Add(e)), Rodrigues(w.Sub(e))
		for a := 0; a < 3; a++ {
			for b := 0; b < 3; b++ {
				D[i][a][b] = (Rp[a][b] - Rm[a][b]) / (2 * h)
			}
		}
	}
	var g [3][3]float64
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			for a := 0; a < 3; a++ {
				for b := 0; b < 3; b++ {
					g[i][j] += D[i][a][b] * D[j][a][b]
				}
			}
		}
	}
	det := g[0][0]*(g[1][1]*g[2][2]-g[1][2]*g[2][1]) - g[0][1]*(g[1][0]*g[2][2]-g[1][2]*g[2][0]) +
		g[0][2]*(g[1][0]*g[2][1]-g[1][1]*g[2][0])
	return math.Sqrt(det)
}

// SO3Volume is the volume of SO(3) with the metric of R^9: the integral of SO3Density over the ball |w| <= pi of
// @prop:smf-so3-ball, in spherical coordinates (t, a, b) of w. The antipodal points of the boundary sphere give the
// same rotation, but they form a set of measure zero.
func SO3Volume(m, n int) float64 {
	return Quad1(func(t float64) float64 {
		return Quad2(func(a, b float64) float64 {
			w := Vec{t * math.Sin(a) * math.Cos(b), t * math.Sin(a) * math.Sin(b), t * math.Cos(a)}
			return SO3Density(w) * t * t * math.Sin(a)
		}, 0, math.Pi, 0, 2*math.Pi, m, n)
	}, 0, math.Pi, m, n)
}
