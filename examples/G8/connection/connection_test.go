package connection

import (
	"fmt"
	"math"
	"math/cmplx"
	"testing"
)

const rad = math.Pi / 180

func close(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.12g, want %.12g (tolerance %g)", name, got, want, tol)
	}
}

func TestChristoffelClosedForms(t *testing.T) {
	// dr^2 + f(r)^2 dtheta^2: G^r_tt = -f f', G^t_rt = f'/f
	for _, c := range []struct {
		name  string
		f     func(Dual) Dual
		v, dv func(float64) float64
	}{
		{"plane", func(r Dual) Dual { return r }, func(r float64) float64 { return r }, func(float64) float64 { return 1 }},
		{"sphere", Dual.Sin, math.Sin, math.Cos},
		{"hyperbolic", func(r Dual) Dual { return r.Exp().Sub(r.Exp().Inv()).Scale(0.5) }, math.Sinh, math.Cosh},
	} {
		g := Diagonal(one, func(x []Dual) Dual { return c.f(x[0]).Mul(c.f(x[0])) })
		G := Christoffel(g, []float64{0.8, 0.3})
		close(t, c.name+" r,tt", G[0][1][1], -c.v(0.8)*c.dv(0.8), 1e-13)
		close(t, c.name+" t,rt", G[1][0][1], c.dv(0.8)/c.v(0.8), 1e-13)
		close(t, c.name+" t,tr", G[1][1][0], c.dv(0.8)/c.v(0.8), 1e-13)
		close(t, c.name+" rest", math.Abs(G[0][0][0])+math.Abs(G[0][0][1])+math.Abs(G[1][0][0])+math.Abs(G[1][1][1]), 0, 1e-14)
		// the divergence of r d_r is 1 + r f'/f
		div := 1 + 0.8*(G[0][0][0]+G[1][0][1])
		t.Logf("%s: div(r d_r) = %.6f at r = 0.8", c.name, div)
		close(t, c.name+" div", div, 1+0.8*c.dv(0.8)/c.v(0.8), 1e-13)
	}
	y := 0.7
	G := Christoffel(HalfPlane, []float64{0.4, y})
	want := [2][2][2]float64{{{0, -1 / y}, {-1 / y, 0}}, {{1 / y, 0}, {0, -1 / y}}}
	for k := range want {
		for i := range want[k] {
			for j := range want[k][i] {
				close(t, fmt.Sprintf("half-plane %d%d%d", k, i, j), G[k][i][j], want[k][i][j], 1e-13)
			}
		}
	}
}

func TestLatitude(t *testing.T) {
	for _, deg := range []float64{15, 30, 60, 90, 120} {
		p := deg * rad
		x, v := []float64{p, 0}, []float64{1, 0}
		w := Transport(Sphere, Latitude(p), v, 0, 2*math.Pi, 400)
		got, want := Angle(Sphere, x, v, w), 2*math.Pi*(1-math.Cos(p))
		e := math.Remainder(got-want, 2*math.Pi)
		t.Logf("%3.0f degrees: angle %.10f, formula %.10f, difference mod 2 pi %.1e", deg, got, want, e)
		close(t, "latitude", e, 0, 1e-8)
		close(t, "length", Inner(Sphere, x, w, w), 1, 1e-9)
	}
}

func TestOrder(t *testing.T) {
	p := 60 * rad
	v, old := []float64{1, 0}, 0.0
	for n := 4; n <= 256; n *= 2 {
		w := Transport(Sphere, Latitude(p), v, 0, 2*math.Pi, n)
		// the exact answer is -v
		e := math.Hypot(w[0]+1, w[1]*math.Sin(p))
		t.Logf("n = %4d: error %.3e, ratio %.2f", n, e, old/e)
		if n >= 64 {
			close(t, "ratio", old/e, 16, 0.4)
		}
		old = e
	}
}

func TestInnerProducts(t *testing.T) {
	g := Ellipsoid(2, 1.5, 1)
	c := Circle(1.2, 0.5, 0.4)
	x, v, w := []float64{1.6, 0.5}, []float64{1, 0}, []float64{0.3, 0.8}
	v1 := Transport(g, c, v, 0, 2*math.Pi, 300)
	w1 := Transport(g, c, w, 0, 2*math.Pi, 300)
	close(t, "vv", Inner(g, x, v1, v1), Inner(g, x, v, v), 1e-9)
	close(t, "vw", Inner(g, x, v1, w1), Inner(g, x, v, w), 1e-9)
	close(t, "ww", Inner(g, x, w1, w1), Inner(g, x, w, w), 1e-9)
}

func TestEllipsoidCurvature(t *testing.T) {
	g := Ellipsoid(2, 1.5, 1)
	for i := range 5 {
		r := 0.1 * float64(i+1)
		x, v := []float64{1.2 + r, 0.5}, []float64{1, 0}
		w := Transport(g, Circle(1.2, 0.5, r), v, 0, 2*math.Pi, 300)
		got, want := Angle(g, x, v, w), EllipsoidCurvature(2, 1.5, 1, 1.2, 0.5, r, 60)
		t.Logf("r = %.1f: angle %.8f, integral of K %.8f", r, got, want)
		close(t, "ellipsoid", got, want, 1e-6)
	}
	// the unit sphere: the same rule gives the area
	close(t, "sphere", EllipsoidCurvature(1, 1, 1, math.Pi/2, 0, 0.01, 50), math.Pi*1e-4, 1e-8)
}

