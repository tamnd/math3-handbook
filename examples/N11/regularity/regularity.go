// Package regularity measures how a corner of the domain disturbs a solution of
// Poisson's equation, for N11 Elliptic Equations.
package regularity

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/N11/fem"
)

// region sector

// Rings returns the integrals of |grad u|^2 and |D^2 u|^2 over the parts
// 2^-(j+1) < r < 2^-j, 0 < theta < omega of a sector, for j < n. It uses only
// values of u: central difference quotients with a step of r/1000.
func Rings(u func(x, y float64) float64, omega float64, n int) (first, second []float64) {
	const m = 40 // steps in r and in theta, with the midpoint rule
	for j := 0; j < n; j++ {
		outer := math.Pow(2, -float64(j))
		dr, dt := outer/2/m, omega/m
		a, b := 0.0, 0.0
		for i := 0; i < m; i++ {
			for k := 0; k < m; k++ {
				r, t := outer/2+(float64(i)+0.5)*dr, (float64(k)+0.5)*dt
				x, y, h := r*math.Cos(t), r*math.Sin(t), r/1000
				e, w, o := u(x+h, y), u(x-h, y), u(x, y)
				no, so := u(x, y+h), u(x, y-h)
				ux, uy := (e-w)/(2*h), (no-so)/(2*h)
				uxx, uyy := (e-2*o+w)/(h*h), (no-2*o+so)/(h*h)
				uxy := (u(x+h, y+h) - u(x+h, y-h) - u(x-h, y+h) + u(x-h, y-h)) / (4 * h * h)
				a += (ux*ux + uy*uy) * r * dr * dt
				b += (uxx*uxx + 2*uxy*uxy + uyy*uyy) * r * dr * dt
			}
		}
		first, second = append(first, a), append(second, b)
	}
	return first, second
}

// endregion

// CornerFunction returns r^(pi/omega) sin(pi theta/omega), which is harmonic in
// the sector 0 < theta < omega and 0 on its two sides. For angles close to
// 2 pi the angle theta is taken in the range from -(2 pi - omega)/2.
func CornerFunction(omega float64) func(x, y float64) float64 {
	alpha := math.Pi / omega
	return func(x, y float64) float64 {
		return math.Pow(math.Hypot(x, y), alpha) * math.Sin(alpha*angle(x, y, omega))
	}
}

func angle(x, y, omega float64) float64 {
	t := math.Atan2(y, x)
	if t < -(2*math.Pi-omega)/2 {
		t += 2 * math.Pi
	}
	return t
}

// region graded

// Graded moves the vertices of a mesh toward the corner 0: a vertex at the
// distance d in the maximum norm moves on its ray to the distance d^g.
func Graded(m fem.Mesh, g float64) fem.Mesh {
	p := make([][2]float64, len(m.P))
	for i, q := range m.P {
		if d := math.Max(math.Abs(q[0]), math.Abs(q[1])); d > 0 {
			s := math.Pow(d, g-1)
			p[i] = [2]float64{q[0] * s, q[1] * s}
		}
	}
	m.P = p
	return m
}

// endregion

// Corner is the corner function for the angle 3 pi/2 with its gradient.
func Corner() (u func(x, y float64) float64, grad func(x, y float64) (float64, float64)) {
	const omega = 3 * math.Pi / 2
	return CornerFunction(omega), func(x, y float64) (float64, float64) {
		c, t := 2.0/3*math.Pow(math.Hypot(x, y), -1.0/3), angle(x, y, omega)/3
		return -c * math.Sin(t), c * math.Cos(t)
	}
}

// region harmonic

// Harmonic returns the values at the vertices of the finite element solution of
// Laplace u = 0 with u = g on the boundary: g at the vertices, plus a function
// that is 0 on the boundary, found by the method of conjugate gradients.
func Harmonic(m fem.Mesh, g func(x, y float64) float64) []float64 {
	u := make([]float64, len(m.P))
	for i, p := range m.P {
		u[i] = g(p[0], p[1])
	}
	r, d := m.Apply(u), make([]float64, len(u))
	for i := range r {
		r[i] = -r[i]
		d[i] = r[i]
	}
	rr := dot(r, r)
	for stop := 1e-24 * rr; rr > stop; {
		w := m.Apply(d)
		alpha := rr / dot(d, w)
		for i := range u {
			u[i] += alpha * d[i]
			r[i] -= alpha * w[i]
		}
		old := rr
		rr = dot(r, r)
		for i := range d {
			d[i] = r[i] + rr/old*d[i]
		}
	}
	return u
}

// endregion

func dot(a, b []float64) float64 {
	sum := 0.0
	for i := range a {
		sum += a[i] * b[i]
	}
	return sum
}

// Errors returns the norms in L^2 of u - v and of the gradient of u - v, where v
// has the values val at the vertices and is linear on each triangle. Triangles
// at the corner 0 are cut into small parts, because the gradient is large there.
func Errors(m fem.Mesh, val []float64, u func(x, y float64) float64, grad func(x, y float64) (float64, float64)) (l2, energy float64) {
	for _, t := range m.T {
		_, g := m.Element(t)
		c, depth := m.P[t[0]], 1
		var vx, vy float64
		for i := range t {
			vx += val[t[i]] * g[i][0]
			vy += val[t[i]] * g[i][1]
			if m.P[t[i]] == [2]float64{} {
				depth = 6
			}
		}
		integrate(m.P[t[0]], m.P[t[1]], m.P[t[2]], depth, func(x, y, weight float64) {
			e := u(x, y) - val[t[0]] - vx*(x-c[0]) - vy*(y-c[1])
			gx, gy := grad(x, y)
			l2 += weight * e * e
			energy += weight * ((gx-vx)*(gx-vx) + (gy-vy)*(gy-vy))
		})
	}
	return math.Sqrt(l2), math.Sqrt(energy)
}

// integrate splits a triangle depth times into four equal parts and calls visit
// at the middle points of all sides, with the weights of the quadrature rule.
func integrate(a, b, c [2]float64, depth int, visit func(x, y, weight float64)) {
	d := [2]float64{(b[0] + c[0]) / 2, (b[1] + c[1]) / 2}
	e := [2]float64{(c[0] + a[0]) / 2, (c[1] + a[1]) / 2}
	f := [2]float64{(a[0] + b[0]) / 2, (a[1] + b[1]) / 2}
	if depth > 0 {
		integrate(a, f, e, depth-1, visit)
		integrate(f, b, d, depth-1, visit)
		integrate(e, d, c, depth-1, visit)
		integrate(d, e, f, depth-1, visit)
		return
	}
	w := math.Abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])) / 6
	visit(d[0], d[1], w)
	visit(e[0], e[1], w)
	visit(f[0], f[1], w)
}
