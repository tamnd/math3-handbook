package lp

import (
	"math"
	"testing"
)

func TestNorm(t *testing.T) {
	// The function of the opening figure: 2 on [0, 1/4] and 1 on (1/4, 1].
	a := []float64{2, 1, 1, 1}
	cases := []struct{ p, want float64 }{
		{1, 1.25},
		{2, math.Sqrt(7.0 / 4)},
		{4, math.Pow(4.75, 0.25)},
		{math.Inf(1), 2},
	}
	for _, c := range cases {
		if got := Norm(a, c.p); math.Abs(got-c.want) > 1e-12 {
			t.Errorf("Norm(p=%v) = %v, want %v", c.p, got, c.want)
		}
	}
}

func TestRandomPairs(t *testing.T) {
	for _, p := range []float64{1.5, 2, 3, 6} {
		h, m := Trials(p, 10, 10000, 1)
		if h > 1+1e-12 || m > 1+1e-12 {
			t.Errorf("p=%v: largest H = %v, M = %v, want at most 1", p, h, m)
		}
	}
}

func TestEquality(t *testing.T) {
	// Equality in Hoelder: b = |a|^(p-1) sign(a); in Minkowski: b = 2a.
	a := []float64{1.5, -0.3, 2, 0.7, -1.1}
	p := 3.0
	b := make([]float64, len(a))
	c := make([]float64, len(a))
	for i, v := range a {
		b[i] = math.Copysign(math.Pow(math.Abs(v), p-1), v)
		c[i] = 2 * v
	}
	if h, _ := Ratios(a, b, p); math.Abs(h-1) > 1e-12 {
		t.Errorf("H = %v for b = |a|^(p-1) sign a, want 1", h)
	}
	if _, m := Ratios(a, c, p); math.Abs(m-1) > 1e-12 {
		t.Errorf("M = %v for b = 2a, want 1", m)
	}
}

func TestMollifyError(t *testing.T) {
	// The exact error is 2 eps E|Y|, with E|Y| = 0.334454 for the bump.
	for _, eps := range []float64{0.5, 0.25, 0.125, 0.0625} {
		got := MollifyError(eps, 4096)
		want := 2 * eps * 0.334454
		if math.Abs(got-want) > 0.002 {
			t.Errorf("MollifyError(%v) = %v, want about %v", eps, got, want)
		}
	}
}
