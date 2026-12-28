package regularity

import (
	"fmt"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G14/projective"
)

// first returns h^1 of I(m) for m from low to high.
func first(c Curve, low, high int) []int {
	var out []int
	for m := low; m <= high; m++ {
		out = append(out, c.Ideal(m)[1])
	}
	return out
}

func TestRationalQuartic(t *testing.T) {
	c := Curve{0, 1, 3, 4}
	if got, want := first(c, -2, 5), []int{0, 0, 0, 1, 0, 0, 0, 0}; !slices.Equal(got, want) {
		t.Errorf("h^1 of the ideal: got %v, want %v", got, want)
	}
	for m, want := range map[int]int{1: 0, 2: 1, 3: 7, 4: 18} {
		if got := c.Ideal(m)[0]; got != want {
			t.Errorf("m = %d: %d forms vanish on the curve, want %d", m, got, want)
		}
	}
	if got := c.Regularity(); got != 3 {
		t.Errorf("regularity %d, want 3", got)
	}
}

// TestGaps compares the ranks with the formula m(d-2-m) of Section 4.1.
func TestGaps(t *testing.T) {
	for d := 3; d <= 9; d++ {
		c := Curve{0, 1, d - 1, d}
		if d == 3 {
			c = Curve{0, 1, 2, 3}
		}
		for m := -2; m <= d+1; m++ {
			want := 0
			if 0 <= m && m <= d-2 {
				want = m * (d - 2 - m)
			}
			if got := c.Ideal(m)[1]; got != want {
				t.Errorf("d = %d, m = %d: got %d, want %d", d, m, got, want)
			}
		}
		if got := c.Regularity(); got != d-1 {
			t.Errorf("d = %d: regularity %d, want %d", d, got, d-1)
		}
	}
}

func TestDegreeFiveAndSix(t *testing.T) {
	want := map[string][]int{ // h^1 of I(m) for m = 1, 2, 3 and the regularity
		"[0 1 2 5]": {0, 0, 0, 3},
		"[0 1 3 5]": {0, 0, 0, 3},
		"[0 1 4 5]": {2, 2, 0, 4},
		"[0 2 3 5]": {0, 0, 0, 3},
		"[0 1 2 6]": {0, 0, 0, 4},
		"[0 1 3 6]": {0, 0, 0, 4},
		"[0 1 4 6]": {1, 1, 0, 4},
		"[0 1 5 6]": {3, 4, 3, 5},
		"[0 2 3 6]": {0, 0, 0, 4},
	}
	curves := append(Curves(5), Curves(6)...)
	if len(curves) != len(want) {
		t.Errorf("%d curves, want %d", len(curves), len(want))
	}
	for _, c := range curves {
		name := fmt.Sprint([]int(c))
		if got := append(first(c, 1, 3), c.Regularity()); !slices.Equal(got, want[name]) {
			t.Errorf("%s: got %v, want %v", name, got, want[name])
		}
		if out := first(c, -3, 0); slices.Max(out) != 0 {
			t.Errorf("%s: h^1 is %v for m from -3 to 0", name, out)
		}
		if out := first(c, 4, 9); slices.Max(out) != 0 {
			t.Errorf("%s: h^1 is %v for m from 4 to 9", name, out)
		}
	}
}

// TestCharacteristic checks that the alternating sum of the numbers h^i(I(m)) is a polynomial of degree n in m.
func TestCharacteristic(t *testing.T) {
	for _, c := range append(Curves(6), Curve{0, 1, 3, 4}, Curve{0, 1, 2, 3, 4}, Curve{0, 2, 3}) {
		n := len(c) - 1
		var values []int
		for m := -5; m <= 5; m++ {
			values = append(values, projective.Characteristic(c.Ideal(m)))
		}
		for range n + 1 {
			for i := range len(values) - 1 {
				values[i] = values[i+1] - values[i]
			}
			values = values[:len(values)-1]
		}
		if slices.ContainsFunc(values, func(v int) bool { return v != 0 }) {
			t.Errorf("%v: the differences of order %d are %v", c, n+1, values)
		}
	}
}

func TestPlaneCurve(t *testing.T) {
	// The curve x_1^d = x_0^(d-1) x_2 of degree d in the plane has h^1(O) = (d-1)(d-2)/2 and regularity d.
	for d := 3; d <= 7; d++ {
		c := Curve{0, 1, d}
		if _, h1 := c.Line(0); h1 != (d-1)*(d-2)/2 {
			t.Errorf("d = %d: h^1(O_C) = %d", d, h1)
		}
		if got := c.Regularity(); got != d {
			t.Errorf("d = %d: regularity %d", d, got)
		}
	}
}

func TestFivePoints(t *testing.T) {
	general := [][]int{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}, {1, 1, 1}, {1, 1, 0}}
	line := [][]int{{1, 0, 0}, {1, 1, 0}, {1, 2, 0}, {1, 3, 0}, {1, 4, 0}}
	for _, p := range []int{2, 3, 5, 7} {
		for m, want := range []int{4, 2, 0, 0, 0} {
			if got := Points(p, general, m); got != want {
				t.Errorf("p = %d, m = %d: got %d, want %d", p, m, got, want)
			}
		}
	}
	for m, want := range []int{4, 3, 2, 1, 0, 0} {
		if got := Points(5, line, m); got != want {
			t.Errorf("points on a line, m = %d: got %d, want %d", m, got, want)
		}
	}
}
