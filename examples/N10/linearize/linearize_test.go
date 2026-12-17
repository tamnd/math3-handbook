package linearize

import (
	"math"
	"testing"
)

func near(a, b, tol float64) bool { return math.Abs(a-b) <= tol }

// f(x, y) = (x/2, 2y + x^2) is conjugate to its linear part by
// h(x, y) = (x, y + 4x^2/7).
func TestUnstableParabola(t *testing.T) {
	m := Saddle{Ls: 0.5, Lu: 2, F: func(z Vec) Vec { return Vec{0, z[0] * z[0]} }}
	for _, z := range []Vec{{0.3, -0.2}, {1, 1}, {-0.7, 0.05}} {
		h := m.Conjugacy(z, 60)
		if !near(h[0], z[0], 1e-15) || !near(h[1], z[1]+4*z[0]*z[0]/7, 1e-12) {
			t.Errorf("h(%v) = %v", z, h)
		}
	}
}

// f(x, y) = (x/2 + y^2, 2y) is conjugate to its linear part by
// h(x, y) = (x - 2y^2/7, y).
func TestStableParabola(t *testing.T) {
	m := Saddle{Ls: 0.5, Lu: 2, F: func(z Vec) Vec { return Vec{z[1] * z[1], 0} }}
	for _, z := range []Vec{{0.3, -0.2}, {1, 1}, {-0.7, 0.5}} {
		h := m.Conjugacy(z, 60)
		if !near(h[0], z[0]-2*z[1]*z[1]/7, 1e-12) || !near(h[1], z[1], 1e-15) {
			t.Errorf("h(%v) = %v", z, h)
		}
	}
}

// A bounded perturbation with a small Lipschitz constant: the residual of
// h∘f = A∘h is at the level of the truncation, and h fixes the origin.
func TestBoundedResidual(t *testing.T) {
	m := Saddle{Ls: 0.5, Lu: 3, F: func(z Vec) Vec {
		r := math.Hypot(z[0], z[1])
		b := Bump(r)
		return Vec{0.2 * b * z[1] * z[1], 0.2 * b * z[0] * z[0]}
	}}
	if err := m.Check(); err != nil {
		t.Fatal(err)
	}
	h0 := m.Conjugacy(Vec{0, 0}, 60)
	if h0[0] != 0 || h0[1] != 0 {
		t.Errorf("h(0) = %v", h0)
	}
	worst := 0.0
	for i := -10; i <= 10; i++ {
		for j := -10; j <= 10; j++ {
			z := Vec{0.15 * float64(i), 0.15 * float64(j)}
			worst = math.Max(worst, m.Residual(z, 60))
		}
	}
	if worst > 1e-12 {
		t.Errorf("largest residual %g", worst)
	}
}

func TestInverse(t *testing.T) {
	m := Saddle{Ls: 0.5, Lu: 2, F: func(z Vec) Vec { return Vec{0.1 * math.Sin(z[1]), 0.1 * math.Sin(z[0])} }}
	z := Vec{0.4, -1.3}
	w := m.Map(m.Inverse(z))
	if !near(w[0], z[0], 1e-14) || !near(w[1], z[1], 1e-14) {
		t.Errorf("f(f^-1(z)) = %v", w)
	}
}

// Koenigs' function of f(x) = x/2 + x^2 is x + 4x^2 + O(x^3), and it
// satisfies phi(f(x)) = phi(x)/2.
func TestKoenigs(t *testing.T) {
	f := func(x float64) float64 { return x/2 + x*x }
	phi := func(x float64) float64 { return Koenigs(f, 0.5, x, 60) }
	for _, x := range []float64{0.01, 0.1, 0.2} {
		if r := math.Abs(phi(f(x)) - phi(x)/2); r > 1e-12 {
			t.Errorf("x = %g: residual %g", x, r)
		}
	}
	x := 1e-3
	if c := (phi(x) - x) / (x * x); !near(c, 4, 0.05) {
		t.Errorf("second coefficient %g, want 4", c)
	}
}

func TestHyperbolic(t *testing.T) {
	cases := []struct {
		a, b, c, d float64
		want       bool
	}{
		{2, 0, 0, 0.5, true},
		{0, -1, 1, 0, false}, // rotation by a right angle
		{1, 1, 0, 1, false},  // shear
		{2, 1, 1, 1, true},   // cat map
		{0.6, -0.8, 0.8, 0.6, false},
	}
	for _, k := range cases {
		if got := Hyperbolic(k.a, k.b, k.c, k.d, 1e-12); got != k.want {
			t.Errorf("%v: got %v", k, got)
		}
	}
}
