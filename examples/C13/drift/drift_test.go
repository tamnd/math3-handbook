package drift

import (
	"math"
	"testing"
)

func TestAR1Drift(t *testing.T) {
	for _, rho := range []float64{0.3, 0.5, 0.9} {
		g, K := AR1Drift(rho)
		if math.Abs(g-rho*rho) > 1e-15 || math.Abs(K-2*(1-rho*rho)) > 1e-15 {
			t.Fatalf("rho %g: gamma %g K %g", rho, g, K)
		}
		v := func(x float64) float64 { return 1 + x*x }
		for _, x := range []float64{-3, 0, 0.7, 5} {
			pv := AR1PV(v, rho, x)
			if math.Abs(pv-(g*v(x)+K)) > 1e-9 {
				t.Fatalf("rho %g x %g: PV %g, gamma V + K %g", rho, x, pv, g*v(x)+K)
			}
		}
	}
}

func TestHarrisHand(t *testing.T) {
	// AR(1) with rho = 0.5 at R = 8: gamma = 1/4, K = 3/2, c = sqrt 7, eps = 2 Phi(-0.5 sqrt 7 / sqrt 0.75).
	h := HarrisConstants(0.25, 1.5, 8, 0.2, 0.1)
	if math.Abs(h.Beta-0.1/1.5) > 1e-15 || math.Abs(h.Gamma0-(0.25+3.0/8)) > 1e-15 {
		t.Fatalf("beta %g gamma0 %g", h.Beta, h.Gamma0)
	}
	want := math.Max(0.9, (2+h.Beta*h.Gamma0*8)/(2+h.Beta*8))
	if math.Abs(h.Alpha-want) > 1e-15 {
		t.Fatalf("alpha %g want %g", h.Alpha, want)
	}
	b := AR1Harris(0.5, 8)
	eps := 2 * 0.5 * math.Erfc(0.5*math.Sqrt(7)/math.Sqrt(0.75)/math.Sqrt2)
	if math.Abs(b.Eps-eps) > 1e-12 || b.Alpha >= 1 || b.Alpha <= 0.5 {
		t.Fatalf("eps %g want %g alpha %g", b.Eps, eps, b.Alpha)
	}
	// At the balanced eps0 the two terms agree.
	if math.Abs((1-b.Eps+b.Eps0)-(2+b.Beta*b.Gamma0*8)/(2+b.Beta*8)) > 1e-12 {
		t.Fatal("eps0 is not balanced")
	}
}

func TestRWMRate(t *testing.T) {
	a, b := 1.0, 1.0
	if math.Abs(RWMRate(0, a, b)-1) > 1e-12 || math.Abs(RWMRate(a, a, b)-1) > 1e-12 {
		t.Fatal("r(0) and r(a) must be 1")
	}
	// closed form at s = a/2: 1 + (1/2)(4(1 - e^{-1/2}) - 2 + e^{-1})
	want := 1 + 0.5*(4*(1-math.Exp(-0.5))-2+math.Exp(-1))
	if math.Abs(RWMRate(0.5, a, b)-want) > 1e-10 {
		t.Fatalf("r(1/2) %g want %g", RWMRate(0.5, a, b), want)
	}
	// the true ratio is below the bound r(s) for x >= x0 + b = 2
	for _, x := range []float64{2, 3, 6} {
		if RWMDriftRatio(GaussLog, 0.5, 1, x) > want+1e-9 {
			t.Fatalf("x %g: PV/V above r(s)", x)
		}
	}
	if math.Abs(RWMDriftRatio(GaussLog, 0.5, 1, 40)-RWMDriftLimit(0.5, 1)) > 1e-3 {
		t.Fatal("limit of PV/V")
	}
}

func TestAR1AsymVar(t *testing.T) {
	// sigma^2 = (1 + rho)/(1 - rho) = 19 at rho = 0.9; batch means over 10 seeds of 10^6 steps.
	var v []float64
	for s := uint64(0); s < 10; s++ {
		x := AR1Path(0.9, 1000000, Seeded(2026, 810+s))
		v = append(v, BatchVar(x, 1000))
	}
	m, se := MeanSE(v)
	if math.Abs(m-19) > 4*se+0.2 {
		t.Fatalf("batch means %g (se %g), want 19", m, se)
	}
}

