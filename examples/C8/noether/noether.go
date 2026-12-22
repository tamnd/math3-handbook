// Package noether computes the integrals that the symmetries of a mechanical
// system give: the ten integrals of N bodies that attract each other, the
// vertical angular momentum of the spherical pendulum, the integral of a screw
// field, the periods of similar Kepler orbits, the time averages of the virial
// theorem, and Jacobi's integral and the equilibria of the circular restricted
// three-body problem (C8 Chapter 5, alg:symn-integrals).
package noether

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C8/kepler"
)

// Field is the right side of a system y' = f(y).
type Field func(y []float64) []float64

// RK4 makes one step of size h of the classical Runge-Kutta method for y' = f(y).
func RK4(f Field, y []float64, h float64) []float64 {
	at := func(c float64, k []float64) []float64 {
		z := make([]float64, len(y))
		for i := range z {
			z[i] = y[i] + c*k[i]
		}
		return z
	}
	k1 := f(y)
	k2 := f(at(h/2, k1))
	k3 := f(at(h/2, k2))
	k4 := f(at(h, k3))
	z := make([]float64, len(y))
	for i := range z {
		z[i] = y[i] + h/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i])
	}
	return z
}

// Pack writes positions and velocities one after the other into one slice.
func Pack(x, v []kepler.Vec) []float64 {
	var y []float64
	for _, u := range append(append([]kepler.Vec{}, x...), v...) {
		y = append(y, u[:]...)
	}
	return y
}

// Unpack is the inverse of Pack.
func Unpack(y []float64) (x, v []kepler.Vec) {
	for i := 0; i < len(y); i += 3 {
		x = append(x, kepler.Vec{y[i], y[i+1], y[i+2]})
	}
	return x[:len(x)/2], x[len(x)/2:]
}

// Bodies is the field of N points with the masses m that attract each other by
// Newton's law with G = 1.
func Bodies(m []float64) Field {
	return func(y []float64) []float64 {
		x, v := Unpack(y)
		a := make([]kepler.Vec, len(m))
		for i := range m {
			for j := 0; j < i; j++ {
				d := x[i].Add(x[j].Scale(-1))
				r := d.Norm()
				f := d.Scale(-m[i] * m[j] / (r * r * r)) // the force on i from j
				a[i] = a[i].Add(f.Scale(1 / m[i]))
				a[j] = a[j].Add(f.Scale(-1 / m[j]))
			}
		}
		return Pack(v, a)
	}
}

// Integrals returns the momentum p, the angular momentum l, the energy e and
// k = mX - tP of N points at the positions x with the velocities v at the time
// t. Each pair has the potential energy u(i, j, r) at the distance r.
func Integrals(m []float64, x, v []kepler.Vec, t float64, u func(i, j int, r float64) float64) (p, l, k kepler.Vec, e float64) {
	// region integrals
	for i := range m {
		q := v[i].Scale(m[i])
		p = p.Add(q)
		l = l.Add(x[i].Cross(q))
		k = k.Add(x[i].Scale(m[i]))
		e += q.Dot(v[i]) / 2
		for j := 0; j < i; j++ {
			e += u(i, j, x[i].Add(x[j].Scale(-1)).Norm())
		}
	}
	return p, l, k.Add(p.Scale(-t)), e
	// endregion
}

// Gravity returns the pair potential -m_i m_j / r.
func Gravity(m []float64) func(i, j int, r float64) float64 {
	return func(i, j int, r float64) float64 { return -m[i] * m[j] / r }
}

// Errors returns the largest distances of the four integrals from their start
// values over n steps of size h.
func Errors(m []float64, x, v []kepler.Vec, h float64, n int) (dp, dl, dk, de float64) {
	u, y := Gravity(m), Pack(x, v)
	p0, l0, k0, e0 := Integrals(m, x, v, 0, u)
	for i := 1; i <= n; i++ {
		y = RK4(Bodies(m), y, h)
		x, v = Unpack(y)
		p, l, k, e := Integrals(m, x, v, float64(i)*h, u)
		dp = math.Max(dp, p.Add(p0.Scale(-1)).Norm())
		dl = math.Max(dl, l.Add(l0.Scale(-1)).Norm())
		dk = math.Max(dk, k.Add(k0.Scale(-1)).Norm())
		de = math.Max(de, math.Abs(e-e0))
	}
	return dp, dl, dk, de
}

