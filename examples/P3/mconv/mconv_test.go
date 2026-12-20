package mconv

import (
	"math"
	"math/rand/v2"
	"testing"
)

func newRNG(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Fatalf("%s: got %.8g, want %.8g within %g", what, got, want, tol)
	}
}

// Section 11.1: the exact law of the urn, against the simulation.
func TestPolya(t *testing.T) {
	for k := 0; k <= 20; k++ {
		near(t, "uniform start", BetaBinomial(1, 1, 20, k), 1.0/21, 1e-12)
	}
	for _, rb := range [][2]int{{1, 2}, {2, 3}, {3, 1}} {
		s := 0.0
		for k := 0; k <= 50; k++ {
			s += BetaBinomial(rb[0], rb[1], 50, k)
		}
		near(t, "total", s, 1, 1e-10)
	}
	near(t, "beta cdf", BetaCDF(0.3, 1, 2), 1-0.7*0.7, 1e-12)
	near(t, "beta cdf 2", BetaCDF(0.5, 2, 3), 11.0/16, 1e-12)
	xs := PolyaLimits(newRNG(2), 1, 1, 1000, 100_000)
	if d := KSBeta(xs, 1, 1); d > 0.01 {
		t.Fatalf("KS uniform %g", d)
	}
	ys := PolyaLimits(newRNG(3), 1, 2, 1000, 100_000)
	if d := KSBeta(ys, 1, 2); d > 0.01 {
		t.Fatalf("KS beta(1,2) %g", d)
	}
}

// Section 11.2: counts of upcrossings and Doob's bound.
func TestUpcrossings(t *testing.T) {
	cases := []struct {
		x    []float64
		want int
	}{
		{[]float64{0, 1, 2, 1, 0, 2}, 2},
		{[]float64{3, 0, 1, 0, 1}, 0},
		{[]float64{0, 2, 0, 2, 0, 2}, 3},
		{[]float64{1, 0.5, 3, -1, 1.9}, 1},
	}
	for _, c := range cases {
		if got := Upcrossings(c.x, 0.5, 2); got != c.want {
			t.Fatalf("Upcrossings(%v) = %d, want %d", c.x, got, c.want)
		}
	}
	m, bound := WalkUpcrossings(newRNG(4), 100, 0, 2, 200_000)
	// For a = 0 and even n the bound is an equality, so allow the noise of
	// the sample mean.
	if m > bound+0.02 {
		t.Fatalf("mean %g above bound %g", m, bound)
	}
	near(t, "bound", bound, 7.9589/4, 1e-4)
}

// Section 11.3: the stopped walk, and the branching martingale.
func TestStoppedAndBranching(t *testing.T) {
	stopped, mean, _ := StoppedWalk(newRNG(5), 100, 400_000)
	near(t, "stopped", stopped, 1-ZeroProb(100), 0.002)
	near(t, "mean", mean, 0, 0.05)
	m, v, dead := Branching(newRNG(6), 30, 20_000)
	near(t, "W mean", m, 1, 0.05)
	near(t, "W variance", v, 0.6875*(1-math.Pow(1.25, -30))/(1.25*0.25), 0.2)
	near(t, "extinct", dead, ExtinctBy(30), 0.01)
	near(t, "q", ExtinctBy(200), 0.5, 1e-9)
}

// Sections 11.5 and 11.6: dyadic means and the urn event.
func TestDyadicAndUrn(t *testing.T) {
	F := func(x float64) float64 { return x * x * x / 3 }
	near(t, "dyadic", DyadicMean(F, 1, 0.7), (1-0.125)/3/0.5, 1e-12)
	near(t, "urn symmetric", UrnAbove(3, 3), 0.5, 1e-12)
	near(t, "urn 1 1", UrnAbove(1, 1), 0.5, 1e-12)
	near(t, "urn 2 1", UrnAbove(2, 1), 0.75, 1e-12)
}

