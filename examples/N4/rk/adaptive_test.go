package rk

import (
	"math"
	"testing"
)

// TestMeasuredOrder checks Order for the four methods on the spring, whose
// solution is not needed by Order.
func TestMeasuredOrder(t *testing.T) {
	for _, c := range []struct {
		name string
		m    Method
		p    float64
	}{{"Euler", Euler, 1}, {"Heun", Heun, 2}, {"RK4", RK4, 4}, {"DP5", DP5, 5}} {
		got := Order(c.m, spring, 0, 2, []float64{1, 0}, 40)
		if math.Abs(got-c.p) > 0.15 {
			t.Errorf("%s: measured order %.3f, want %.0f", c.name, got, c.p)
		}
	}
}

// TestPairWeights checks that both rows of weights sum to 1 and that the
// coefficients of each stage sum to its time c_i.
func TestPairWeights(t *testing.T) {
	s5, s4 := 0.0, 0.0
	for i := 0; i < 7; i++ {
		s5 += dpB5[i]
		s4 += dpB4[i]
		r := 0.0
		for _, a := range dpA[i] {
			r += a
		}
		if math.Abs(r-dpC[i]) > 1e-14 {
			t.Errorf("stage %d: row sum %g, c = %g", i, r, dpC[i])
		}
	}
	if math.Abs(s5-1) > 1e-14 || math.Abs(s4-1) > 1e-14 {
		t.Errorf("weight sums %g and %g", s5, s4)
	}
}

// TestAdaptiveSpring checks that the error after five turns of the spring
// follows the tolerance.
func TestAdaptiveSpring(t *testing.T) {
	for _, tol := range []float64{1e-4, 1e-6, 1e-8} {
		ts, ys, _ := Adaptive(spring, 0, 10*math.Pi, []float64{1, 0}, tol, 0.1)
		n := len(ts) - 1
		if ts[n] != 10*math.Pi {
			t.Fatalf("last time %v", ts[n])
		}
		d := math.Hypot(ys[n][0]-1, ys[n][1])
		if d > 100*tol {
			t.Errorf("tol %g: error %g after %d steps", tol, d, n)
		}
	}
}

// TestAdaptiveTurn checks that the solver takes small steps where the
// solution of y' = -50 (y - cos t) turns quickly at the start, and long
// steps later on.
func TestAdaptiveTurn(t *testing.T) {
	f := func(t float64, y []float64) []float64 { return []float64{-50 * (y[0] - math.Cos(t))} }
	ts, _, _ := Adaptive(f, 0, 1, []float64{0}, 1e-6, 0.1)
	first, longest := ts[1]-ts[0], 0.0
	for k := 1; k < len(ts); k++ {
		longest = math.Max(longest, ts[k]-ts[k-1])
	}
	if !(first < longest/3) {
		t.Errorf("first step %g, longest %g", first, longest)
	}
}

// TestOrderRoot checks the measured orders of exr:dep-order-compute: about 4
// for the pendulum, and 1.5 for y' = sqrt(t), whose field is not smooth at 0.
func TestOrderRoot(t *testing.T) {
	pend := func(_ float64, y []float64) []float64 { return []float64{y[1], -math.Sin(y[0])} }
	for _, n := range []int{50, 100, 200, 400} {
		p := Order(RK4, pend, 0, 10, []float64{1, 0}, n)
		t.Logf("pendulum n=%d order %.3f", n, p)
		if math.Abs(p-4) > 0.15 {
			t.Errorf("pendulum n=%d: order %.3f", n, p)
		}
	}
	root := func(s float64, _ []float64) []float64 { return []float64{math.Sqrt(s)} }
	for _, n := range []int{10, 20, 40, 80} {
		p := Order(RK4, root, 0, 1, []float64{0}, n)
		t.Logf("root n=%d order %.3f", n, p)
		if math.Abs(p-1.5) > 0.01 {
			t.Errorf("root n=%d: order %.3f", n, p)
		}
	}
}