// Spherical is the field of the spherical pendulum with g = l = m = 1 on
// (x, x') in space, with the force of the rod found from the constraint.
func Spherical(y []float64) []float64 {
	f := y[2] - y[3]*y[3] - y[4]*y[4] - y[5]*y[5]
	return []float64{y[3], y[4], y[5], f * y[0], f * y[1], f*y[2] - 1}
}

// Screw is the field on (phi, z, phi', z') of a point of mass 1 on the cylinder
// of radius 1 with the potential energy cos(phi - 2z).
func Screw(y []float64) []float64 {
	s := math.Sin(y[0] - 2*y[1])
	return []float64{y[2], y[3], s, -2 * s}
}

// Radial returns the period of the Kepler motion with GM = 1 that starts at
// the distance r with the velocity w orthogonal to the position and w^2 r > 1,
// found by integration with n steps for each unit r^(3/2) of time.
func Radial(r, w float64, n int) float64 {
	field := func(y []float64) []float64 {
		c := math.Pow(y[0]*y[0]+y[1]*y[1], -1.5)
		return []float64{y[2], y[3], -c * y[0], -c * y[1]}
	}
	h := math.Pow(r, 1.5) / float64(n)
	y := []float64{r, 0, 0, w}
	for t := 0.0; ; t += h {
		z := RK4(field, y, h)
		if y[1] < 0 && z[1] >= 0 { // back at the positive first axis
			lo, hi := 0.0, h
			for i := 0; i < 60; i++ {
				mid := (lo + hi) / 2
				if RK4(field, y, mid)[1] < 0 {
					lo = mid
				} else {
					hi = mid
				}
			}
			return t + hi
		}
		y = z
	}
}

// Restricted is the field on (y1, y2, y1', y2') of the circular restricted
// three-body problem in the turning frame, with the mass 1 - mu at (-mu, 0)
// and the mass mu at (1 - mu, 0).
func Restricted(mu float64) Field {
	return func(y []float64) []float64 {
		g1, g2 := effectiveGradient(mu, y[0], y[1])
		return []float64{y[2], y[3], 2*y[3] - g1, -2*y[2] - g2}
	}
}

// effectiveGradient is the gradient of V = U - (y1^2 + y2^2)/2.
func effectiveGradient(mu, a, b float64) (g1, g2 float64) {
	c := (1 - mu) * math.Pow(math.Hypot(a+mu, b), -3)
	d := mu * math.Pow(math.Hypot(a-1+mu, b), -3)
	return c*(a+mu) + d*(a-1+mu) - a, (c + d - 1) * b
}

// Effective is V = U - (y1^2 + y2^2)/2 at the point (a, b).
func Effective(mu, a, b float64) float64 {
	return -(1-mu)/math.Hypot(a+mu, b) - mu/math.Hypot(a-1+mu, b) - (a*a+b*b)/2
}

// Jacobi is the energy function of the restricted problem.
func Jacobi(mu float64, y []float64) float64 {
	return (y[2]*y[2]+y[3]*y[3])/2 + Effective(mu, y[0], y[1])
}

// Equilibria returns the five equilibria for 0 < mu < 1: one on the axis in
// each of the three intervals that the two masses cut, and two that form
// equilateral triangles with them.
func Equilibria(mu float64) [5][2]float64 {
	// region equilibria
	root := func(lo, hi float64) float64 { // V' falls from +inf to -inf
		for i := 0; i < 200; i++ {
			mid := (lo + hi) / 2
			if g, _ := effectiveGradient(mu, mid, 0); g > 0 {
				lo = mid
			} else {
				hi = mid
			}
		}
		return (lo + hi) / 2
	}
	h := math.Sqrt(3) / 2
	return [5][2]float64{
		{root(-mu, 1-mu), 0}, {root(1-mu, 3), 0}, {root(-3, -mu), 0},
		{0.5 - mu, h}, {0.5 - mu, -h},
	}
	// endregion
}
