// Package kepler computes the orbit elements of the Kepler problem, solves
// Kepler's equation, integrates Newton's equations in a central field by the
// classical Runge-Kutta method, and gives the period of the pendulum (C8
// Chapter 1, alg:nwtn-orbit-elements and alg:nwtn-kepler-equation).
package kepler

import "math"

// Vec is a vector of R^3.
type Vec [3]float64

// Add returns u + v.
func (u Vec) Add(v Vec) Vec { return Vec{u[0] + v[0], u[1] + v[1], u[2] + v[2]} }

// Scale returns c u.
func (u Vec) Scale(c float64) Vec { return Vec{c * u[0], c * u[1], c * u[2]} }

// Dot returns the dot product of u and v.
func (u Vec) Dot(v Vec) float64 { return u[0]*v[0] + u[1]*v[1] + u[2]*v[2] }

// Cross returns the cross product u x v.
func (u Vec) Cross(v Vec) Vec {
	return Vec{u[1]*v[2] - u[2]*v[1], u[2]*v[0] - u[0]*v[2], u[0]*v[1] - u[1]*v[0]}
}

// Norm returns the length of u.
func (u Vec) Norm() float64 { return math.Sqrt(u.Dot(u)) }

// Elements are the constants of a Kepler motion and the shape of its orbit.
type Elements struct {
	E      float64 // total energy
	M      Vec     // angular momentum m x × v
	A      Vec     // Runge-Lenz vector v × M - GM m x/|x|
	P      float64 // parameter |M|^2/(GM m^2)
	Ecc    float64 // eccentricity |A|/(GM m)
	Axis   float64 // semimajor axis -GM m/(2E), for E < 0
	Period float64 // 2 pi sqrt(Axis^3/GM), for E < 0
	RMin   float64 // nearest distance P/(1 + Ecc)
	RMax   float64 // farthest distance P/(1 - Ecc), for Ecc < 1
}

// OrbitElements returns the elements of the motion of a mass m in the field
// -GM m x/|x|^3 that passes through x with the velocity v. It needs
// x × v != 0: for a radial motion M = 0 and RMax would be 0/0.
func OrbitElements(gm, m float64, x, v Vec) Elements {
	// region elements
	r := x.Norm()
	var el Elements
	el.E = m*v.Dot(v)/2 - gm*m/r
	el.M = x.Cross(v).Scale(m)
	el.A = v.Cross(el.M).Add(x.Scale(-gm * m / r))
	el.P = el.M.Dot(el.M) / (gm * m * m)
	el.Ecc = el.A.Norm() / (gm * m)
	el.RMin = el.P / (1 + el.Ecc)
	if el.E < 0 {
		el.Axis = -gm * m / (2 * el.E)
		el.Period = 2 * math.Pi * math.Sqrt(el.Axis*el.Axis*el.Axis/gm)
		el.RMax = el.P / (1 - el.Ecc)
	}
	// endregion
	return el
}

// SolveKepler returns the solution u of Kepler's equation u - e sin u = l for
// 0 <= e < 1, by Newton's method started at pi after l is moved to [0, pi].
func SolveKepler(l, e float64) float64 {
	// region kepler
	k := math.Round(l / (2 * math.Pi))
	l -= 2 * math.Pi * k
	sign := 1.0
	if l < 0 {
		sign, l = -1, -l
	}
	u := math.Pi
	for i := 0; i < 50; i++ {
		du := (u - e*math.Sin(u) - l) / (1 - e*math.Cos(u))
		u -= du
		if math.Abs(du) <= 1e-15*(1+u) {
			break
		}
	}
	return 2*math.Pi*k + sign*u
	// endregion
}

// State is a position and a velocity.
type State struct{ X, V Vec }

// Step makes one step of size h of the classical Runge-Kutta method for the
// system x' = v, v' = a(x), the motion of a point in a field of force per
// unit mass.
func Step(a func(Vec) Vec, s State, h float64) State {
	// region rk4
	k1x, k1v := s.V, a(s.X)
	k2x, k2v := s.V.Add(k1v.Scale(h/2)), a(s.X.Add(k1x.Scale(h/2)))
	k3x, k3v := s.V.Add(k2v.Scale(h/2)), a(s.X.Add(k2x.Scale(h/2)))
	k4x, k4v := s.V.Add(k3v.Scale(h)), a(s.X.Add(k3x.Scale(h)))
	x := s.X.Add(k1x.Add(k2x.Scale(2)).Add(k3x.Scale(2)).Add(k4x).Scale(h / 6))
	v := s.V.Add(k1v.Add(k2v.Scale(2)).Add(k3v.Scale(2)).Add(k4v).Scale(h / 6))
	return State{x, v}
	// endregion
}

// Newton returns the field of force per unit mass -GM x/|x|^3.
func Newton(gm float64) func(Vec) Vec {
	return func(x Vec) Vec {
		r := x.Norm()
		return x.Scale(-gm / (r * r * r))
	}
}

// Position returns the point at the time t of the Kepler motion with the
// semimajor axis a, the eccentricity e < 1 and the mean motion n, which is at
// the nearest point (a(1 - e), 0, 0) at the time 0 and turns counterclockwise.
func Position(a, e, n, t float64) Vec {
	u := SolveKepler(n*t, e)
	return Vec{a * (math.Cos(u) - e), a * math.Sqrt(1-e*e) * math.Sin(u), 0}
}

// PendulumPeriod returns the period 4 K(sin(A/2)) of the pendulum q' = p,
// p' = -sin q with the amplitude 0 < A < pi, with K computed by the
// arithmetic-geometric mean.
func PendulumPeriod(amp float64) float64 {
	a, b := 1.0, math.Cos(amp/2)
	for i := 0; i < 40 && math.Abs(a-b) > 1e-16; i++ {
		a, b = (a+b)/2, math.Sqrt(a*b)
	}
	return 2 * math.Pi / a
}
