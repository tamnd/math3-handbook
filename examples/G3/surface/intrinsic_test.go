package surface

import (
	"math"
	"testing"
)

func TestChristoffelPolar(t *testing.T) {
	// The plane in polar coordinates: E = 1, F = 0, G = r^2. Gamma^1_22 = -r, Gamma^2_12 = 1/r, others 0.
	polar := func(r, th float64) (float64, float64, float64) { return 1, 0, r * r }
	r := 1.7
	g := Christoffel(polar, r, 0.4, 1e-4)
	want := [2][2][2]float64{{{0, 0}, {0, -r}}, {{0, 1 / r}, {1 / r, 0}}}
	for k := 0; k < 2; k++ {
		for i := 0; i < 2; i++ {
			for j := 0; j < 2; j++ {
				if !near(g[k][i][j], want[k][i][j], 1e-7) {
					t.Errorf("Gamma^%d_%d%d = %g, want %g", k+1, i+1, j+1, g[k][i][j], want[k][i][j])
				}
			}
		}
	}
}

func TestChristoffelPartials(t *testing.T) {
	// x_uu = Gamma^1_11 x_u + Gamma^2_11 x_v + e N, so x_uu - Gamma^1_11 x_u - Gamma^2_11 x_v is normal.
	x := Torus(2, 0.8)
	u, v, h := 0.3, 1.1, 1e-4
	g := Christoffel(Induced(x, 1e-5), u, v, 1e-3)
	xu, xv := Partials(x, u, v, h)
	xuu := x(u+h, v).Sub(x(u, v).Scale(2)).Add(x(u-h, v)).Scale(1 / (h * h))
	r := xuu.Sub(xu.Scale(g[0][0][0])).Sub(xv.Scale(g[1][0][0]))
	if math.Abs(r.Dot(xu)) > 1e-4 || math.Abs(r.Dot(xv)) > 1e-4 {
		t.Errorf("tangent part of the remainder: %g, %g", r.Dot(xu), r.Dot(xv))
	}
}

func TestBrioschiMetrics(t *testing.T) {
	// Metrics given by formulas: the half-plane (K = -1), polar coordinates (K = 0), the sphere (K = 1), and a
	// metric with F != 0, the graph of h = u v, with E = 1 + v^2, F = u v, G = 1 + u^2 and K = -1/(1+u^2+v^2)^2.
	cases := []struct {
		name string
		m    Metric
		want func(u, v float64) float64
	}{
		{"half-plane", func(u, v float64) (float64, float64, float64) { return 1 / (v * v), 0, 1 / (v * v) },
			func(u, v float64) float64 { return -1 }},
		{"polar", func(u, v float64) (float64, float64, float64) { return 1, 0, u * u },
			func(u, v float64) float64 { return 0 }},
		{"sphere", func(u, v float64) (float64, float64, float64) { return math.Cos(v) * math.Cos(v), 0, 1 },
			func(u, v float64) float64 { return 1 }},
		{"saddle", func(u, v float64) (float64, float64, float64) { return 1 + v*v, u * v, 1 + u*u },
			func(u, v float64) float64 { w := 1 + u*u + v*v; return -1 / (w * w) }},
	}
	for _, c := range cases {
		for _, p := range [][2]float64{{0.6, 0.8}, {1.2, 0.5}, {-0.4, 1.3}} {
			if got, want := BrioschiK(c.m, p[0], p[1], 1e-3), c.want(p[0], p[1]); !near(got, want, 1e-4) {
				t.Errorf("%s at %v: K = %g, want %g", c.name, p, got, want)
			}
		}
	}
}

func TestBrioschiAgainstShape(t *testing.T) {
	// K from E, F, G alone agrees with K = det of the shape operator on five surfaces.
	patches := []struct {
		name string
		x    Patch
	}{
		{"sphere", Sphere}, {"torus", Torus(2, 0.8)}, {"catenoid", Catenoid}, {"helicoid", Helicoid},
		{"ellipsoid", Ellipsoid(3, 2, 1)},
	}
	for _, c := range patches {
		for _, p := range [][2]float64{{0.3, 0.5}, {1.1, -0.7}, {2.5, 1.0}} {
			want, _ := Curvatures(c.x, p[0], p[1], 1e-4)
			got := BrioschiK(Induced(c.x, 1e-5), p[0], p[1], 1e-3)
			if !near(got, want, 1e-4*(1+math.Abs(want))) {
				t.Errorf("%s at %v: Brioschi K = %g, shape operator K = %g", c.name, p, got, want)
			}
		}
	}
}

func TestBrioschiStep(t *testing.T) {
	// For the torus metric in closed form, the error falls like h^2 until rounding takes over.
	a, r := 2.0, 0.8
	m := func(u, v float64) (float64, float64, float64) { c := a + r*math.Cos(v); return c * c, 0, r * r }
	u, v := 0.3, 2.0
	want := math.Cos(v) / (r * (a + r*math.Cos(v)))
	for _, h := range []float64{1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6} {
		t.Logf("h = %.0e: error %.2e", h, math.Abs(BrioschiK(m, u, v, h)-want))
	}
	if e := math.Abs(BrioschiK(m, u, v, 1e-3) - want); e > 1e-6 {
		t.Errorf("h = 1e-3: error %g", e)
	}
}
