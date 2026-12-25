package distrib

import (
	"math"
	"testing"
)

// intPsi is the integral of the bump on R, from the midpoint rule with
// 10^5 subintervals.
const intPsi = 0.44399381616808

func TestBump(t *testing.T) {
	if got := Bump(0); math.Abs(got-1/math.E) > 1e-15 {
		t.Errorf("psi(0) = %v, want 1/e", got)
	}
	if Bump(1) != 0 || Bump(-1.5) != 0 {
		t.Error("psi is not 0 outside (-1, 1)")
	}
	if Bump(0.3) != Bump(-0.3) {
		t.Error("psi is not even")
	}
}

func TestPairing(t *testing.T) {
	delta := Dist{Kind: Point, C: 1, A: 0}
	if got := Pair(delta, Bump, 1, 1); math.Abs(got-1/math.E) > 1e-15 {
		t.Errorf("<delta, psi> = %v, want 1/e", got)
	}
	one := Dist{Kind: Density, G: func(float64) float64 { return 1 }}
	got := Pair(one, Bump, 1, 2000)
	t.Logf("integral of psi = %.14f", got)
	if math.Abs(got-intPsi) > 1e-12 {
		t.Errorf("<1, psi> = %.15f, want %.14f", got, intPsi)
	}
	// <pv 1/x, x psi> = integral of psi
	xpsi := func(x float64) float64 { return x * Bump(x) }
	got = Pair(Dist{Kind: PV}, xpsi, 1, 1000)
	if math.Abs(got-intPsi) > 1e-12 {
		t.Errorf("<pv 1/x, x psi> = %.15f, want %.14f", got, intPsi)
	}
	// <pv 1/x, psi> = 0 since psi is even
	if got := Pair(Dist{Kind: PV}, Bump, 1, 1000); got != 0 {
		t.Errorf("<pv 1/x, psi> = %v, want 0", got)
	}
	// <H, psi'> = -psi(0) for the density H; the midpoint rule on [0, 1]
	// has the error h^2 (psi''(1) - psi''(0))/24, about 3e-8 for h = 0.001
	heaviside := Dist{Kind: Density, G: func(x float64) float64 {
		if x > 0 {
			return 1
		}
		return 0
	}}
	dpsi := func(x float64) float64 { return -2 * x / ((1 - x*x) * (1 - x*x)) * Bump(x) }
	if got := Pair(heaviside, dpsi, 1, 2000); math.Abs(got+1/math.E) > 1e-7 {
		t.Errorf("<H, psi'> = %v, want -1/e", got)
	}
}

func TestMollify(t *testing.T) {
	// a constant stays constant away from the ends of the grid
	const h, eps = 0.01, 0.1
	g := make([]float64, 201)
	for i := range g {
		g[i] = 3
	}
	s := Mollify(g, h, eps)
	for i := 10; i <= 190; i++ {
		if math.Abs(s[i]-3) > 1e-14 {
			t.Fatalf("s_%d = %v, want 3", i, s[i])
		}
	}
	// a step becomes smooth, increasing, and stays 0 and 1 away from the jump
	for i := range g {
		g[i] = 0
		if i >= 100 {
			g[i] = 1
		}
	}
	s = Mollify(g, h, eps)
	if s[89] != 0 || math.Abs(s[110]-1) > 1e-14 {
		t.Errorf("s_89 = %v, s_110 = %v", s[89], s[110])
	}
	for i := 90; i < 110; i++ {
		if s[i+1] < s[i] {
			t.Errorf("s decreases at %d", i)
		}
	}
	// the samples of sin are moved by about eps^2 times a constant
	for i := range g {
		g[i] = math.Sin(float64(i) * h)
	}
	s = Mollify(g, h, eps)
	worst := 0.0
	for i := 10; i <= 190; i++ {
		worst = math.Max(worst, math.Abs(s[i]-g[i]))
	}
	t.Logf("max |sin * rho - sin| for eps = %v: %.3e", eps, worst)
	if worst > eps*eps/10 {
		t.Errorf("mollified sin differs by %v", worst)
	}
}

func TestPoisson(t *testing.T) {
	// a radial bump with support in the unit disc
	f := func(x1, x2 float64) float64 { return Bump(math.Hypot(x1, x2)) }
	d16 := Poisson(f, 16)
	d32 := Poisson(f, 32)
	t.Logf("N = 16: max |u - v| = %.4e", d16)
	t.Logf("N = 32: max |u - v| = %.4e", d32)
	t.Logf("ratio %.2f", d16/d32)
	if d32 > 1e-3 {
		t.Errorf("N = 32: difference %v > 1e-3", d32)
	}
	if r := d16 / d32; r < 3 || r > 5 {
		t.Errorf("ratio %v is not near 4", r)
	}
}
