// Package hamjac solves the separated equations of C8, Chapter 9: the time and
// the angle along a central orbit by quadrature, the Delaunay variables of a
// Kepler orbit, and the two separated integrals of the problem of two fixed
// centers.
package hamjac

import (
	"errors"
	"math"

	"github.com/tamnd/math3-handbook/examples/C8/kepler"
)

// region quadrature

// Quadrature returns the time and the angle along a central orbit from the
// turning point rmin to the point r(s1), for the mass m, the potential energy
// u, the energy e and the angular momentum mm. It uses n equal steps with
// three Gauss points each.
func Quadrature(m float64, u func(float64) float64, e, mm, rmin, rmax, s1 float64, n int) (t, theta float64) {
	node := [3]float64{-math.Sqrt(0.6), 0, math.Sqrt(0.6)}
	weight := [3]float64{5.0 / 9, 8.0 / 9, 5.0 / 9}
	mid, half := (rmin+rmax)/2, (rmax-rmin)/2
	step := s1 / float64(n)
	for k := 0; k < n; k++ {
		for i, x := range node {
			s := step * (float64(k) + (1+x)/2)
			w := step / 2 * weight[i]
			r := mid - half*math.Cos(s)
			dr := half * math.Sin(s)
			wr := math.Sqrt(2*m*(e-u(r)) - mm*mm/(r*r))
			t += w * m / wr * dr
			theta += w * mm / (r * r * wr) * dr
		}
	}
	return t, theta
}

// endregion

// Delaunay holds the Delaunay variables. L, G, H are the angles l, g, h of
// the chapter, and Lambda, M, M3 are the momenta that belong to them.
type Delaunay struct {
	L, G, H       float64
	Lambda, M, M3 float64
}

// ErrState says that a state has no Delaunay variables.
var ErrState = errors.New("hamjac: the state has no Delaunay variables")

// region delaunay

// Variables returns the Delaunay variables of the state (x, p) of a mass m in
// the potential energy -k/r. It fails if the orbit is not an ellipse with
// 0 < e < 1, or if its plane is the plane x3 = 0.
func Variables(m, k float64, x, p kepler.Vec) (Delaunay, error) {
	r := x.Norm()
	e := p.Dot(p)/(2*m) - k/r
	am := x.Cross(p)
	a := p.Cross(am).Scale(1 / m).Add(x.Scale(-k / r))
	if e >= 0 || am.Norm() == 0 || a.Norm() == 0 || (am[0] == 0 && am[1] == 0) {
		return Delaunay{}, ErrState
	}
	axis := -k / (2 * e)
	lambda := math.Sqrt(m * k * axis)
	ec, es := 1-r/axis, x.Dot(p)/lambda // e cos u and e sin u
	node := kepler.Vec{-am[1], am[0], 0}
	return Delaunay{
		L:      angle(math.Atan2(es, ec) - es),
		G:      angle(math.Atan2(am.Cross(node).Dot(a)/am.Norm(), node.Dot(a))),
		H:      angle(math.Atan2(am[0], -am[1])),
		Lambda: lambda, M: am.Norm(), M3: am[2],
	}, nil
}

// angle moves an angle to the interval [0, 2 pi).
func angle(x float64) float64 {
	x = math.Mod(x, 2*math.Pi)
	if x < 0 {
		x += 2 * math.Pi
	}
	if x >= 2*math.Pi {
		x = 0
	}
	return x
}

// endregion

// TwoCenters is the plane problem of a unit mass that is attracted by the
// centers (-C, 0) and (C, 0) with the strengths K1 and K2.
type TwoCenters struct{ C, K1, K2 float64 }

// Force returns the force at (x1, x2). It is a field for kepler.Step.
func (c TwoCenters) Force(x kepler.Vec) kepler.Vec {
	a := kepler.Vec{x[0] + c.C, x[1], 0}
	b := kepler.Vec{x[0] - c.C, x[1], 0}
	ra, rb := a.Norm(), b.Norm()
	return a.Scale(-c.K1 / (ra * ra * ra)).Add(b.Scale(-c.K2 / (rb * rb * rb)))
}

// Integrals returns the energy E and the second integral F of a state.
func (c TwoCenters) Integrals(x, p kepler.Vec) (e, f float64) {
	r1 := math.Hypot(x[0]+c.C, x[1])
	r2 := math.Hypot(x[0]-c.C, x[1])
	am := x[0]*p[1] - x[1]*p[0]
	e = p.Dot(p)/2 - c.K1/r1 - c.K2/r2
	f = (am*am+c.C*c.C*p[0]*p[0])/2 + c.C*x[0]*(c.K1/r1-c.K2/r2)
	return e, f
}

// Elliptic returns cosh(xi) and cos(eta) of a point.
func (c TwoCenters) Elliptic(x kepler.Vec) (ch, co float64) {
	r1 := math.Hypot(x[0]+c.C, x[1])
	r2 := math.Hypot(x[0]-c.C, x[1])
	return (r1 + r2) / (2 * c.C), (r1 - r2) / (2 * c.C)
}
