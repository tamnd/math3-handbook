package harmonic

import (
	"math"
	"testing"
)

func TestGapDecreases(t *testing.T) {
	prev := Gap(1)
	if prev != 1 {
		t.Fatalf("Gap(1) = %v, want 1", prev)
	}
	for n := 2; n <= 2000; n++ {
		g := Gap(n)
		if !(g < prev && g > Gamma) {
			t.Fatalf("n = %d: Gap = %v, previous %v, γ = %v", n, g, prev, Gamma)
		}
		prev = g
	}
}

func TestBounds(t *testing.T) {
	// 1/(2n) - 1/(8n^2) <= H_n - log n - γ <= 1/(2n), as in the exercise on Euler's constant.
	for n := 1; n <= 1000; n++ {
		e := Gap(n) - Gamma
		x := float64(n)
		if e > 1/(2*x)+1e-12 || e < 1/(2*x)-1/(8*x*x)-1e-12 {
			t.Fatalf("n = %d: H_n - log n - γ = %v is outside the bounds", n, e)
		}
	}
}

func TestTable(t *testing.T) {
	rows := Table([]int{10, 100, 1000, 10000})
	want := []float64{0.6263831610, 0.5822073317, 0.5777155816, 0.5772656641}
	for i, r := range rows {
		if math.Abs(r.Gap-want[i]) > 1e-9 {
			t.Errorf("n = %d: Gap = %.10f, want %.10f", r.N, r.Gap, want[i])
		}
		if math.Abs(r.NErr-0.5) > 0.01 {
			t.Errorf("n = %d: n times the error is %v, not near 1/2", r.N, r.NErr)
		}
	}
}

func TestSmallestAbove(t *testing.T) {
	if n := SmallestAbove(10); n != 12367 {
		t.Errorf("the least n with H_n >= 10 is %d, want 12367", n)
	}
	if n := SmallestAbove(2); n != 4 {
		t.Errorf("the least n with H_n >= 2 is %d, want 4", n)
	}
}
