// Package flows computes Hamiltonian flows on the torus, on the sphere, on
// the dual of the Lie algebra so(3) and in the plane. The convention is
// q' = dH/dp, p' = -dH/dq, and z = q + ip.
package flows

import "math"

// Point is a point (q, p) of the plane, or of the torus with (x, y) = (q, p).
type Point [2]float64

// Vec is a vector of three-dimensional space.
type Vec [3]float64

// Field is a field on the plane that depends on the time.
type Field func(t float64, z Point) Point

// region flow

// Flow follows the field x from the time 0 to the time 1 with n steps of the
// Runge-Kutta method of order four.
func Flow(x Field, z Point, n int) Point {
	h := 1 / float64(n)
	add := func(a Point, c float64, b Point) Point {
		return Point{a[0] + c*b[0], a[1] + c*b[1]}
	}
	for i := 0; i < n; i++ {
		t := float64(i) * h
		k1 := x(t, z)
		k2 := x(t+h/2, add(z, h/2, k1))
		k3 := x(t+h/2, add(z, h/2, k2))
		k4 := x(t+h, add(z, h, k3))
		z = add(add(z, h/6, k1), h/3, k2)
		z = add(add(z, h/3, k3), h/6, k4)
	}
	return z
}

// endregion

// Torus returns the energy eps(cos 2 pi x + cos 2 pi y) and its field.
func Torus(eps float64) (func(Point) float64, Field) {
	c := 2 * math.Pi
	h := func(z Point) float64 { return eps * (math.Cos(c*z[0]) + math.Cos(c*z[1])) }
	x := func(_ float64, z Point) Point {
		return Point{-c * eps * math.Sin(c*z[1]), c * eps * math.Sin(c*z[0])}
	}
	return h, x
}

// region flux

// Flux returns the area that the loop s -> gamma(s) sweeps during the isotopy
// phi, with the orientation dt ds. The maps phi are lifts to the plane, and
// phi(1, gamma(s+1)) - phi(1, gamma(s)) may be a vector of integers. The
// cylinder is cut into n times n cells of four corners.
func Flux(phi func(t float64, z Point) Point, gamma func(s float64) Point, n int) float64 {
	at := func(i, j int) Point {
		return phi(float64(i)/float64(n), gamma(float64(j)/float64(n)))
	}
	sum := 0.0
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			a, b, c, d := at(i, j), at(i+1, j), at(i+1, j+1), at(i, j+1)
			sum += ((c[0]-a[0])*(d[1]-b[1]) - (c[1]-a[1])*(d[0]-b[0])) / 2
		}
	}
	return sum
}

// endregion

// Rotate turns u around the unit vector n by the angle a, counterclockwise
// when n points to the reader.
func Rotate(n Vec, a float64, u Vec) Vec {
	c, s, w := math.Cos(a), math.Sin(a), Cross(n, u)
	d := (1 - c) * Dot(n, u)
	return Vec{c*u[0] + s*w[0] + d*n[0], c*u[1] + s*w[1] + d*n[1], c*u[2] + s*w[2] + d*n[2]}
}

// Cross is the cross product.
func Cross(a, b Vec) Vec {
	return Vec{a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]}
}

// Dot is the inner product.
func Dot(a, b Vec) float64 { return a[0]*b[0] + a[1]*b[1] + a[2]*b[2] }

// Body has the principal moments of a rigid body.
type Body [3]float64

// Energy is the kinetic energy at the point eta = -M.
func (b Body) Energy(eta Vec) float64 {
	return (eta[0]*eta[0]/b[0] + eta[1]*eta[1]/b[1] + eta[2]*eta[2]/b[2]) / 2
}

// region midpoint

// Step makes one step of the implicit midpoint rule for eta' = grad H x eta.
// The equation for the new point is solved by repeated substitution, which
// converges if dt |eta| is small.
func (b Body) Step(eta Vec, dt float64) Vec {
	next := eta
	for k := 0; k < 100; k++ {
		var mid, grad Vec
		for j := range mid {
			mid[j] = (eta[j] + next[j]) / 2
			grad[j] = mid[j] / b[j]
		}
		x := Cross(grad, mid)
		old := next
		for j := range next {
			next[j] = eta[j] + dt*x[j]
		}
		if old == next {
			break
		}
	}
	return next
}

// endregion

// Period returns the time in which the orbit of eta closes. It follows the
// orbit with the time step dt until eta_3 changes its sign for the second
// time after the start, and corrects the last step by a secant. The point eta
// must have eta_3 = 0, and the orbit must cross this plane.
func (b Body) Period(eta Vec, dt float64) float64 {
	for n, crossings := 1, 0; ; n++ {
		next := b.Step(eta, dt)
		if n > 1 && (next[2] > 0) != (eta[2] > 0) {
			crossings++
			if crossings == 2 {
				return dt * (float64(n-1) + eta[2]/(eta[2]-next[2]))
			}
		}
		eta = next
	}
}

// Smooth is a smooth step: 0 for s <= 0 and 1 for s >= 1.
func Smooth(s float64) float64 {
	if s <= 0 {
		return 0
	}
	if s >= 1 {
		return 1
	}
	a, b := math.Exp(-1/s), math.Exp(-1/(1-s))
	return a / (a + b)
}

// Shears is the map phi_t(q, p) = (q + tP/2, P) with P = p + tq^2/2.
func Shears(t float64, z Point) Point {
	p := z[1] + t*z[0]*z[0]/2
	return Point{z[0] + t*p/2, p}
}

// region extension

// Extended is the function of the shears times a cutoff on the moving disc.
// The cutoff is 1 for |z| <= 1.2 and 0 for |z| >= 1.8, where phi_t(z) = w.
func Extended(t float64, w Point) float64 {
	q := w[0] - t*w[1]/2
	p := w[1] - t*q*q/2
	chi := Smooth((1.8 - math.Hypot(q, p)) / 0.6)
	return chi * (w[1]*w[1]/4 - q*q*q/6)
}

// endregion

// FieldOf returns the field of a function, with central differences.
func FieldOf(h func(t float64, z Point) float64) Field {
	const d = 1e-5
	return func(t float64, z Point) Point {
		return Point{
			(h(t, Point{z[0], z[1] + d}) - h(t, Point{z[0], z[1] - d})) / (2 * d),
			(h(t, Point{z[0] - d, z[1]}) - h(t, Point{z[0] + d, z[1]})) / (2 * d),
		}
	}
}
