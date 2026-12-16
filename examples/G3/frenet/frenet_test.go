package frenet

import (
	"math"
	"testing"
)

func near(a, b, tol float64) bool { return math.Abs(a-b) <= tol }

// The helix (r cos t, r sin t, c t) has kappa = r/(r^2+c^2) and tau = c/(r^2+c^2) at every t.
func TestHelixExact(t *testing.T) {
	r, c := 2.0, 0.5
	w2 := r*r + c*c
	for _, s := range []float64{0, 0.7, 2, 5} {
		d1 := Vec{-r * math.Sin(s), r * math.Cos(s), c}
		d2 := Vec{-r * math.Cos(s), -r * math.Sin(s), 0}
		d3 := Vec{r * math.Sin(s), -r * math.Cos(s), 0}
		f, ok := FrameOf(d1, d2, d3, 1e-12)
		if !ok || !near(f.Kappa, r/w2, 1e-12) || !near(f.Tau, c/w2, 1e-12) {
			t.Fatalf("helix at %v: %+v", s, f)
		}
		if !near(f.T.Cross(f.N).Sub(f.B).Norm(), 0, 1e-12) {
			t.Fatalf("B is not T x N at %v", s)
		}
	}
}

// The twisted cubic has kappa = 2 and tau = 3 at t = 0, and Viviani's curve has kappa = 1/2 and tau = 3/8 there.
func TestCubicAndViviani(t *testing.T) {
	cubic := func(s float64) Vec { return Vec{s, s * s, s * s * s} }
	viviani := func(s float64) Vec { return Vec{1 + math.Cos(s), math.Sin(s), 2 * math.Sin(s/2)} }
	cases := []struct {
		name     string
		g        func(float64) Vec
		at       float64
		kap, tau float64
	}{
		{"cubic", cubic, 0, 2, 3},
		{"cubic", cubic, 1, 2 * math.Sqrt(19) / math.Pow(14, 1.5), 3.0 / 19},
		{"viviani", viviani, 0, 0.5, 0.375},
		{"viviani", viviani, math.Pi, math.Sqrt(10) / math.Pow(2, 1.5), 0},
	}
	for _, k := range cases {
		d1, d2, d3 := Derivatives(k.g, k.at, 1e-3)
		f, ok := FrameOf(d1, d2, d3, 1e-12)
		if !ok || !near(f.Kappa, k.kap, 1e-5) || !near(f.Tau, k.tau, 1e-5) {
			t.Fatalf("%s at %v: kappa %v tau %v, want %v %v", k.name, k.at, f.Kappa, f.Tau, k.kap, k.tau)
		}
	}
}

// A line has no frame.
func TestLine(t *testing.T) {
	if _, ok := FrameOf(Vec{1, 2, 3}, Vec{2, 4, 6}, Vec{}, 1e-12); ok {
		t.Fatal("a line got a frame")
	}
}

// Rebuilding with constant kappa and tau gives the helix with r = kappa/(kappa^2+tau^2) and c = tau/(kappa^2+tau^2),
// seen in its frame at s = 0. The error of the points falls like h^4.
func TestRebuildHelix(t *testing.T) {
	k, tau := 1.0, 0.5
	w := 1 / math.Sqrt(k*k+tau*tau)
	r, c := k*w*w, tau*w*w
	helix := func(s float64) Vec { return Vec{r * math.Cos(s/w), r * math.Sin(s/w), c * s / w} }
	t0 := Vec{0, r, c}.Scale(1 / w)
	n0 := Vec{-1, 0, 0}
	b0 := t0.Cross(n0)
	exact := func(s float64) Vec {
		d := helix(s).Sub(helix(0))
		return Vec{d.Dot(t0), d.Dot(n0), d.Dot(b0)}
	}
	one := func(float64) float64 { return k }
	half := func(float64) float64 { return tau }
	L := 20.0
	errAt := func(n int) float64 {
		worst := 0.0
		for i, x := range Rebuild(one, half, Standard(), L, n, false) {
			worst = math.Max(worst, x.P.Sub(exact(L*float64(i)/float64(n))).Norm())
		}
		return worst
	}
	e1, e2 := errAt(200), errAt(400)
	if e1 > 1e-4 || e1/e2 < 14 || e1/e2 > 18 {
		t.Fatalf("errors %v %v, ratio %v", e1, e2, e1/e2)
	}
}

// Without repair the frame drifts from orthonormal; with repair the drift stays at rounding level.
func TestDrift(t *testing.T) {
	kap := func(s float64) float64 { return 2 + math.Cos(s) }
	tau := func(s float64) float64 { return math.Sin(s) }
	raw := Rebuild(kap, tau, Standard(), 200, 2000, false)
	fixed := Rebuild(kap, tau, Standard(), 200, 2000, true)
	dr, df := Drift(raw[len(raw)-1]), Drift(fixed[len(fixed)-1])
	if dr < 1e-9 || df > 1e-13 {
		t.Fatalf("drift without repair %v, with repair %v", dr, df)
	}
	// The rebuilt curve has the given curvature: compare with FrameOf on the computed states.
	x := fixed[1000]
	s := 100.0
	f := rate(x, kap(s), tau(s))
	if !near(f.T.Norm(), kap(s), 1e-9) {
		t.Fatalf("curvature %v, want %v", f.T.Norm(), kap(s))
	}
}

// The curve (cosh t, sinh t, t) has s = sqrt(2) sinh t and kappa = tau = 1/(2 + s^2) (exr:scv-rebuild-compute).
// Rebuilt on [0, 5] from its point and frame at t = 0, the error at the end falls like h^4.
func TestRebuildCatenaryHelix(t *testing.T) {
	k := func(s float64) float64 { return 1 / (2 + s*s) }
	x0 := State{P: Vec{1, 0, 0}, T: Vec{0, 1 / math.Sqrt2, 1 / math.Sqrt2}, N: Vec{1, 0, 0}, B: Vec{0, 1 / math.Sqrt2, -1 / math.Sqrt2}}
	te := math.Asinh(5 / math.Sqrt2)
	exact := Vec{math.Cosh(te), math.Sinh(te), te}
	var errs []float64
	for _, n := range []int{25, 50, 100} {
		out := Rebuild(k, k, x0, 5, n, true)
		e := out[n].P.Sub(exact).Norm()
		errs = append(errs, e)
		t.Logf("n = %d: end %.6f %.6f %.6f, error %.2e", n, out[n].P[0], out[n].P[1], out[n].P[2], e)
	}
	t.Logf("exact %.6f %.6f %.6f", exact[0], exact[1], exact[2])
	for i := 1; i < len(errs); i++ {
		r := errs[i-1] / errs[i]
		t.Logf("ratio %.2f", r)
		if r < 12 || r > 20 {
			t.Fatalf("ratio %v is not near 16", r)
		}
	}
}
