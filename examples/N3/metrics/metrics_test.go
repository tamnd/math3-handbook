package metrics

import (
	"math"
	"math/rand/v2"
	"slices"
	"testing"
)

func randPoints(r *rand.Rand, count, n int, scale float64) [][]float64 {
	pts := make([][]float64, count)
	for i := range pts {
		pts[i] = make([]float64, n)
		for k := range pts[i] {
			pts[i][k] = scale * (2*r.Float64() - 1)
		}
	}
	return pts
}

func sameVec(x, y []float64) bool { return slices.Equal(x, y) }

func TestMetricsOnRn(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 2))
	pts := randPoints(r, 25, 3, 10)
	for name, d := range map[string]func(x, y []float64) float64{
		"d1": D1, "d2": D2, "dinf": DInf, "bounded d2": Bounded(D2),
	} {
		if v := Check(d, pts, sameVec, 1e-9); v != nil {
			t.Errorf("%s: %s fails at %v, %v, %v", name, v.Rule, v.X, v.Y, v.Z)
		}
	}
}

func TestNotMetrics(t *testing.T) {
	pts := []float64{0, 1, 2, -1, 0.5}
	same := func(x, y float64) bool { return x == y }
	square := func(x, y float64) float64 { return (x - y) * (x - y) }
	if v := Check(square, pts, same, 1e-12); v == nil || v.Rule != "triangle" {
		t.Errorf("square distance: got %v, want a triangle violation", v)
	} else {
		t.Logf("(x - y)^2 fails the triangle rule at %v, %v, %v", v.X, v.Y, v.Z)
	}
	skew := func(x, y float64) float64 { return math.Abs(x - 2*y) }
	if v := Check(skew, pts, same, 1e-12); v == nil {
		t.Errorf("|x - 2y| passed the check")
	} else {
		t.Logf("|x - 2y| fails %s at %v, %v", v.Rule, v.X, v.Y)
	}
}

func TestDiscreteAndWords(t *testing.T) {
	words := []string{"000", "001", "010", "011", "100", "101", "110", "111"}
	same := func(x, y string) bool { return x == y }
	if v := Check(Discrete[string], words, same, 0); v != nil {
		t.Errorf("discrete: %s fails", v.Rule)
	}
	// Two different words of 0s and 1s differ at some place, so their
	// maximum distance is 1, as in the proof of thm:mtop-linf-not-separable.
	vec := func(w string) []float64 {
		v := make([]float64, len(w))
		for k, c := range w {
			v[k] = float64(c - '0')
		}
		return v
	}
	for _, u := range words {
		for _, w := range words {
			if u != w && DInf(vec(u), vec(w)) != 1 {
				t.Errorf("dinf(%s, %s) = %v, want 1", u, w, DInf(vec(u), vec(w)))
			}
		}
	}
}

func TestRatios(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 4))
	n := 4
	pts := randPoints(r, 40, n, 1)
	lo, hi := Ratios(DInf, D1, pts, sameVec)
	if lo < 1-1e-12 || hi > float64(n)+1e-12 {
		t.Errorf("d1/dinf in [%v, %v], want inside [1, %d]", lo, hi, n)
	}
	t.Logf("d1/dinf on %d random points of R^%d: [%.3f, %.3f]", len(pts), n, lo, hi)
	// d and d/(1 + d) are equivalent and not comparable: the ratio tends to 0
	// for far points.
	wide := randPoints(r, 40, 1, 1e6)
	lo, _ = Ratios(D2, Bounded(D2), wide, sameVec)
	if lo > 1e-4 {
		t.Errorf("d/(1+d) over d: least ratio %v, want near 0", lo)
	}
}
