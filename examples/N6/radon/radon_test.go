package radon

import (
	"math"
	"math/rand/v2"
	"testing"
)

func TestHahn(t *testing.T) {
	// A small example: nu = delta_0 - 2 delta_1 + delta_2 / 2.
	pos, top := Hahn([]float64{1, -2, 0.5})
	if !pos[0] || pos[1] || !pos[2] || top != 1.5 {
		t.Errorf("got %v and %v", pos, top)
	}
	// The positive set gives the largest value of nu, against all subsets.
	r := rand.New(rand.NewPCG(1, 9))
	for trial := 0; trial < 200; trial++ {
		n := 1 + r.IntN(16)
		w := make([]float64, n)
		for i := range w {
			w[i] = math.Round(8*(2*r.Float64()-1)) / 4 // some masses are 0
		}
		_, top := Hahn(w)
		if best := Largest(w); best != top {
			t.Fatalf("%v: Hahn gives %v, brute force %v", w, top, best)
		}
	}
}

func TestRatioSquare(t *testing.T) {
	// F(x) = x^2 has the density 2x. On (s, s+w] the ratio is 2s + w.
	sq := func(x float64) float64 { return x * x }
	for _, n := range []int{4, 8, 16, 24} {
		w := math.Ldexp(1, -n)
		got := Ratio(sq, Lebesgue, 0.5, n)
		if math.Abs(got-(1-w)) > 1e-6 {
			t.Errorf("n = %d at 0.5: %v", n, got)
		}
	}
	if got := Ratio(sq, Lebesgue, 0.3, 24); math.Abs(got-0.6) > 1e-6 {
		t.Errorf("at 0.3: %v", got)
	}
}

func TestCantor(t *testing.T) {
	cases := map[float64]float64{0.25: 1.0 / 3, 0.5: 0.5, 0.75: 2.0 / 3, 1.0 / 3: 0.5, 0.1: 0.2}
	// The float64 nearest 1/3 or 0.1 is not 1/3 or 0.1, and c moves by
	// about 1e-11 over the gap, so the test allows 1e-9.
	for x, want := range cases {
		if got := Cantor(x); math.Abs(got-want) > 1e-9 {
			t.Errorf("c(%v) = %v, want %v", x, got, want)
		}
	}
	// 0.5 lies in the middle third, where c is flat: the ratios are 0
	// once the interval is inside (1/3, 2/3].
	for _, n := range []int{4, 8, 16} {
		if got := Ratio(Cantor, Lebesgue, 0.5, n); got != 0 {
			t.Errorf("n = %d: %v", n, got)
		}
	}
	// 1/4 lies in the Cantor set, and the ratios grow without bound.
	prev := 0.0
	for _, n := range []int{4, 8, 16, 24} {
		got := Ratio(Cantor, Lebesgue, 0.25, n)
		if got <= prev {
			t.Errorf("n = %d: %v after %v", n, got, prev)
		}
		prev = got
	}
}

func TestPrint(t *testing.T) {
	sq := func(x float64) float64 { return x * x }
	for _, n := range []int{4, 8, 16, 24} {
		t.Logf("n=%2d  sq(0.3)=%.6f sq(0.5)=%.6f  c(0.5)=%.6f c(1/4)=%.4f", n,
			Ratio(sq, Lebesgue, 0.3, n), Ratio(sq, Lebesgue, 0.5, n),
			Ratio(Cantor, Lebesgue, 0.5, n), Ratio(Cantor, Lebesgue, 0.25, n))
	}
}