func TestHalfPlane(t *testing.T) {
	// along y = 2 the vector turns clockwise by the angle x/2
	for _, l := range []float64{1, math.Pi, 4 * math.Pi} {
		w := Transport(HalfPlane, Segment([]float64{0, 2}, []float64{l, 2}), []float64{0, 1}, 0, 1, 800)
		close(t, "x", w[0], math.Sin(l/2), 1e-9)
		close(t, "y", w[1], math.Cos(l/2), 1e-9)
	}
}

func TestSmallSquare(t *testing.T) {
	// R(d_phi, d_theta) d_phi = -d_theta and R(d_phi, d_theta) d_theta = sin^2(phi) d_phi on the unit sphere
	p := math.Pi / 3
	x, s2 := []float64{p, 0}, math.Sin(p)*math.Sin(p)
	old := 0.0
	for _, s := range []float64{0.2, 0.1, 0.05, 0.025} {
		a := Square(Sphere, x, []float64{1, 0}, s, s, 60)
		b := Square(Sphere, x, []float64{0, 1}, s, s, 60)
		e := math.Max(math.Hypot(a[0]-1, a[1]-s*s), math.Hypot(b[0]+s*s*s2, b[1]-1))
		t.Logf("s = %.3f: 1 - s^2 R up to %.3e, ratio %.2f, angle/area %.4f", s, e, old/e,
			Angle(Sphere, x, []float64{1, 0}, a)/(s*(math.Cos(p)-math.Cos(p+s))))
		if old > 0 {
			close(t, "third order", old/e, 8, 1)
		}
		old = e
	}
}

func TestLineBundles(t *testing.T) {
	// the tautological bundle: Omega = 2i dx dy/(1+r^2)^2; the integral over the plane, with r = tan(s)
	n, sum := 2000, 0.0
	for i := range n {
		s := math.Pi / 2 * (float64(i) + 0.5) / float64(n)
		r := math.Tan(s)
		sum += 2 * r / math.Pow(1+r*r, 2) / math.Pow(math.Cos(s), 2) * 2 * math.Pi * math.Pi / 2 / float64(n)
	}
	close(t, "tautological", sum, 2*math.Pi, 1e-6)
	// d + i a dtheta: steps of f' = -i a f around the circle
	a, f, h := 0.3, complex(1, 0), 2*math.Pi/2000
	for range 2000 {
		z := complex(0, -a*h)
		f *= 1 + z + z*z/2 + z*z*z/6 + z*z*z*z/24
	}
	close(t, "circle", cmplx.Abs(f-cmplx.Exp(complex(0, -2*math.Pi*a))), 0, 1e-10)
}

func TestTorusHessian(t *testing.T) {
	// the torus ((2 + cos v) cos u, sin v, (2 + cos v) sin u) and its height f = (2 + cos v) sin u
	f := func(u, v float64) float64 { return (2 + math.Cos(v)) * math.Sin(u) }
	h := 1e-4
	for _, c := range []struct{ u, v, f, a, b float64 }{
		{math.Pi / 2, 0, 3, -1. / 3, -1}, {math.Pi / 2, math.Pi, 1, -1, 1},
		{-math.Pi / 2, math.Pi, -1, 1, -1}, {-math.Pi / 2, 0, -3, 1. / 3, 1},
	} {
		uu := (f(c.u+h, c.v) - 2*f(c.u, c.v) + f(c.u-h, c.v)) / (h * h)
		vv := (f(c.u, c.v+h) - 2*f(c.u, c.v) + f(c.u, c.v-h)) / (h * h)
		r := 2 + math.Cos(c.v)
		close(t, "value", f(c.u, c.v), c.f, 1e-12)
		close(t, "along the circle", uu/(r*r), c.a, 1e-6)
		close(t, "around the tube", vv, c.b, 1e-6)
	}
}

func TestLieGroup(t *testing.T) {
	// nabla_X Y = c [X, Y] on so(3) with the cross product: torsion (2c - 1)[X, Y], curvature (c^2 - c)[[X, Y], Z]
	cross := func(a, b [3]float64) [3]float64 {
		return [3]float64{a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]}
	}
	x, y, z := [3]float64{1, 2, -1}, [3]float64{0, 1, 3}, [3]float64{2, -1, 1}
	for _, c := range []float64{0, 0.5, 1} {
		p, q, r := cross(x, cross(y, z)), cross(y, cross(x, z)), cross(cross(x, y), z)
		for i := range 3 {
			close(t, "curvature", c*c*p[i]-c*c*q[i]-c*r[i], (c*c-c)*r[i], 1e-12)
		}
	}
}

// Ten closed curves on the ellipsoid with the half axes 2, 1.5, 1: the angle of return and the integral of K.
func Example() {
	g := Ellipsoid(2, 1.5, 1)
	for i := range 10 {
		p, r := 0.6+0.2*float64(i), 0.4
		x, v := []float64{p + r, 0.5}, []float64{1, 0}
		w := Transport(g, Circle(p, 0.5, r), v, 0, 2*math.Pi, 300)
		a, k := Angle(g, x, v, w), EllipsoidCurvature(2, 1.5, 1, p, 0.5, r, 60)
		fmt.Printf("%.1f %.6f %.6f %t\n", p, a, k, math.Abs(a-k) < 1e-6)
	}
	// Output:
	// 0.6 0.156850 0.156850 true
	// 0.8 0.267248 0.267248 true
	// 1.0 0.437101 0.437101 true
	// 1.2 0.656210 0.656210 true
	// 1.4 0.847387 0.847387 true
	// 1.6 0.907580 0.907580 true
	// 1.8 0.801095 0.801095 true
	// 2.0 0.590360 0.590360 true
	// 2.2 0.380879 0.380879 true
	// 2.4 0.229550 0.229550 true
}
