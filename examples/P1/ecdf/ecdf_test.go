package ecdf

import (
	"math"
	"math/rand/v2"
	"testing"
)

func TestAt(t *testing.T) {
	e := New([]float64{3, 1, 2, 2})
	cases := []struct{ x, want float64 }{
		{0.5, 0}, {1, 0.25}, {1.5, 0.25}, {2, 0.75}, {2.9, 0.75}, {3, 1}, {10, 1},
	}
	for _, c := range cases {
		if got := e.At(c.x); got != c.want {
			t.Errorf("At(%v) = %v, want %v", c.x, got, c.want)
		}
	}
}

func TestDistanceMidpoints(t *testing.T) {
	// The points (i - 1/2)/n of [0, 1] are the best sample of size n for the
	// uniform distribution: the distance is exactly 1/(2n).
	uniform := func(x float64) float64 { return min(max(x, 0), 1) }
	for _, n := range []int{1, 2, 5, 10, 100} {
		xs := make([]float64, n)
		for i := range xs {
			xs[i] = (float64(i) + 0.5) / float64(n)
		}
		if d := Distance(xs, uniform); math.Abs(d-0.5/float64(n)) > 1e-12 {
			t.Errorf("n = %d: distance %v, want %v", n, d, 0.5/float64(n))
		}
	}
}

func TestDistanceAgreesWithGrid(t *testing.T) {
	// Distance must agree with a search over a fine grid of x values.
	rng := rand.New(rand.NewPCG(3, 1))
	xs := Quantile(rng, 50, ExpQuantile)
	e := New(xs)
	grid := 0.0
	for k := 0; k <= 200000; k++ {
		x := float64(k) * 1e-4
		grid = max(grid, math.Abs(e.At(x)-ExpCDF(x)))
	}
	d := Distance(xs, ExpCDF)
	if grid > d+1e-12 || d-grid > 1e-3 {
		t.Errorf("distance %v, grid search %v", d, grid)
	}
}

func TestQuantileTransform(t *testing.T) {
	// The quantile transform gives the right distribution: the fraction of
	// points <= ln 2 is near 1/2, and all points are positive.
	rng := rand.New(rand.NewPCG(1933, 3))
	xs := Quantile(rng, 100000, ExpQuantile)
	for _, x := range xs {
		if !(x > 0) || math.IsInf(x, 0) {
			t.Fatalf("bad point %v", x)
		}
	}
	if f := New(xs).At(math.Ln2); math.Abs(f-0.5) > 0.01 {
		t.Errorf("fraction below ln 2 is %v, want about 0.5", f)
	}
}

func TestShrinks(t *testing.T) {
	// The distance shrinks like 1/sqrt(n): sqrt(n) D_n stays below 2 here.
	// The log gives the table of Section 3.7.
	rng := rand.New(rand.NewPCG(2026, 3))
	for _, n := range []int{10, 100, 1000, 10000, 100000} {
		d := Distance(Quantile(rng, n, ExpQuantile), ExpCDF)
		s := math.Sqrt(float64(n)) * d
		t.Logf("n = %6d  D_n = %.4f  sqrt(n) D_n = %.3f", n, d, s)
		if s > 2 {
			t.Errorf("n = %d: sqrt(n) D_n = %v is too large", n, s)
		}
	}
}

func TestWrongQuantile(t *testing.T) {
	// With the quantile function of rate 2 in place of rate 1, the distance
	// does not go to 0. It tends to sup_x (e^{-x} - e^{-2x}) = 1/4.
	rng := rand.New(rand.NewPCG(7, 3))
	wrong := func(u float64) float64 { return ExpQuantile(u) / 2 }
	for _, n := range []int{1000, 100000} {
		d := Distance(Quantile(rng, n, wrong), ExpCDF)
		t.Logf("n = %6d  D_n = %.4f with the wrong quantile function", n, d)
		if math.Abs(d-0.25) > 0.05 {
			t.Errorf("n = %d: D_n = %v, want about 0.25", n, d)
		}
	}
}
