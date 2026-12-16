package oscillation

import (
	"math"
	"testing"
)

func TestThomaeBadLength(t *testing.T) {
	// For eps = 0.1 the bad cells are those that contain a fraction p/q
	// with q <= 10. There are 33 such fractions in [0, 1], so the bad
	// length is about 48/n for n = 10^k: it tends to 0.
	want := map[int]float64{100: 0.44, 1000: 0.048, 10000: 0.0048, 100000: 0.00048}
	for n, w := range want {
		if got := BadLength(Thomae(n), 0, 1, n, 0.1); math.Abs(got-w) > 1e-9 {
			t.Errorf("n = %d: got %g, want %g", n, got, w)
		}
	}
}

func TestThomaeUpperSum(t *testing.T) {
	// The lower sums of Thomae's function are 0, so U - L is the upper
	// sum, the mean of the oscillations of the cells.
	want := map[int]float64{10: 0.456667, 100: 0.130811, 1000: 0.037365}
	for n, w := range want {
		osc, s := Thomae(n), 0.0
		for i := 0; i < n; i++ {
			s += osc(i)
		}
		if got := s / float64(n); math.Abs(got-w) > 1e-6 {
			t.Errorf("n = %d: got %g, want %g", n, got, w)
		}
	}
}

func TestFatCantorBadLength(t *testing.T) {
	// The bad length decreases to the length 1/2 of the fat Cantor set: it
	// does not tend to 0, and the indicator is not Riemann integrable.
	want := map[int]float64{16: 0.875, 1024: 0.560546875, 65536: 0.507781982421875}
	for n, w := range want {
		if got := BadLength(FatCantor(n), 0, 1, n, 0.5); got != w {
			t.Errorf("n = %d: got %g, want %g", n, got, w)
		}
	}
	prev := 1.0
	for k := 2; k <= 16; k += 2 {
		n := 1 << k
		got := BadLength(FatCantor(n), 0, 1, n, 1)
		if got < 0.5 || got > prev {
			t.Errorf("n = %d: bad length %g out of order", n, got)
		}
		prev = got
	}
}

func TestSampledJump(t *testing.T) {
	// The indicator of [1/2, 1] on [0, 1] has one point of oscillation 1.
	// With an odd n one cell contains it inside, and the bad length is 1/n.
	f := func(x float64) float64 {
		if x >= 0.5 {
			return 1
		}
		return 0
	}
	for _, n := range []int{11, 101, 1001} {
		got := BadLength(Sampled(f, 0, 1, n, 4), 0, 1, n, 0.5)
		if math.Abs(got-1/float64(n)) > 1e-12 {
			t.Errorf("n = %d: got %g", n, got)
		}
	}
	// A continuous function has no bad cells once the cells are short.
	if got := BadLength(Sampled(math.Sin, 0, 3, 1000, 4), 0, 3, 1000, 0.01); got != 0 {
		t.Errorf("sin: got %g", got)
	}
}
