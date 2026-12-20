package normspace

import (
	"math"
	"testing"
)

func near(a, b, tol float64) bool { return math.Abs(a-b) <= tol*(1+math.Abs(b)) }

func TestPNorm(t *testing.T) {
	x := []float64{3, -4}
	cases := []struct{ p, want float64 }{
		{1, 7}, {2, 5}, {math.Inf(1), 4}, {3, math.Cbrt(91)},
	}
	for _, c := range cases {
		if got := PNorm(x, c.p); !near(got, c.want, 1e-14) {
			t.Errorf("PNorm((3, -4), %v) = %v, want %v", c.p, got, c.want)
		}
	}
	// Large p and large entries: no overflow, and the norm tends to the max.
	big := []float64{1e300, 1e300}
	if got := PNorm(big, 2); !near(got, math.Sqrt2*1e300, 1e-14) {
		t.Errorf("PNorm(big, 2) = %v", got)
	}
	if got := PNorm(x, 1000); !near(got, 4, 1e-3) || math.IsInf(got, 0) {
		t.Errorf("PNorm((3, -4), 1000) = %v, want near 4", got)
	}
	if got := PNorm([]float64{0, 0}, 2); got != 0 {
		t.Errorf("PNorm(0) = %v", got)
	}
}

func TestQuotientNorm(t *testing.T) {
	inf := math.Inf(1)
	cases := []struct {
		x, v    []float64
		p, want float64
	}{
		{[]float64{1, 2}, []float64{1, 0}, inf, 2},
		{[]float64{2, 0}, []float64{1, 1}, inf, 1},
		{[]float64{2, 0}, []float64{1, 1}, 2, math.Sqrt2},
		{[]float64{2, 0}, []float64{1, 1}, 1, 2},
		{[]float64{1, 0}, []float64{1, 1}, 1, 1},
	}
	for _, c := range cases {
		if got := QuotientNorm(c.x, c.v, c.p); !near(got, c.want, 1e-9) {
			t.Errorf("QuotientNorm(%v, %v, %v) = %v, want %v", c.x, c.v, c.p, got, c.want)
		}
	}
}

func square(x float64) float64 { return x * x }

func TestFaberSquare(t *testing.T) {
	a0, a1, c := Faber(square, 6)
	if a0 != 0 || a1 != 1 {
		t.Errorf("a_0, a_1 = %v, %v, want 0, 1", a0, a1)
	}
	for j := range c {
		for k, v := range c[j] {
			if want := -math.Pow(4, float64(-j-1)); !near(v, want, 1e-14) {
				t.Errorf("c[%d][%d] = %v, want %v", j, k, v, want)
			}
		}
	}
}

func TestFaberSumIsInterpolant(t *testing.T) {
	f := func(x float64) float64 { return math.Exp(x) + math.Sin(7*x) }
	for n := 0; n <= 5; n++ {
		a0, a1, c := Faber(f, n)
		for i := 0; i <= 64; i++ {
			x := float64(i) / 64
			if s, l := FaberSum(a0, a1, c, x), Interpolant(f, n, x); !near(s, l, 1e-12) {
				t.Errorf("n=%d, x=%v: series %v, L_n f %v", n, x, s, l)
			}
		}
	}
}

func TestSquareError(t *testing.T) {
	// ||L_n x^2 - x^2|| = 4^(-n-1), reached at the midpoints of the cells.
	for n := 1; n <= 8; n++ {
		got := SupError(square, n, 1<<(n+3))
		if want := math.Pow(4, float64(-n-1)); !near(got, want, 1e-12) {
			t.Errorf("n=%d: error %v, want %v", n, got, want)
		}
	}
}

func TestExpRatios(t *testing.T) {
	// For e^x the errors fall by a factor that tends to 4 from one level to
	// the next: 3.55 from level 1 to level 2, and above 3.8 from level 4 on.
	prev := SupError(math.Exp, 3, 1<<14)
	for n := 4; n <= 10; n++ {
		e := SupError(math.Exp, n, 1<<14)
		if r := prev / e; r < 3.8 || r > 4.0 {
			t.Errorf("n=%d: ratio %v, want near 4", n, r)
		}
		prev = e
	}
}
