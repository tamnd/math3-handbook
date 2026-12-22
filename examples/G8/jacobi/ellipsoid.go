package jacobi

import "math"

// Ellipsoid holds the half axes a, b, c. Here the geodesics are curves in R^3, so no chart has a pole on the way.
type Ellipsoid [3]float64

// Point returns the point (a sin p cos q, b sin p sin q, c cos p).
func (e Ellipsoid) Point(p, q float64) [3]float64 {
	return [3]float64{e[0] * math.Sin(p) * math.Cos(q), e[1] * math.Sin(p) * math.Sin(q), e[2] * math.Cos(p)}
}

// Direction returns the unit tangent vector at x with the angle a from the direction of growing q, or from the
// direction of the x axis at the two points on the z axis.
func (e Ellipsoid) Direction(x [3]float64, a float64) [3]float64 {
	n := unit(e.gradient(x))
	u := [3]float64{1, 0, 0}
	if n[0] != 0 || n[1] != 0 {
		u = unit([3]float64{-n[1], n[0], 0})
	}
	w := [3]float64{n[1]*u[2] - n[2]*u[1], n[2]*u[0] - n[0]*u[2], n[0]*u[1] - n[1]*u[0]}
	return add(add([3]float64{}, math.Cos(a), u), math.Sin(a), w)
}

// gradient returns (x/a^2, y/b^2, z/c^2), a normal vector.
func (e Ellipsoid) gradient(x [3]float64) [3]float64 {
	return [3]float64{x[0] / (e[0] * e[0]), x[1] / (e[1] * e[1]), x[2] / (e[2] * e[2])}
}

// Curvature returns K = 1/(a^2 b^2 c^2 |m|^4) for the normal vector m = (x/a^2, y/b^2, z/c^2).
func (e Ellipsoid) Curvature(x [3]float64) float64 {
	m := e.gradient(x)
	p := e[0] * e[1] * e[2] * dot(m, m)
	return 1 / (p * p)
}

// orbit is a geodesic with the velocity v at the point x, and a solution j of Jacobi's equation with the derivative k.
type orbit struct {
	x, v [3]float64
	j, k float64
}

func (e Ellipsoid) rate(o orbit) orbit {
	m := e.gradient(o.x)
	return orbit{o.v, add([3]float64{}, -dot(e.gradient(o.v), o.v)/dot(m, m), m), o.k, -e.Curvature(o.x) * o.j}
}

func (o orbit) plus(t float64, d orbit) orbit {
	return orbit{add(o.x, t, d.x), add(o.v, t, d.v), o.j + t*d.j, o.k + t*d.k}
}

func (e Ellipsoid) step(o orbit, h float64) orbit {
	k1 := e.rate(o)
	k2 := e.rate(o.plus(h/2, k1))
	k3 := e.rate(o.plus(h/2, k2))
	k4 := e.rate(o.plus(h, k3))
	return o.plus(h/6, k1).plus(h/3, k2).plus(h/3, k3).plus(h/6, k4)
}

// First returns the length to the first conjugate point of x in the direction of the unit vector v, and that point,
// with steps of the length h. The curvature of an ellipsoid has a positive lower bound, so the point exists.
func (e Ellipsoid) First(x, v [3]float64, h float64) (float64, [3]float64) {
	o := e.step(orbit{x: x, v: v, k: 1}, h)
	for t := h; ; t += h {
		next := e.step(o, h)
		if next.j <= 0 {
			a, b := 0.0, h
			for b-a > 1e-13 {
				if m := (a + b) / 2; e.step(o, m).j > 0 {
					a = m
				} else {
					b = m
				}
			}
			return t + b, e.step(o, b).x
		}
		o = next
	}
}

// region locus

// Lengths returns the lengths to the first conjugate points of x in n directions with equal angles between them.
func (e Ellipsoid) Lengths(x [3]float64, n int, h float64) []float64 {
	var rho []float64
	for i := range n {
		t, _ := e.First(x, e.Direction(x, 2*math.Pi*float64(i)/float64(n)), h)
		rho = append(rho, t)
	}
	return rho
}

// Cusps counts the cusps of the conjugate locus: the changes of sign of the differences of the lengths.
func Cusps(rho []float64) int {
	n, last, count := len(rho), 0.0, 0
	for i := range 2 * n { // the first round only finds the last difference that is not 0
		if d := rho[(i+1)%n] - rho[i%n]; d != 0 {
			if i >= n && d*last < 0 {
				count++
			}
			last = d
		}
	}
	return count
}

// endregion

func dot(u, v [3]float64) float64 { return u[0]*v[0] + u[1]*v[1] + u[2]*v[2] }

func add(u [3]float64, t float64, v [3]float64) [3]float64 {
	return [3]float64{u[0] + t*v[0], u[1] + t*v[1], u[2] + t*v[2]}
}

func unit(v [3]float64) [3]float64 { return add([3]float64{}, 1/math.Sqrt(dot(v, v)), v) }
