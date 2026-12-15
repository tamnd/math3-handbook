package simulate

import (
	"math"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D1/graphs"
)

// near reports whether the empirical value x lies within tol of the exact value want.
func near(t *testing.T, name string, x, want, tol float64) {
	t.Helper()
	if math.Abs(x-want) > tol {
		t.Errorf("%s: %.4f, want %.4f within %.4f", name, x, want, tol)
	} else {
		t.Logf("%s: %.4f, exact %.4f", name, x, want)
	}
}

func TestDice(t *testing.T) {
	r := New(1)
	counts := make([]int, 13)
	const n = 360000
	for i := 0; i < n; i++ {
		counts[TwoDice(r)]++
	}
	for s := 2; s <= 12; s++ {
		ways := 6 - int(math.Abs(float64(s-7)))
		near(t, "P(sum)", float64(counts[s])/n, float64(ways)/36, 0.004)
	}
}

func TestBirthday(t *testing.T) {
	r := New(2)
	if got := BirthdayExact(23, 365); math.Abs(got-0.5073) > 0.0001 {
		t.Fatalf("exact birthday 23: %.4f", got)
	}
	for _, n := range []int{10, 23, 40} {
		p := Estimate(r, 100000, func(r *rand.Rand) bool { return SharedBirthday(r, n, 365) })
		near(t, "birthday", p, BirthdayExact(n, 365), 0.01)
	}
}

func TestCoupons(t *testing.T) {
	r := New(3)
	for _, n := range []int{6, 20, 50} {
		m := Mean(r, 40000, func(r *rand.Rand) float64 { return float64(Coupons(r, n)) })
		want := float64(n) * Harmonic(n)
		near(t, "coupons", m, want, 0.02*want)
	}
}

func TestFixedPoints(t *testing.T) {
	r := New(4)
	for _, n := range []int{1, 5, 30} {
		m := Mean(r, 100000, func(r *rand.Rand) float64 { return float64(FixedPoints(r, n)) })
		near(t, "fixed points", m, 1, 0.02)
	}
}

func TestGeometricBinomial(t *testing.T) {
	r := New(5)
	for _, p := range []float64{0.5, 1.0 / 6, 0.9} {
		m := Mean(r, 100000, func(r *rand.Rand) float64 { return float64(FirstSuccess(r, p)) })
		near(t, "geometric", m, 1/p, 0.03/p)
		m = Mean(r, 20000, func(r *rand.Rand) float64 { return float64(Successes(r, 10, p)) })
		near(t, "binomial", m, 10*p, 0.05)
	}
}

func TestRandomCut(t *testing.T) {
	r := New(6)
	for _, g := range []*graphs.Graph{graphs.Petersen(), graphs.Complete(7), graphs.Hypercube(4)} {
		m := Mean(r, 40000, func(r *rand.Rand) float64 { _, k := RandomCut(r, g); return float64(k) })
		near(t, "cut", m, float64(g.M())/2, 0.02*float64(g.M()))
		best := 0
		for i := 0; i < 50; i++ {
			_, k := RandomCut(r, g)
			best = max(best, k)
		}
		if 2*best < g.M() {
			t.Errorf("no cut with half the %d edges in 50 tries", g.M())
		}
	}
}

func TestQuickCompares(t *testing.T) {
	r := New(7)
	for _, n := range []int{10, 100, 1000} {
		m := Mean(r, 2000, func(r *rand.Rand) float64 { return float64(QuickCompares(r, n)) })
		want := 2*float64(n+1)*Harmonic(n) - 4*float64(n)
		near(t, "quicksort", m, want, 0.02*want)
	}
}
