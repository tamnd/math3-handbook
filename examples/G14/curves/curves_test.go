package curves

import (
	"slices"
	"testing"
)

func dimensions(c Curve, from, to int) []int {
	var out []int
	for n := from; n <= to; n++ {
		out = append(out, c.Dimension(n))
	}
	return out
}

func TestOpening(t *testing.T) {
	for _, p := range []int{3, 7, 11, 13} {
		c := Curve{p, 2, []int{1, 0, 0, 0, 0, 1}} // y^2 = x^5 + 1
		if !c.Smooth() {
			t.Errorf("p = %d: the curve is smooth", p)
		}
		if got, want := dimensions(c, -1, 8), []int{0, 1, 1, 2, 2, 3, 4, 5, 6, 7}; !slices.Equal(got, want) {
			t.Errorf("p = %d: dimensions %v, want %v", p, got, want)
		}
		if got, want := c.Gaps(), []int{1, 3}; !slices.Equal(got, want) {
			t.Errorf("p = %d: gaps %v, want %v", p, got, want)
		}
	}
	for _, p := range []int{2, 5} {
		if (Curve{p, 2, []int{1, 0, 0, 0, 0, 1}}).Smooth() {
			t.Errorf("p = %d: the curve is not smooth", p)
		}
	}
	if got, want := (Curve{3, 2, []int{1, 0, 0, 0, 0, 0, 0, 1}}).Gaps(), []int{1, 3, 5}; !slices.Equal(got, want) {
		t.Errorf("y^2 = x^7 + 1: gaps %v, want %v", got, want)
	}
}

// TestRiemannRoch checks dim L(nP) - dim L((2g-2-n)P) = n + 1 - g. Here (2g-2)P is a canonical divisor.
func TestRiemannRoch(t *testing.T) {
	for _, c := range []Curve{
		{7, 2, []int{1, 1, 0, 1}},
		{7, 2, []int{1, 0, 0, 0, 0, 1}},
		{7, 3, []int{1, 0, 0, 0, 1}},
		{11, 3, []int{1, 0, 0, 0, 0, 1}},
		{11, 4, []int{1, 0, 0, 0, 0, 1}},
	} {
		if !c.Smooth() {
			t.Errorf("%v is smooth", c)
		}
		g := len(c.Gaps())
		if want := (c.A - 1) * (len(c.F) - 2) / 2; g != want {
			t.Errorf("%v: %d gaps, want %d", c, g, want)
		}
		for n := -3; n <= 2*g+3; n++ {
			if got, want := c.Dimension(n)-c.Dimension(2*g-2-n), n+1-g; got != want {
				t.Errorf("%v, n = %d: difference %d, want %d", c, n, got, want)
			}
		}
	}
}

func TestArtinSchreier(t *testing.T) {
	for _, row := range [][4]int{{2, 3, 1, 4}, {2, 5, 2, 6}, {3, 2, 1, 6}, {3, 4, 3, 10}, {5, 2, 2, 12}} {
		p, m := row[0], row[1]
		g, d := ArtinSchreier(p, m)
		if g != row[2] || d != row[3] {
			t.Errorf("(p, m) = (%d, %d): genus %d and different %d, want %d and %d", p, m, g, d, row[2], row[3])
		}
		if g != (p-1)*(m-1)/2 || d != (p-1)*(m+1) {
			t.Errorf("(p, m) = (%d, %d): the formulas give other values", p, m)
		}
	}
}

func TestField(t *testing.T) {
	for _, q := range [][2]int{{2, 3}, {3, 2}, {3, 3}, {5, 2}, {7, 1}} {
		f := NewField(q[0], q[1])
		for a := 1; a < f.Order; a++ {
			if f.Power(a, f.Order-1) != 1 {
				t.Errorf("q = %d: the order of %d does not divide q - 1", f.Order, a)
			}
			for b := range f.Order {
				if f.Mul(a, f.Add(b, 1)) != f.Add(f.Mul(a, b), a) {
					t.Errorf("q = %d: the distributive law fails for %d, %d", f.Order, a, b)
				}
			}
		}
	}
}

func TestPoints(t *testing.T) {
	for n, want := range []int{4, 28, 28, 28} {
		if got := NewField(3, n+1).Points(1, 4); got != want {
			t.Errorf("y^3 + y = x^4 over the field of order 3^%d: %d points, want %d", n+1, got, want)
		}
	}
	// y^q + y = x^(q+1) has q^3 + 1 points over the field of order q^2.
	for _, p := range []int{2, 3, 5} {
		if got := NewField(p, 2).Points(1, p+1); got != p*p*p+1 {
			t.Errorf("p = %d: %d points", p, got)
		}
	}
}
