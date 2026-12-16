package surface

import (
	"math"
	"testing"
)

func TestCurvaturesSphereCylinder(t *testing.T) {
	// With the outward normal the unit sphere has K = 1 and H = -1.
	K, H := Curvatures(Sphere, 0.3, 0.7, 1e-4)
	if !near(K, 1, 1e-6) || !near(H, -1, 1e-6) {
		t.Errorf("sphere: K, H = %g, %g", K, H)
	}
	cyl := func(u, v float64) Vec { return Vec{2 * math.Cos(u), 2 * math.Sin(u), v} }
	K, H = Curvatures(cyl, 0.3, 0.7, 1e-4)
	if !near(K, 0, 1e-6) || !near(H, -0.25, 1e-6) {
		t.Errorf("cylinder: K, H = %g, %g", K, H)
	}
}

func TestCurvaturesTorus(t *testing.T) {
	a, r := 2.0, 0.8
	x := Torus(a, r)
	for _, v := range []float64{0, 1, 2, 3, -2.5} {
		K, H := Curvatures(x, 0.5, v, 1e-4)
		c := math.Cos(v)
		wantK := c / (r * (a + r*c))
		wantH := -(a + 2*r*c) / (2 * r * (a + r*c))
		if !near(K, wantK, 1e-6) || !near(H, wantH, 1e-6) {
			t.Errorf("torus at v = %g: K, H = %g, %g, want %g, %g", v, K, H, wantK, wantH)
		}
	}
}

func TestCurvaturesMinimal(t *testing.T) {
	// The catenoid and the helicoid have H = 0 and K = -1/cosh^4 v and -1/(1 + v^2)^2.
	for _, v := range []float64{-1, 0, 0.5, 1.5} {
		K, H := Curvatures(Catenoid, 0.4, v, 1e-4)
		if want := -math.Pow(math.Cosh(v), -4); !near(K, want, 1e-6) || !near(H, 0, 1e-6) {
			t.Errorf("catenoid at v = %g: K, H = %g, %g, want %g, 0", v, K, H, want)
		}
		K, H = Curvatures(Helicoid, 0.4, v, 1e-4)
		if want := -1 / ((1 + v*v) * (1 + v*v)); !near(K, want, 1e-6) || !near(H, 0, 1e-6) {
			t.Errorf("helicoid at v = %g: K, H = %g, %g, want %g, 0", v, K, H, want)
		}
	}
}

func TestCurvaturesGraph(t *testing.T) {
	// The graph of h = (x^2 - y^2)/2 + x^3: K = det Hess h / (1 + |grad h|^2)^2.
	h := func(x, y float64) float64 { return (x*x-y*y)/2 + x*x*x }
	for _, p := range [][2]float64{{0, 0}, {0.3, -0.2}, {-0.5, 0.4}} {
		x, y := p[0], p[1]
		hx, hy, hxx, hyy := x+3*x*x, -y, 1+6*x, -1.0
		w := 1 + hx*hx + hy*hy
		wantK := hxx * hyy / (w * w)
		wantH := ((1+hy*hy)*hxx + (1+hx*hx)*hyy) / (2 * math.Pow(w, 1.5))
		K, H := Curvatures(Graph(h), x, y, 1e-4)
		if !near(K, wantK, 1e-6) || !near(H, wantH, 1e-6) {
			t.Errorf("graph at %v: K, H = %g, %g, want %g, %g", p, K, H, wantK, wantH)
		}
	}
}

func TestCurvaturesEllipsoidLevelSet(t *testing.T) {
	// K of the ellipsoid x^2/a^2 + y^2/b^2 + z^2/c^2 = 1 is 1 / (a^2 b^2 c^2 (x^2/a^4 + y^2/b^4 + z^2/c^4)^2).
	a, b, c := 3.0, 2.0, 1.0
	x := Ellipsoid(a, b, c)
	for _, p := range [][2]float64{{0.2, 0.3}, {1.4, -0.9}, {2.5, 0.1}} {
		q := x(p[0], p[1])
		s := q[0]*q[0]/(a*a*a*a) + q[1]*q[1]/(b*b*b*b) + q[2]*q[2]/(c*c*c*c)
		want := 1 / (a * a * b * b * c * c * s * s)
		if K, _ := Curvatures(x, p[0], p[1], 1e-4); !near(K, want, 1e-6) {
			t.Errorf("ellipsoid at %v: K = %g, want %g", p, K, want)
		}
	}
}
