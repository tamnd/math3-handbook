package deletion

import (
	"math"
	"math/rand/v2"
	"testing"
)

func TestRamseyRepair(t *testing.T) {
	// For n = 10 and k = 4 the mean number of monochromatic K_4 is C(10, 4)/2^5 = 6.5625, so n - bad is positive
	// for many seeds, and the bound kept >= n - bad says something.
	positive := 0
	for seed := uint64(1); seed <= 10; seed++ {
		rng := rand.New(rand.NewPCG(seed, 2))
		n, k := 10, 4
		color, kept, bad := RamseyRepair(n, k, rng)
		if c := CountMonochromatic(color, kept, k); c != 0 {
			t.Fatalf("seed %d: %d monochromatic K_%d after the repair", seed, c, k)
		}
		if len(kept) < n-bad {
			t.Fatalf("seed %d: kept %d vertices, fewer than n - bad = %d", seed, len(kept), n-bad)
		}
		if n-bad > 0 {
			positive++
		}
	}
	if positive < 3 {
		t.Fatalf("only %d seeds have n - bad > 0", positive)
	}
}

func TestRamseyRepairMean(t *testing.T) {
	// For n = 10 the bound of the theorem is 10 - 210/32 = 3.4375, so some coloring keeps at least 4 vertices.
	best := 0
	for seed := uint64(1); seed <= 20; seed++ {
		_, kept, _ := RamseyRepair(10, 4, rand.New(rand.NewPCG(seed, 2)))
		best = max(best, len(kept))
	}
	if best < 4 {
		t.Fatalf("no seed kept 4 vertices, best %d", best)
	}
}

func TestDominating(t *testing.T) {
	rng := rand.New(rand.NewPCG(7, 7))
	for _, p := range []float64{0.02, 0.05, 0.1, 0.2} {
		g := Random(300, p, rng)
		delta := float64(g.MinDegree())
		q := math.Log(delta+1) / (delta + 1)
		sum := 0
		const trials = 50
		for i := 0; i < trials; i++ {
			x, y := RandomDominating(g, q, rng)
			if !IsDominating(g, append(x, y...)) {
				t.Fatalf("p = %v: the random set and the repair do not dominate", p)
			}
			sum += len(x) + len(y)
		}
		bound := DominatingBound(g)
		if mean := float64(sum) / trials; mean > bound {
			t.Errorf("p = %v: mean size %.1f is more than the bound %.1f", p, mean, bound)
		}
		greedy := GreedyDominating(g)
		if !IsDominating(g, greedy) {
			t.Fatalf("p = %v: the greedy set does not dominate", p)
		}
		if float64(len(greedy)) > bound+1 {
			t.Errorf("p = %v: greedy size %d is more than the bound %.1f + 1", p, len(greedy), bound)
		}
	}
}

func TestDominatingGrid(t *testing.T) {
	g := Grid(7, 7)
	if g.MinDegree() != 2 {
		t.Fatalf("least degree %d, want 2", g.MinDegree())
	}
	x, y := RandomDominating(g, math.Log(3)/3, rand.New(rand.NewPCG(3, 1)))
	if !IsDominating(g, append(x, y...)) {
		t.Fatal("the grid set does not dominate")
	}
	if d := GreedyDominating(g); !IsDominating(g, d) {
		t.Fatal("the greedy grid set does not dominate")
	}
}

func TestCrossings(t *testing.T) {
	if c := Crossings(RegularPolygon(6), CompleteEdges(6)); c != 15 {
		t.Fatalf("K_6 on a regular hexagon: %d crossings, want 15", c)
	}
	if c := Crossings(RegularPolygon(5), CompleteEdges(5)); c != 5 {
		t.Fatalf("K_5 on a regular pentagon: %d crossings, want 5", c)
	}
	// An outer and an inner triangle, the inner one turned by 10 degrees: 3 crossings, which is cr(K_6).
	var pts []Point
	for i := 0; i < 3; i++ {
		a := (90 + 120*float64(i)) * math.Pi / 180
		pts = append(pts, Point{3 * math.Cos(a), 3 * math.Sin(a)})
	}
	for i := 0; i < 3; i++ {
		a := (100 + 120*float64(i)) * math.Pi / 180
		pts = append(pts, Point{math.Cos(a), math.Sin(a)})
	}
	if c := Crossings(pts, CompleteEdges(6)); c != 3 {
		t.Fatalf("K_6 on two triangles: %d crossings, want 3", c)
	}
}
