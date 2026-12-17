package slices

import (
	"math"
	"testing"
)

// wave is the function of fig:riem-opening and fig:riem-lebesgue-sum, with
// values in (0.16, 0.84) and integral 1/2 over [0, 1].
func wave(x float64) float64 {
	return 0.5 + 0.25*math.Sin(2*math.Pi*x) + 0.17*math.Sin(6*math.Pi*x+0.5)
}

func TestStepFunction(t *testing.T) {
	// The step function of the worked example of Section 1.3: 2, 1, 3, 1 on
	// the four unit pieces of [0, 4]. Both sums are 7.
	step := func(x float64) float64 { return []float64{2, 1, 3, 1}[int(x)] }
	ys := []float64{0, 1, 2, 3, 4}
	if got := LebesgueSum(step, 0, 4, ys, 400); math.Abs(got-7) > 1e-9 {
		t.Errorf("Lebesgue sum %g, want 7", got)
	}
	if got := RiemannSum(step, 0, 4, 400); math.Abs(got-7) > 1e-9 {
		t.Errorf("Riemann sum %g, want 7", got)
	}
}

func TestWave(t *testing.T) {
	// With the levels k/10 the lower Lebesgue sum is 0.45, as in
	// fig:riem-lebesgue-sum. It lies below the integral 1/2 by less than the
	// step 1/10, and finer levels bring it to 1/2.
	if got := LebesgueSum(wave, 0, 1, Levels(0, 1, 10), 20000); math.Abs(got-0.45) > 1e-3 {
		t.Errorf("m = 10: got %g, want 0.45", got)
	}
	r := RiemannSum(wave, 0, 1, 20000)
	if math.Abs(r-0.5) > 1e-9 {
		t.Errorf("Riemann sum %g, want 0.5", r)
	}
	for _, m := range []int{10, 100, 1000} {
		l := LebesgueSum(wave, 0, 1, Levels(0, 1, m), 20000)
		if l > r || r-l > 1/float64(m) {
			t.Errorf("m = %d: Lebesgue sum %g, Riemann sum %g", m, l, r)
		}
	}
}

func TestSquare(t *testing.T) {
	// For x^2 on [0, 1] and the levels k/m the lower Lebesgue sum is
	// (1/m) sum_(j=1)^(m-1) (1 - sqrt(j/m)), by the layer-cake identity.
	for _, m := range []int{10, 100} {
		exact := 0.0
		for j := 1; j < m; j++ {
			exact += 1 - math.Sqrt(float64(j)/float64(m))
		}
		exact /= float64(m)
		sq := func(x float64) float64 { return x * x }
		if got := LebesgueSum(sq, 0, 1, Levels(0, 1, m), 1000000); math.Abs(got-exact) > 1e-5 {
			t.Errorf("m = %d: got %g, want %g", m, got, exact)
		}
	}
}

func TestRationals(t *testing.T) {
	rs := Rationals(8)
	if len(rs) != 23 {
		t.Fatalf("%d rationals with denominator at most 8, want 23", len(rs))
	}
	first := []Frac{{0, 1}, {1, 1}, {1, 2}, {1, 3}, {2, 3}, {1, 4}, {3, 4}, {1, 5}}
	for i, r := range first {
		if rs[i] != r {
			t.Errorf("r_%d = %v, want %v", i+1, rs[i], r)
		}
	}
	seen := map[float64]bool{}
	for _, r := range Rationals(60) {
		if seen[r.Value()] {
			t.Errorf("%v listed twice", r)
		}
		seen[r.Value()] = true
	}
}

func TestCover(t *testing.T) {
	// The lengths halve at each step, so only the first few dozen
	// intervals are wider than the rounding of a float64 near 1.
	rs := Rationals(10)
	cover, total := Cover(rs, 0.1)
	if total >= 0.05 {
		t.Errorf("total length %g, want less than 0.05", total)
	}
	for i, r := range rs {
		if x := r.Value(); !(cover[i].Lo < x && x < cover[i].Hi) {
			t.Errorf("r_%d = %v not in its interval", i+1, r)
		}
	}
	// The first length of the worked example of Section 1.2.
	if w := cover[0].Hi - cover[0].Lo; math.Abs(w-0.025) > 1e-12 {
		t.Errorf("first length %g, want 0.025", w)
	}
}
