package cad

import (
	"math/big"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F8/rcf"
)

var p = rcf.P

// circle returns (x - a)^2 + y^2 - 1.
func circle(a int64) Poly2 { return Poly2{p(a*a-1, -2*a, 1), p(), p(1)} }

func zero(s []int) bool { return s[0] == 0 }

func TestCounts(t *testing.T) {
	for _, c := range []struct {
		name string
		ps   []Poly2
		want []int
	}{
		{"no polynomial", nil, []int{1}},
		{"circle", []Poly2{circle(0)}, []int{1, 3, 5, 3, 1}},
		{"y^2 = x^3 - x", []Poly2{{p(0, 1, 0, -1), p(), p(1)}}, []int{1, 3, 5, 3, 1, 3, 5}},
		{"two crossing lines", []Poly2{{p(0, -1), p(1)}, {p(0, 1), p(1)}}, []int{5, 3, 5}},
		{"two parallel lines", []Poly2{{p(), p(1)}, {p(-1), p(1)}}, []int{5}},
		{"vertical and horizontal line", []Poly2{{p(0, 1)}, {p(), p(1)}}, []int{3, 3, 3}},
		{"x (y - 1)", []Poly2{{p(0, -1), p(0, 1)}}, []int{3, 3, 3}},
		{"hyperbola xy = 1", []Poly2{{p(-1), p(0, 1)}}, []int{3, 1, 3}},
		{"y^2 = x^2 - 2, irrational cuts", []Poly2{{p(2, 0, -1), p(), p(1)}}, []int{5, 3, 1, 3, 5}},
		{"a cut from roots that are not real", []Poly2{{p(1), p(), p(1)}, {p(1, 1), p(), p(1)}}, []int{5, 3, 1, 1, 1}},
		{"a square", []Poly2{circle(0).mul(circle(0))}, []int{1, 3, 5, 3, 1}},
		{"y^3 - 3y - x", []Poly2{{p(0, -1), p(-3), p(), p(1)}}, []int{3, 5, 7, 5, 3}},
	} {
		if got := Counts(Decompose(c.ps)); !slices.Equal(got, c.want) {
			t.Errorf("%s: %v, want %v", c.name, got, c.want)
		}
	}
}

func TestTwoCircles(t *testing.T) {
	// region circles
	for d, want := range map[int64][]int{
		1: {1, 3, 5, 7, 9, 5, 9, 7, 5, 3, 1},
		2: {1, 3, 5, 3, 5, 3, 1},
		3: {1, 3, 5, 3, 1, 1, 1, 3, 5, 3, 1},
	} {
		got := Counts(Decompose([]Poly2{circle(0), circle(d)}))
		if !slices.Equal(got, want) {
			t.Errorf("d = %d: %v, want %v", d, got, want)
		}
	}
	// endregion
}

func TestEuler(t *testing.T) {
	disc := func(s []int) bool { return s[0] <= 0 }
	open := func(s []int) bool { return s[0] < 0 }
	c := Decompose([]Poly2{circle(0)})
	for _, k := range []struct {
		name string
		in   func([]int) bool
		want int
	}{{"circle", zero, 0}, {"closed disc", disc, 1}, {"open disc", open, 1}} {
		if got := Euler(c, k.in); got != k.want {
			t.Errorf("%s: %d, want %d", k.name, got, k.want)
		}
	}
	if got := Euler(Decompose([]Poly2{{p(0, 1, 0, -1), p(), p(1)}}), zero); got != -1 {
		t.Errorf("cubic curve: %d, want -1", got)
	}
	two := Decompose([]Poly2{circle(0), circle(1)})
	if got := Euler(two, func(s []int) bool { return s[0]*s[1] == 0 }); got != -2 {
		t.Errorf("two circles: %d, want -2", got)
	}
	if got := Euler(two, func([]int) bool { return true }); got != 1 {
		t.Errorf("plane: %d, want 1", got)
	}
}

// The second decomposition of the disc, with one more cut at x = 0: the input
// has the polynomial x too.
func TestDiscWithCut(t *testing.T) {
	c := Decompose([]Poly2{circle(0), {p(0, 1)}})
	n := [3]int{}
	for _, k := range c {
		for _, z := range k.Cells {
			if z.Signs[0] <= 0 {
				n[z.Dim]++
			}
		}
	}
	if n != [3]int{4, 5, 2} {
		t.Errorf("cells of the disc %v, want [4 5 2]", n)
	}
}

// The signs at an irrational cut: over x = sqrt 2 the curves y^2 = x^2 - 2 and
// y (x^2 - 2) = 0 and y = 0.
func TestIrrationalSigns(t *testing.T) {
	c := Decompose([]Poly2{{p(2, 0, -1), p(), p(1)}, {p(), p(-2, 0, 1)}})
	last := c[len(c)-2]
	want := [][]int{{1, 0}, {0, 0}, {1, 0}}
	for i, z := range last.Cells {
		if !slices.Equal(z.Signs, want[i]) {
			t.Errorf("cell %d: signs %v, want %v", i, z.Signs, want[i])
		}
	}
	if last.X.Sign(p(-2, 0, 1)) != 0 || last.X.Sign(rcf.FromRats(big.NewRat(-141421, 100000), big.NewRat(1, 1))) != 1 {
		t.Error("the cut is not the square root of 2")
	}
}

// The resultant of y^2 + bx + c and its derivative at sample values is -disc.
func TestResultant(t *testing.T) {
	// f = y^2 + x y + 3, f' = 2y + x: resultant 12 - x^2.
	f := Poly2{p(3), p(0, 1), p(1)}
	if got := Resultant(f, f.deriv()).String(); got != "-x^2 + 12" {
		t.Errorf("resultant %s", got)
	}
}
