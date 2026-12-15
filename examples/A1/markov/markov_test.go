package markov

import (
	"math"
	"testing"
)

// The chain of the city and the suburbs of Section 9.1.
func TestTwoState(t *testing.T) {
	p := Matrix{{0.9, 0.2}, {0.1, 0.8}}
	if !IsStochastic(p, 1e-12) {
		t.Fatal("P is not stochastic")
	}
	x := []float64{1, 0}
	for k := range 20 {
		want := []float64{2.0/3 + math.Pow(0.7, float64(k))/3, 1.0/3 - math.Pow(0.7, float64(k))/3}
		if Distance(x, want) > 1e-12 {
			t.Errorf("x_%d = %v, want %v", k, x, want)
		}
		x = Step(p, x)
	}
}

// The weather chain: P = 0.4 I + 0.6 q 1^T, so P^k x = q + 0.4^k (x - q).
func TestWeather(t *testing.T) {
	p := Matrix{{0.7, 0.3, 0.3}, {0.2, 0.6, 0.2}, {0.1, 0.1, 0.5}}
	q := []float64{0.5, 1.0 / 3, 1.0 / 6}
	if Distance(Step(p, q), q) > 1e-15 {
		t.Errorf("Pq = %v, want q", Step(p, q))
	}
	x := []float64{0, 0, 1}
	for k := range 8 {
		f := math.Pow(0.4, float64(k))
		want := []float64{q[0] - f*q[0], q[1] - f*q[1], q[2] + f*(1-q[2])}
		if Distance(x, want) > 1e-12 {
			t.Errorf("x_%d = %v, want %v", k, x, want)
		}
		x = Step(p, x)
	}
	y, k := Iterate(p, []float64{0, 0, 1}, 1e-10, 100)
	if Distance(y, q) > 1e-10 || k > 30 {
		t.Errorf("Iterate = %v after %d steps", y, k)
	}
	if IsStochastic(Matrix{{0.5, 0.5}, {0.6, 0.5}}, 1e-12) || IsStochastic(Matrix{{1.5, 0}, {-0.5, 1}}, 1e-12) {
		t.Error("IsStochastic accepts a matrix that is not stochastic")
	}
}

// The web of four pages of Section 9.2.
func TestPageRankFour(t *testing.T) {
	links := [][]int{{1, 2}, {2}, {0}, {0, 2}}
	m := Google(4, links, 1) // alpha = 1: the link matrix itself
	x := []float64{0.4, 0.2, 0.4, 0}
	if Distance(Step(m, x), x) > 1e-15 {
		t.Errorf("Mx = %v, want x", Step(m, x))
	}
	g := Google(4, links, 0.85)
	if !IsStochastic(g, 1e-12) {
		t.Fatal("G is not stochastic")
	}
	r, k := PageRank(g, 1e-12, 1000)
	if Distance(Step(g, r), r) > 1e-11 {
		t.Errorf("Gr - r too large, r = %v", r)
	}
	if math.Abs(r[3]-0.15/4) > 1e-12 {
		t.Errorf("rank of page 4 = %v, want 0.0375", r[3])
	}
	want := []float64{0.3797, 0.1989, 0.3839, 0.0375}
	for i := range want {
		if math.Abs(r[i]-want[i]) > 5e-5 {
			t.Errorf("r = %v after %d steps, want %v", r, k, want)
			break
		}
	}
}

// The web of eight pages of the figures of Section 9.2. The pages 5 to 8
// link only among themselves, so the second eigenvalue of G has size alpha.
func TestPageRankEight(t *testing.T) {
	links := [][]int{{1, 2}, {2, 3}, {0}, {2, 4}, {5, 6, 7}, {4}, {4}, {4}}
	r, _ := PageRank(Google(8, links, 0.85), 1e-12, 10000)
	if math.Abs(r[4]-0.3145) > 5e-5 {
		t.Errorf("rank of page 5 = %v, want 0.3145", r[4])
	}
	for _, alpha := range []float64{0.85, 0.95, 0.99} {
		g := Google(8, links, alpha)
		if !IsStochastic(g, 1e-12) {
			t.Fatalf("G(%v) is not stochastic", alpha)
		}
		r, k := PageRank(g, 1e-10, 100000)
		if Distance(Step(g, r), r) > 1e-9 {
			t.Errorf("alpha %v: r = %v is not steady", alpha, r)
		}
		// the error shrinks at least like alpha^k, so the steps grow with alpha
		if float64(k) > 3*math.Log(1e-10)/math.Log(alpha) {
			t.Errorf("alpha %v: %d steps", alpha, k)
		}
	}
}

// A page with no links gives its weight to all pages.
func TestDangling(t *testing.T) {
	g := Google(4, [][]int{{1, 2}, {2}, {0}, {}}, 0.85)
	if !IsStochastic(g, 1e-12) {
		t.Fatal("G is not stochastic")
	}
	if math.Abs(g[1][3]-0.25) > 1e-15 {
		t.Errorf("g[1][3] = %v, want 0.25", g[1][3])
	}
}
