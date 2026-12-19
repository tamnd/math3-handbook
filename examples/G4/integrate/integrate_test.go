package integrate

import (
	"math"
	"math/rand"
	"testing"
)

const tol = 1e-10

func near(t *testing.T, name string, got, want, eps float64) {
	t.Helper()
	if math.Abs(got-want) > eps*math.Max(1, math.Abs(want)) {
		t.Errorf("%s = %.15g, want %.15g", name, got, want)
	}
}

func TestGaussLegendre(t *testing.T) {
	x, w := GaussLegendre(10)
	for k := 0; k <= 19; k++ {
		s := 0.0
		for i := range x {
			s += w[i] * math.Pow(x[i], float64(k))
		}
		want := 0.0
		if k%2 == 0 {
			want = 2 / float64(k+1)
		}
		near(t, "moment", s, want, 1e-14)
	}
	near(t, "circle x dy", Quad1(func(s float64) float64 { return math.Cos(s) * math.Cos(s) }, 0, 2*math.Pi, 8, 12), math.Pi, tol)
}

func TestStereoSigns(t *testing.T) {
	if StereoSign(1) != -1 || StereoSign(-1) != 1 {
		t.Fatalf("signs %v %v", StereoSign(1), StereoSign(-1))
	}
	// The area form in the north chart is -4/(1+u^2+v^2)^2 du^dv (eq:dfm-area-form-stereo).
	u, v := 0.3, -0.7
	p, pu, pv := Stereo(1, u, v)
	D := 1 + u*u + v*v
	near(t, "north area density", Cross(pu, pv).Dot(p), -4/(D*D), 1e-14)
}

func TestPartition(t *testing.T) {
	for _, z := range []float64{-1, -0.6, -0.2, 0, 0.3, 0.7, 1} {
		r := RhoSouth(Vec{0, 0, z})
		if r < 0 || r > 1 {
			t.Fatalf("rho out of range at %v", z)
		}
		if z <= -0.5 && r != 0 || z >= 0.5 && r != 1 {
			t.Fatalf("rho support wrong at %v: %v", z, r)
		}
	}
	// The support of 1 - rho_S, near the south pole side, has z <= 1/2, which is u^2 + v^2 <= 3 in the north chart.
	p, _, _ := Stereo(1, math.Sqrt(3), 0)
	near(t, "edge of support", p[2], 0.5, 1e-15)
}

func TestSphereArea(t *testing.T) {
	tot, n, s := SphereIntegral(func(p Vec) Vec { return p }, 24, 16)
	near(t, "area of S^2", tot, 4*math.Pi, tol)
	if n <= 0 || s <= 0 {
		t.Errorf("parts %v %v should be positive", n, s)
	}
	// The part of rho_N is the area of the region weighted by rho_N; by symmetry the two parts are equal.
	near(t, "symmetric parts", n, 2*math.Pi, tol)
}

func TestSphereExact(t *testing.T) {
	r := rand.New(rand.NewSource(9))
	for k := 0; k < 3; k++ {
		G := RandomField(r, 3)
		tot, _, _ := SphereIntegral(G.Curl().Field(), 24, 16)
		near(t, "integral of exact form", tot, 0, tol)
	}
	// The flux of F = (x^3, 0, 0) is the integral of 3x^2 over the ball, 4 pi / 5.
	tot, _, _ := SphereIntegral(func(p Vec) Vec { return Vec{p[0] * p[0] * p[0], 0, 0} }, 24, 16)
	near(t, "flux of x^3", tot, 4*math.Pi/5, tol)
}

func TestTorus(t *testing.T) {
	R, r := 2.0, 0.75
	near(t, "torus area", TorusArea(R, r, 4, 16), 4*math.Pi*math.Pi*R*r, tol)
	near(t, "torus volume", TorusFlux(func(p Vec) Vec { return p.Scale(1.0 / 3) }, R, r, 4, 16), 2*math.Pi*math.Pi*R*r*r, tol)
	near(t, "angle form", Quad2(func(u, v float64) float64 { return 1 }, 0, 2*math.Pi, 0, 2*math.Pi, 1, 2), 4*math.Pi*math.Pi, tol)
}

func TestStokesExamples(t *testing.T) {
	F := PolyField{Poly3{{0, 1, 0}: -1}, Poly3{{1, 0, 0}: 1}, Poly3{}}
	l, r := HemisphereStokes(F, 8, 12)
	near(t, "hemisphere lhs", l, 2*math.Pi, tol)
	near(t, "hemisphere rhs", r, 2*math.Pi, tol)
}

func TestStokesRandom(t *testing.T) {
	rr := rand.New(rand.NewSource(1))
	for k := 0; k < 3; k++ {
		F := RandomField(rr, 4)
		l, r := HemisphereStokes(F, 8, 12)
		near(t, "hemisphere", l, r, tol)
		l, r = CylinderStokes(F, 1.5, 8, 12)
		near(t, "cylinder", l, r, tol)
		l, r = SolidTorusStokes(F, 2, 0.75, 3, 10)
		near(t, "solid torus", l, r, 1e-9)
		l, r = PuncturedTorusStokes(F, 2, 0.75, 1, 8, 12)
		near(t, "punctured torus", l, r, 1e-9)
	}
}

func TestCapDivergence(t *testing.T) {
	for _, c := range []float64{-0.5, 0, 0.5} {
		l, r := CapDivergence(c, 8, 12)
		want := -2 * math.Pi * (1 - c*c)
		near(t, "cap divergence", l, want, 1e-8)
		near(t, "cap flux", r, want, 1e-12)
	}
}

func TestSO3(t *testing.T) {
	w := Vec{0.4, -1.1, 0.9}
	th := w.Norm()
	near(t, "SO(3) density", SO3Density(w), 2*math.Sqrt2*2*(1-math.Cos(th))/(th*th), 1e-8)
	near(t, "SO(3) volume", SO3Volume(2, 10), 16*math.Sqrt2*math.Pi*math.Pi, 1e-8)
}
