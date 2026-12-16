package minimal

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G3/surface"
)

// worstH returns the largest |H| of x on a grid of the square [-r, r]^2.
func worstH(x surface.Patch, r float64) float64 {
	worst := 0.0
	for i := -4; i <= 4; i++ {
		for j := -4; j <= 4; j++ {
			worst = math.Max(worst, math.Abs(MeanCurvature(x, r*float64(i)/4, r*float64(j)/4, 1e-4)))
		}
	}
	return worst
}

func TestEnneper(t *testing.T) {
	x := Patch(Weierstrass(Poly{1}, Poly{0, 1}), 0)
	for _, p := range [][2]float64{{0.3, -0.7}, {1.1, 0.4}, {-0.5, 1.3}} {
		u, v := p[0], p[1]
		y := surface.Enneper(u, -v).Scale(0.5)
		if d := x(u, v).Sub(y).Norm(); d > 1e-12 {
			t.Errorf("Enneper at (%v, %v): distance %v", u, v, d)
		}
	}
	if w := worstH(x, 1.5); w > 1e-5 {
		t.Errorf("Enneper: |H| up to %v", w)
	}
}

func TestAssociateFamily(t *testing.T) {
	f, g := Poly{1, 0, 1}, Poly{0, 0, 1}
	phi := Weierstrass(f, g)
	for _, s := range []float64{0, 0.4, math.Pi / 2, 2} {
		x := Patch(phi, s)
		w := worstH(x, 0.8)
		t.Logf("t = %.2f: largest |H| = %.1e", s, w)
		if w > 1e-5 {
			t.Errorf("t = %v: |H| up to %v", s, w)
		}
		// E = G = |f|^2 (1 + |g|^2)^2 / 4 and F = 0 for every member of the family.
		u, v := 0.6, -0.3
		z := complex(u, v)
		fz, gz := f.Eval(z), g.Eval(z)
		af, ag := real(fz)*real(fz)+imag(fz)*imag(fz), real(gz)*real(gz)+imag(gz)*imag(gz)
		want := af * (1 + ag) * (1 + ag) / 4
		e, ff, gg := surface.FirstForm(x, u, v, 1e-5)
		if math.Abs(e-want) > 1e-7 || math.Abs(gg-want) > 1e-7 || math.Abs(ff) > 1e-7 {
			t.Errorf("t = %v: E, F, G = %v, %v, %v, want %v, 0, %v", s, e, ff, gg, want, want)
		}
	}
}

// scherk is Scherk's surface z = log(cos y / cos x).
func scherk(x, y float64) float64 { return math.Log(math.Cos(y) / math.Cos(x)) }

// relaxScherk relaxes on [-r, r]^2 with n steps from the boundary values of Scherk's surface and returns the
// largest error at the grid points and the changes of the sweeps.
func relaxScherk(n, sweeps int, r float64) (float64, []float64) {
	d := 2 * r / float64(n)
	h := make([][]float64, n+1)
	for i := range h {
		h[i] = make([]float64, n+1)
		for j := range h[i] {
			if i == 0 || j == 0 || i == n || j == n {
				h[i][j] = scherk(-r+float64(i)*d, -r+float64(j)*d)
			}
		}
	}
	ch := Relax(h, d, sweeps)
	worst := 0.0
	for i := range h {
		for j := range h[i] {
			worst = math.Max(worst, math.Abs(h[i][j]-scherk(-r+float64(i)*d, -r+float64(j)*d)))
		}
	}
	return worst, ch
}

func TestRelaxScherk(t *testing.T) {
	e16, ch := relaxScherk(16, 2000, 1.2)
	e32, _ := relaxScherk(32, 8000, 1.2)
	t.Logf("error with 16 steps %.2e, with 32 steps %.2e, ratio %.2f, last change %.1e", e16, e32, e16/e32, ch[len(ch)-1])
	if e16 > 0.02 || e32 > e16/3 {
		t.Errorf("errors %v and %v", e16, e32)
	}
	if ch[len(ch)-1] > 1e-12 {
		t.Errorf("not converged: last change %v", ch[len(ch)-1])
	}
}

func TestCatenoid(t *testing.T) {
	ts, cs := Critical()
	t.Logf("t* = %.6f, c* = %.6f", ts, cs)
	if math.Abs(ts*math.Tanh(ts)-1) > 1e-12 || math.Abs(cs-0.662743) > 1e-6 {
		t.Errorf("critical values %v %v", ts, cs)
	}
	a1, a2, ok := Catenoids(0.5)
	if !ok || a1 <= a2 {
		t.Fatalf("catenoids %v %v %v", a1, a2, ok)
	}
	for _, a := range []float64{a1, a2} {
		if math.Abs(a*math.Cosh(0.5/a)-1) > 1e-12 {
			t.Errorf("ring missed by a = %v", a)
		}
		x := func(u, v float64) Vec {
			return Vec{a * math.Cosh(v/a) * math.Cos(u), a * math.Cosh(v/a) * math.Sin(u), v}
		}
		if w := worstH(x, 0.5); w > 1e-5 {
			t.Errorf("a = %v: |H| up to %v", a, w)
		}
	}
	A1, A2 := CatenoidArea(a1, 0.5), CatenoidArea(a2, 0.5)
	t.Logf("c = 0.5: a = %.6f and %.6f, areas %.6f and %.6f, two discs %.6f", a1, a2, A1, A2, 2*math.Pi)
	if !(A1 < A2 && A1 < 2*math.Pi) {
		t.Errorf("areas %v %v", A1, A2)
	}
	if _, _, ok := Catenoids(0.7); ok {
		t.Errorf("a catenoid for c = 0.7 > c*")
	}
}