func TestGeometricTV(t *testing.T) {
	r := Seeded(2026, 81)
	tv := BinnedTV(GaussLog, GaussCDF, 3, 1, 10000, 60, 20, r)
	// from x0 = 3 the estimate falls by a factor at least 2 from n = 10 to n = 20, and again from n = 20 to
	// n = 30, and it is at the floor level by n = 60
	if !(tv[20] < tv[10]/2 && tv[30] < tv[20]/2 && tv[10] < tv[0] && tv[60] < 0.04) {
		t.Fatalf("tv %g %g %g %g %g", tv[0], tv[10], tv[20], tv[30], tv[60])
	}
	cs := BinnedTV(CauchyLog, CauchyCDF, 3, 1, 10000, 60, 20, Seeded(2026, 82))
	if cs[60] < 3*tv[60] {
		t.Fatalf("Cauchy %g normal %g at n = 60", cs[60], tv[60])
	}
}

func TestPoissonGridAR1Like(t *testing.T) {
	g := NewGrid(GaussLog, 7, 0.02, 1)
	f := make([]float64, len(g.X))
	copy(f, g.X)
	u, _, s2 := g.Poisson(f, 1e-12, 200000)
	pu := g.Apply(u)
	m := g.Mean(f)
	for i := range u {
		if math.Abs(u[i]-pu[i]-(f[i]-m)) > 1e-8 {
			t.Fatalf("Poisson equation fails at %d", i)
		}
	}
	if s2 <= 1 {
		t.Fatalf("sigma2 %g must exceed Var f = 1", s2)
	}
}

func TestTwoState(t *testing.T) {
	g0, g1, s2 := TwoState(0.2, 0.3)
	// g - Pg = f - pi(f)
	m := 0.2 / 0.5
	if math.Abs(g0-(0.8*g0+0.2*g1)-(0-m)) > 1e-12 || math.Abs(g1-(0.3*g0+0.7*g1)-(1-m)) > 1e-12 {
		t.Fatal("two-state Poisson")
	}
	pi0, pi1 := 0.6, 0.4
	pg0, pg1 := 0.8*g0+0.2*g1, 0.3*g0+0.7*g1
	if math.Abs(pi0*(g0*g0-pg0*pg0)+pi1*(g1*g1-pg1*pg1)-s2) > 1e-12 {
		t.Fatal("two-state sigma2")
	}
}

func TestWalk(t *testing.T) {
	w := Walk{0.3}
	z, l, b := w.Drift()
	// PV <= lambda V + b 1_0, with equality
	if math.Abs(0.3*z+0.7/z-l) > 1e-12 || math.Abs(0.7+0.3*z-(l+b)) > 1e-12 {
		t.Fatal("walk drift")
	}
	p := w.Proof()
	if p.R*math.Pow(l, float64(p.K)) > 0.5 || p.R*math.Pow(l, float64(p.K-1)) <= 0.5 || p.Theta <= 0 || p.H.Alpha >= 1 {
		t.Fatalf("walk proof %+v", p)
	}
}

func TestAR1BatchVarMean(t *testing.T) {
	// V_m against the direct sum, the two values of Section 8.9, and a simulation at b = 10.
	for _, m := range []int{1, 2, 10, 30} {
		d := 1.0
		for k := 1; k < m; k++ {
			d += 2 * (1 - float64(k)/float64(m)) * math.Pow(0.9, float64(k))
		}
		if math.Abs(AR1BlockVar(0.9, m)-d) > 1e-12 {
			t.Fatalf("V_%d = %g, direct sum %g", m, AR1BlockVar(0.9, m), d)
		}
	}
	e10, e30 := AR1BatchVarMean(0.9, 1000000, 10), AR1BatchVarMean(0.9, 1000000, 30)
	if math.Abs(e10-7.28) > 0.005 || math.Abs(e30-13.25) > 0.005 {
		t.Fatalf("exact means %g and %g, want 7.28 and 13.25", e10, e30)
	}
	if math.Abs(19-180*(1-math.Pow(0.9, 30))/30-e30) > 0.001 || math.Abs(180*math.Pow(0.9, 30)/30-0.25) > 0.005 {
		t.Fatal("omitted term at b = 30")
	}
	var v []float64
	for s := uint64(0); s < 10; s++ {
		v = append(v, BatchVar(AR1Path(0.9, 100000, Seeded(2026, 840+s)), 10))
	}
	m, se := MeanSE(v)
	if want := AR1BatchVarMean(0.9, 100000, 10); math.Abs(m-want) > 4*se+0.01 {
		t.Fatalf("batch means at b = 10: %g (se %g), exact mean %g", m, se, want)
	}
}
