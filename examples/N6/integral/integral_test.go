package integral

import (
	"math"
	"math/big"
	"testing"
)

func r(a, b int64) *big.Rat { return big.NewRat(a, b) }

func iv(a, b int64) Interval { return Interval{r(a, 1), r(b, 1)} }

// The two forms of the text, with half-open intervals: 1_[0,2) + 2 * 1_[1,3) and its standard form.
func TestTwoForms(t *testing.T) {
	form := []Term{
		{C: r(1, 1), Set: []Interval{iv(0, 2)}},
		{C: r(2, 1), Set: []Interval{iv(1, 3)}},
	}
	if got := FormIntegral(form); got.Cmp(r(6, 1)) != 0 {
		t.Fatalf("form integral %v, want 6", got)
	}
	levels := Refine(form)
	want := [][2]int64{{1, 1}, {2, 1}, {3, 1}}
	if len(levels) != len(want) {
		t.Fatalf("got %d levels, want %d", len(levels), len(want))
	}
	for i, w := range want {
		if levels[i].Value.Cmp(r(w[0], 1)) != 0 || levels[i].Measure.Cmp(r(w[1], 1)) != 0 {
			t.Fatalf("level %d: %v on a set of measure %v", i, levels[i].Value, levels[i].Measure)
		}
	}
	if got := LevelIntegral(levels); got.Cmp(r(6, 1)) != 0 {
		t.Fatalf("level integral %v, want 6", got)
	}
}

// A form with rational ends, negative coefficients and sets of two pieces.
func TestRationalForm(t *testing.T) {
	form := []Term{
		{C: r(1, 2), Set: []Interval{{r(0, 1), r(1, 3)}, {r(1, 2), r(1, 1)}}},
		{C: r(-3, 4), Set: []Interval{{r(1, 4), r(3, 4)}}},
		{C: r(1, 3), Set: []Interval{{r(0, 1), r(1, 1)}}},
	}
	a, b := FormIntegral(form), LevelIntegral(Refine(form))
	if a.Cmp(b) != 0 {
		t.Fatalf("form %v, refinement %v", a, b)
	}
	// 1/2 * 5/6 - 3/4 * 1/2 + 1/3 = 5/12 - 3/8 + 1/3 = 3/8
	if a.Cmp(r(3, 8)) != 0 {
		t.Fatalf("integral %v, want 3/8", a)
	}
}

func si1() float64 {
	// Si(1) = sum (-1)^k / ((2k + 1) (2k + 1)!)
	s, fact := 0.0, 1.0
	for k := 0; k < 12; k++ {
		if k > 0 {
			fact *= float64(2*k) * float64(2*k+1)
		}
		term := 1 / (float64(2*k+1) * fact)
		if k%2 == 1 {
			term = -term
		}
		s += term
	}
	return s
}

func xsin(x float64) float64 { return x * math.Sin(1/x) }

func TestLevelSum(t *testing.T) {
	exact := 0.5*math.Sin(1) + 0.5*(math.Cos(1)-math.Pi/2+si1())
	if math.Abs(exact-0.37853) > 1e-4 {
		t.Fatalf("exact value %v", exact)
	}
	const m = 1 << 20
	riem := RiemannSum(xsin, m)
	if math.Abs(riem-exact) > 1e-5 {
		t.Fatalf("Riemann sum %v, exact %v", riem, exact)
	}
	for n := 2; n <= 16; n += 2 {
		leb := LebesgueSum(xsin, n, m)
		// The staircase is below f by less than 2^-n at each point.
		if d := riem - leb; d < 0 || d > math.Ldexp(1, -n) {
			t.Fatalf("n = %d: Riemann %v, Lebesgue %v", n, riem, leb)
		}
	}
}
