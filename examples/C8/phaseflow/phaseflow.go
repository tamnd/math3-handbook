// Package phaseflow computes the Legendre transform of a convex function of one
// or two variables and the area of a region of states that a flow carries
// (C8 Chapter 7, alg:hmec-legendre and alg:hmec-phase-area).
package phaseflow

import "math"

// Point is a state (q, p) of a system with one degree of freedom, or a pair of
// velocities or momenta.
type Point [2]float64

// Legendre returns the v with df(v) = p and the value p*v - f(v) of the
// Legendre transform. The derivative df must be continuous and strictly
// increasing and take values below and above p; d2 is its derivative.
func Legendre(f, df, d2 func(float64) float64, p float64) (v, g float64) {
	a, b := -1.0, 1.0
	for df(a) > p {
		a *= 2
	}
	for df(b) < p {
		b *= 2
	}
	// region legendre
	v, last := 0.0, math.Inf(1)
	for i := 0; i < 300; i++ {
		r := df(v) - p
		if r == 0 {
			break
		} else if r < 0 {
			a = v
		} else {
			b = v
		}
		w := a + (b-a)/2
		if h := d2(v); h > 0 && math.Abs(r) <= last/2 {
			w = math.Min(math.Max(v-r/h, a), b)
		}
		if w == v {
			break
		}
		v, last = w, math.Abs(r)
	}
	return v, p*v - f(v)
	// endregion
}

// Convex2 is a convex function of two variables with its derivatives.
type Convex2 struct {
	F    func(Point) float64
	Grad func(Point) Point
	Hess func(Point) (xx, xy, yy float64)
}

// Legendre2 returns the v with grad f(v) = p and the value of the transform.
// It lowers f(v) - p.v by Newton steps, which it shortens when they do not
// lower the function enough, and it uses the step -r where the matrix of the
// second derivatives is not positive definite.
func Legendre2(c Convex2, p Point) (v Point, g float64) {
	phi := func(v Point) float64 { return c.F(v) - p[0]*v[0] - p[1]*v[1] }
	for i := 0; i < 200; i++ {
		d := c.Grad(v)
		r := Point{d[0] - p[0], d[1] - p[1]}
		if math.Hypot(r[0], r[1]) <= 1e-14*(1+math.Hypot(p[0], p[1])) {
			break
		}
		s := Point{-r[0], -r[1]}
		xx, xy, yy := c.Hess(v)
		if det := xx*yy - xy*xy; xx > 0 && det > 0 {
			s = Point{(xy*r[1] - yy*r[0]) / det, (xy*r[0] - xx*r[1]) / det}
		}
		t, slope := 1.0, r[0]*s[0]+r[1]*s[1]
		at := func(t float64) Point { return Point{v[0] + t*s[0], v[1] + t*s[1]} }
		for t > 1e-12 && phi(at(t)) > phi(v)+1e-4*t*slope {
			t /= 2
		}
		v = at(t)
	}
	return v, -phi(v)
}

// Pendulum returns the field of q' = p, p' = -sin q - c p.
func Pendulum(c float64) func(Point) Point {
	return func(z Point) Point { return Point{z[1], -math.Sin(z[0]) - c*z[1]} }
}

// Energy is the Hamiltonian function p^2/2 - cos q of the pendulum.
func Energy(z Point) float64 { return z[1]*z[1]/2 - math.Cos(z[0]) }

// Flow returns the map that carries a state over the time t by n steps of the
// classical Runge-Kutta method.
func Flow(f func(Point) Point, t float64, n int) func(Point) Point {
	h := t / float64(n)
	return func(z Point) Point {
		at := func(s float64, k Point) Point { return Point{z[0] + s*k[0], z[1] + s*k[1]} }
		for i := 0; i < n; i++ {
			k1 := f(z)
			k2 := f(at(h/2, k1))
			k3 := f(at(h/2, k2))
			k4 := f(at(h, k3))
			for j := range z {
				z[j] += h / 6 * (k1[j] + 2*k2[j] + 2*k3[j] + k4[j])
			}
		}
		return z
	}
}

// Circle returns the circle with the center c and the radius r, for s in [0, 1].
func Circle(c Point, r float64) func(float64) Point {
	return func(s float64) Point {
		y, x := math.Sincos(2 * math.Pi * s)
		return Point{c[0] + r*x, c[1] + r*y}
	}
}

// Shoelace returns the signed area of a polygon.
func Shoelace(z []Point) float64 {
	sum := 0.0
	for i, a := range z {
		b := z[(i+1)%len(z)]
		sum += a[0]*b[1] - b[0]*a[1]
	}
	return sum / 2
}

// PhaseArea carries the closed curve c by the map flow and returns the points
// of the image and the signed area inside. It starts with n points and adds
// points until neighbors have a distance of at most d, or d is 0 and it adds none.
func PhaseArea(c func(float64) Point, flow func(Point) Point, n int, d float64) ([]Point, float64) {
	// region area
	var z []Point
	var add func(s0, s1 float64, a, b Point)
	add = func(s0, s1 float64, a, b Point) {
		if d > 0 && math.Hypot(a[0]-b[0], a[1]-b[1]) > d {
			s := (s0 + s1) / 2
			m := flow(c(s))
			add(s0, s, a, m)
			add(s, s1, m, b)
			return
		}
		z = append(z, a)
	}
	first := flow(c(0))
	a := first
	for i := 1; i <= n; i++ {
		b := first
		if i < n {
			b = flow(c(float64(i) / float64(n)))
		}
		add(float64(i-1)/float64(n), float64(i)/float64(n), a, b)
		a = b
	}
	return z, Shoelace(z)
	// endregion
}

// FirstReturn returns the first k >= 1 for which the disk of radius r meets its
// image under k translations of the torus by (x, y).
func FirstReturn(x, y, r float64) int {
	dist := func(u float64) float64 { return math.Abs(u - math.Round(u)) }
	for k := 1; ; k++ {
		if t := float64(k); math.Hypot(dist(t*x), dist(t*y)) < 2*r {
			return k
		}
	}
}
