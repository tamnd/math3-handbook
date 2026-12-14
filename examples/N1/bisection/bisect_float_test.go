package bisection

import (
	"errors"
	"math"
	"testing"
)

func cubic(x float64) float64 { return x*x*x - x - 1 }

// The real root of x^3 - x - 1, to the precision of float64.
const plastic = 1.324717957244746

// The table of Section 6.1: the intervals after 0 to 4 halvings.
func TestCubicTable(t *testing.T) {
	want := [][2]float64{{1, 2}, {1, 1.5}, {1.25, 1.5}, {1.25, 1.375}, {1.3125, 1.375}}
	for k, w := range want {
		if k == 0 {
			continue
		}
		lo, hi, steps, err := FindRoot(cubic, 1, 2, 1/math.Ldexp(1, k))
		if err != nil || steps != k || lo != w[0] || hi != w[1] {
			t.Errorf("k=%d: got [%v, %v] after %d steps (%v), want [%v, %v]", k, lo, hi, steps, err, w[0], w[1])
		}
	}
}

// With tol = 1e-6 the rule stops after 20 halvings, and the midpoint is
// within 5e-7 of the root.
func TestCubicBound(t *testing.T) {
	lo, hi, steps, err := FindRoot(cubic, 1, 2, 1e-6)
	if err != nil {
		t.Fatal(err)
	}
	if steps != 20 || steps != StepsFor(1, 2, 1e-6) {
		t.Errorf("steps = %d, StepsFor = %d, want 20", steps, StepsFor(1, 2, 1e-6))
	}
	if !(lo < plastic && plastic < hi) || hi-lo > 1e-6 {
		t.Errorf("[%v, %v] does not hold the root or is too long", lo, hi)
	}
	if m := (lo + hi) / 2; math.Abs(m-plastic) > (hi-lo)/2 {
		t.Errorf("midpoint %v is not within %v of the root", m, (hi-lo)/2)
	}
	if cubic(lo) >= 0 || cubic(hi) <= 0 {
		t.Errorf("signs at the ends are wrong: %v, %v", cubic(lo), cubic(hi))
	}
}

// A tolerance below the float64 spacing stops at neighbouring floats.
func TestFloatLimit(t *testing.T) {
	lo, hi, steps, err := FindRoot(func(x float64) float64 { return x*x - 2 }, 1, 2, 1e-300)
	if err != nil {
		t.Fatal(err)
	}
	if math.Nextafter(lo, 3) != hi {
		t.Errorf("[%v, %v] are not neighbours", lo, hi)
	}
	if lo != math.Sqrt2 && hi != math.Sqrt2 {
		t.Errorf("sqrt(2) = %v is not an end of [%v, %v]", math.Sqrt2, lo, hi)
	}
	if steps != 52 {
		t.Errorf("steps = %d, want 52", steps)
	}
}

// Exact roots at a midpoint or an end are returned at once.
func TestExactRoot(t *testing.T) {
	lin := func(x float64) float64 { return x - 0.5 }
	if lo, hi, steps, _ := FindRoot(lin, 0, 1, 1e-9); lo != 0.5 || hi != 0.5 || steps != 1 {
		t.Errorf("got [%v, %v] after %d steps", lo, hi, steps)
	}
	if lo, hi, _, _ := FindRoot(lin, 0.5, 1, 1e-9); lo != 0.5 || hi != 0.5 {
		t.Errorf("got [%v, %v]", lo, hi)
	}
}

func TestErrors(t *testing.T) {
	sq := func(x float64) float64 { return x*x + 1 }
	if _, _, _, err := FindRoot(sq, -1, 1, 1e-6); !errors.Is(err, ErrNoSignChange) {
		t.Errorf("err = %v, want ErrNoSignChange", err)
	}
	if _, _, _, err := FindRoot(cubic, 2, 1, 1e-6); !errors.Is(err, ErrBadInput) {
		t.Errorf("err = %v, want ErrBadInput", err)
	}
	if _, _, _, err := FindRoot(cubic, 1, 2, 0); !errors.Is(err, ErrBadInput) {
		t.Errorf("err = %v, want ErrBadInput", err)
	}
}

func TestStepsFor(t *testing.T) {
	cases := []struct {
		a, b, tol float64
		n         int
	}{{0, 1, 1, 0}, {0, 1, 0.5, 1}, {0, 1, 0.3, 2}, {1, 2, 1e-6, 20}, {0, 2, 1e-3, 11}}
	for _, c := range cases {
		if got := StepsFor(c.a, c.b, c.tol); got != c.n {
			t.Errorf("StepsFor(%v, %v, %v) = %d, want %d", c.a, c.b, c.tol, got, c.n)
		}
	}
}
