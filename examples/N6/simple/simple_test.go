package simple

import (
	"math"
	"testing"
)

func TestStair(t *testing.T) {
	cases := []struct {
		y    float64
		n    int
		want float64
	}{
		{0.7, 1, 0.5},
		{0.7, 2, 0.5},
		{0.7, 3, 0.625},
		{2.5, 1, 1},
		{2.5, 2, 2},
		{2.5, 3, 2.5},
		{0, 4, 0},
	}
	for _, c := range cases {
		if got := Stair(c.y, c.n); got != c.want {
			t.Errorf("Stair(%v, %d) = %v, want %v", c.y, c.n, got, c.want)
		}
	}
}

func TestCheckStaircase(t *testing.T) {
	xs := Midpoints(1000)
	fs := map[string]func(float64) float64{
		"sqrt":  math.Sqrt,
		"1/x":   func(x float64) float64 { return 1 / x },
		"sin":   func(x float64) float64 { return 1 + math.Sin(20*x) },
		"steps": func(x float64) float64 { return math.Floor(3 * x) },
	}
	for name, f := range fs {
		if n, i := CheckStaircase(f, xs, 12); i >= 0 {
			t.Errorf("%s: claim fails at step %d, point %v", name, n, xs[i])
		}
	}
}

func TestStaircaseUniform(t *testing.T) {
	// For f(x) = 1/x the staircase is n where x <= 1/n, and f - phi_n <= 2^-n
	// where f < n. So f - phi_n > 2^-n exactly when 1/x > n + 2^-n, on a set
	// of measure 1/(n + 2^-n).
	xs := Midpoints(100000)
	f := func(x float64) float64 { return 1 / x }
	for _, n := range []int{2, 4, 8} {
		phi := Staircase(f, xs, n)
		bad := 0
		for i, x := range xs {
			if f(x)-phi[i] > math.Ldexp(1, -n) {
				bad++
			}
		}
		got := float64(bad) / float64(len(xs))
		want := 1 / (float64(n) + math.Ldexp(1, -n))
		if math.Abs(got-want) > 1e-3 {
			t.Errorf("n = %d: measure %v, want about %v", n, got, want)
		}
	}
}

func TestSlowSetPowers(t *testing.T) {
	// For f_k(x) = x^k on [0, 1] the limit is 0 off the point 1, and x^k >= eps
	// for some k >= N exactly when x >= eps^(1/N).
	fk := func(k int, x float64) float64 { return math.Pow(x, float64(k)) }
	zero := func(float64) float64 { return 0 }
	eps := 0.1
	for _, n := range []int{1, 10, 100} {
		got := SlowSet(fk, zero, 100000, n, n+200, eps)
		want := 1 - math.Pow(eps, 1/float64(n))
		if math.Abs(got-want) > 1e-3 {
			t.Errorf("N = %d: measure %v, want %v", n, got, want)
		}
	}
}