// Section 11.8: the likelihood ratio of N(a_k, 1) to N(0, 1).
func TestLikelihood(t *testing.T) {
	inv := func(k int) float64 { return 1 / float64(k) }
	mL, mS, mlog, vlog := Likelihood(newRNG(7), inv, 1000, 100_000)
	h2 := 0.0
	for k := 1; k <= 1000; k++ {
		h2 += 1 / float64(k*k)
	}
	near(t, "mean L", mL, 1, 0.03)
	near(t, "mean sqrt L", mS, math.Exp(-h2/8), 0.01)
	near(t, "mean log", mlog, -h2/2, 0.02)
	near(t, "var log", vlog, h2, 0.03)
}

func TestPrint(t *testing.T) {
	rng := newRNG(1)
	for run := 1; run <= 5; run++ {
		m := PolyaPath(rng, 1, 1, 100_000)
		t.Logf("seed 1 run %d: M_10 %.4f M_100 %.4f M_1000 %.4f M_10^4 %.4f M_10^5 %.4f", run, m[10], m[100], m[1000], m[10_000], m[100_000])
	}
	for seed := uint64(1); seed <= 5; seed++ {
		t.Logf("seed %d KS uniform n=1000 %.5f n=10 %.5f", seed,
			KSBeta(PolyaLimits(newRNG(seed), 1, 1, 1000, 100_000), 1, 1),
			KSBeta(PolyaLimits(newRNG(seed), 1, 1, 10, 100_000), 1, 1))
	}
	t.Logf("seed 3 r=1 b=2 against uniform %.5f", KSBeta(PolyaLimits(newRNG(3), 1, 2, 1000, 100_000), 1, 1))
	xs := PolyaLimits(newRNG(2), 1, 1, 1000, 100_000)
	t.Logf("seed 2 KS uniform %.5f", KSBeta(xs, 1, 1))
	ys := PolyaLimits(newRNG(3), 1, 2, 1000, 100_000)
	t.Logf("seed 3 KS beta(1,2) %.5f", KSBeta(ys, 1, 2))
	for _, ab := range [][2]float64{{0, 2}, {-2, 2}, {0, 1}} {
		m, bound := WalkUpcrossings(newRNG(4), 100, ab[0], ab[1], 200_000)
		t.Logf("seed 4 upcrossings [%g,%g] n=100: mean %.4f bound %.4f", ab[0], ab[1], m, bound)
	}
	for _, n := range []int{100, 10_000} {
		stopped, mean, alive := StoppedWalk(newRNG(5), n, 100_000)
		t.Logf("seed 5 stopped walk n=%d: stopped %.4f exact %.4f mean %.4f alive mean %.2f exact %.2f",
			n, stopped, 1-ZeroProb(n), mean, alive, -(1-ZeroProb(n))/ZeroProb(n))
	}
	m, v, dead := Branching(newRNG(6), 30, 20_000)
	t.Logf("seed 6 branching n=30: W mean %.4f var %.4f exact %.4f extinct %.4f exact %.4f",
		m, v, 0.6875*(1-math.Pow(1.25, -30))/(1.25*0.25), dead, ExtinctBy(30))
	F := func(x float64) float64 { return x * x * x / 3 }
	for _, n := range []int{0, 1, 2, 4, 8} {
		t.Logf("dyadic U^2 at u=0.7 n=%d: %.6f", n, DyadicMean(F, n, 0.7))
	}
	for _, rb := range [][2]int{{1, 1}, {2, 1}, {5, 3}, {30, 22}, {300, 250}} {
		t.Logf("urn %v: P(M_inf > 1/2) = %.5f", rb, UrnAbove(rb[0], rb[1]))
	}
	inv := func(k int) float64 { return 1 / float64(k) }
	half := func(k int) float64 { return 0.5 }
	for _, n := range []int{100, 1000} {
		mL, mS, mlog, vlog := Likelihood(newRNG(7), inv, n, 100_000)
		t.Logf("seed 7 a_k=1/k n=%d: E L %.4f E sqrt L %.4f E log L %.4f Var log L %.4f", n, mL, mS, mlog, vlog)
		mL, mS, mlog, vlog = Likelihood(newRNG(8), half, n, 100_000)
		t.Logf("seed 8 a_k=1/2 n=%d: E L %.4g E sqrt L %.4g E log L %.4f Var log L %.4f exact sqrt %.4g", n, mL, mS, mlog, vlog, math.Exp(-float64(n)/32))
	}
}
