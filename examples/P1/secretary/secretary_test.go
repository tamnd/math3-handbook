package secretary

import (
	"math"
	"math/rand/v2"
	"testing"
)

func TestExactSmall(t *testing.T) {
	cases := []struct {
		n, r int
		want float64
	}{
		{3, 1, 1.0 / 2},
		{4, 1, 11.0 / 24},
		{4, 2, 10.0 / 24},
		{4, 0, 1.0 / 4},
		{5, 2, 13.0 / 30},
		{10, 3, 3349.0 / 8400},
	}
	for _, c := range cases {
		if got := Exact(c.n, c.r); math.Abs(got-c.want) > 1e-12 {
			t.Errorf("Exact(%d, %d) = %v, want %v", c.n, c.r, got, c.want)
		}
	}
}

func TestBest100(t *testing.T) {
	r, p := Best(100)
	if r != 37 || math.Abs(p-0.371043) > 1e-6 {
		t.Errorf("Best(100) = %d, %v; want 37, 0.371043", r, p)
	}
	if p < 1/math.E {
		t.Errorf("Best(100) = %v is below 1/e", p)
	}
}

func TestSimulate(t *testing.T) {
	rng := rand.New(rand.NewPCG(2, 1763))
	for r := 10; r <= 90; r += 10 {
		got := Simulate(100, r, 200000, rng)
		if want := Exact(100, r); math.Abs(got-want) > 0.005 {
			t.Errorf("Simulate(100, %d) = %v, exact %v", r, got, want)
		}
	}
}

// TestTable prints the estimates with 10^6 orders, as in the solution.
func TestTable(t *testing.T) {
	if testing.Short() {
		t.Skip()
	}
	rng := rand.New(rand.NewPCG(2, 1763))
	for r := 10; r <= 90; r += 10 {
		t.Logf("r = %d: simulated %.4f, exact %.4f", r, Simulate(100, r, 1000000, rng), Exact(100, r))
	}
}
