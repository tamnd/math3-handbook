package picard

import (
	"math"
	"testing"
)

func TestExponential(t *testing.T) {
	f := func(_ float64, y []float64) []float64 { return []float64{y[0]} }
	r, err := Solve(f, 1, 0, 1, []float64{1}, 1000, 1e-10, 200)
	if err != nil {
		t.Fatal(err)
	}
	e := math.Abs(r.Y[1000][0] - math.E)
	t.Logf("y'=y: %d steps, q=%.4f, bound %.3g, error at 1: %.3g", r.Iters, r.Q, r.Bound, e)
	if e > 3e-7 {
		t.Errorf("error %g at t = 1", e)
	}
}

func TestGauss(t *testing.T) {
	f := func(s float64, y []float64) []float64 { return []float64{-2 * s * y[0]} }
	r, err := Solve(f, 3, 0, 1.5, []float64{1}, 600, 1e-10, 500)
	if err != nil {
		t.Fatal(err)
	}
	worst := 0.0
	for i, s := range r.T {
		worst = math.Max(worst, math.Abs(r.Y[i][0]-math.Exp(-s*s)))
	}
	t.Logf("y'=-2ty: %d steps, q=%.4f, max error %.3g", r.Iters, r.Q, worst)
	if worst > 1e-5 {
		t.Errorf("max error %g", worst)
	}
}

func TestRotation(t *testing.T) {
	f := func(_ float64, y []float64) []float64 { return []float64{y[1], -y[0]} }
	r, err := Solve(f, 1, 0, 2*math.Pi, []float64{1, 0}, 2000, 1e-10, 500)
	if err != nil {
		t.Fatal(err)
	}
	worst := 0.0
	for i, s := range r.T {
		worst = math.Max(worst, math.Abs(r.Y[i][0]-math.Cos(s)))
		worst = math.Max(worst, math.Abs(r.Y[i][1]+math.Sin(s)))
	}
	t.Logf("rotation: %d steps, max error %.3g", r.Iters, worst)
	if worst > 2e-5 {
		t.Errorf("max error %g", worst)
	}
}

// The error bound halves with each step, so the stopping step grows like
// log(1/tol). The weighted distance to the fixed point is at most the bound.
func TestBoundHolds(t *testing.T) {
	f := func(_ float64, y []float64) []float64 { return []float64{math.Cos(y[0])} }
	ref, err := Solve(f, 1, 0, 2, []float64{0}, 400, 1e-14, 500)
	if err != nil {
		t.Fatal(err)
	}
	for _, tol := range []float64{1e-2, 1e-4, 1e-6} {
		r, err := Solve(f, 1, 0, 2, []float64{0}, 400, tol, 500)
		if err != nil {
			t.Fatal(err)
		}
		d := 0.0
		for i, s := range r.T {
			d = math.Max(d, math.Exp(-r.K*s)*math.Abs(r.Y[i][0]-ref.Y[i][0]))
		}
		if d > r.Bound+1e-14 {
			t.Errorf("tol %g: distance %g > bound %g", tol, d, r.Bound)
		}
	}
}

func TestCoarseGrid(t *testing.T) {
	f := func(_ float64, y []float64) []float64 { return []float64{y[0]} }
	if _, err := Solve(f, 10, 0, 1, []float64{1}, 2, 1e-6, 10); err != ErrStep {
		t.Errorf("want ErrStep, got %v", err)
	}
}
