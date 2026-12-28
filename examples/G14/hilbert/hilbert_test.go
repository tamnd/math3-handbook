package hilbert

import (
	"slices"
	"testing"

	monomial "github.com/tamnd/math3-handbook/examples/A7/hilbert"
)

// line returns the polynomial am+b.
func line(a, b int) Poly { return Interpolate([]int{b, a + b}) }

// TestGotzmann has the numbers of the section on the polynomials that occur.
func TestGotzmann(t *testing.T) {
	for _, c := range []struct {
		p     Poly
		terms []int
	}{
		{line(1, 1), []int{1}},
		{line(3, 1), []int{1, 1, 1, 0}},
		{line(3, 0), []int{1, 1, 1}},
		{line(2, 2), []int{1, 1, 0}},
		{line(4, 0), []int{1, 1, 1, 1, 0, 0}},
		{line(4, 1), []int{1, 1, 1, 1, 0, 0, 0}},
		{line(0, 5), []int{0, 0, 0, 0, 0}},
		{Interpolate([]int{1, 3, 6}), []int{2}},
	} {
		got, ok := c.p.Terms()
		if !ok || !slices.Equal(got, c.terms) || c.p.Gotzmann() != len(c.terms) {
			t.Errorf("%v: %v, want %v", c.p, got, c.terms)
		}
	}
	for _, p := range []Poly{line(0, -1), line(2, 0), line(3, -1), line(-1, 9), Interpolate([]int{1, 2, 5})} {
		if got := p.Gotzmann(); got != -1 {
			t.Errorf("%v has %d terms", p, got)
		}
	}
}

// TestCurves has d points on a line in P^2 and a plane curve of degree d in P^3. Both have the Gotzmann number d.
func TestCurves(t *testing.T) {
	for d := 1; d <= 9; d++ {
		points := []monomial.Monomial{{1, 0, 0}, {0, d, 0}}
		if p := Of(2, points); !slices.Equal(p, Poly{d}) || p.Gotzmann() != d || Start(2, points) != d-1 {
			t.Errorf("%d points: %v, %d, %d", d, p, p.Gotzmann(), Start(2, points))
		}
		plane := []monomial.Monomial{{1, 0, 0, 0}, {0, d, 0, 0}}
		want := line(d, 1-(d-1)*(d-2)/2)
		if p := Of(3, plane); !slices.Equal(p, want) || p.Gotzmann() != d {
			t.Errorf("degree %d: %v, want %v, %d", d, p, want, p.Gotzmann())
		}
	}
}

// ideals lists the ten ideals of the exercise, with n, the polynomial, the start and the Gotzmann number.
var ideals = []struct {
	name            string
	n               int
	gens            []monomial.Monomial
	p               Poly
	start, gotzmann int
}{
	{"x, y", 3, []monomial.Monomial{{1, 0, 0, 0}, {0, 1, 0, 0}}, line(1, 1), 0, 1},
	{"xz, xw, yz, yw", 3, []monomial.Monomial{{1, 0, 1, 0}, {1, 0, 0, 1}, {0, 1, 1, 0}, {0, 1, 0, 1}}, line(2, 2), 1, 3},
	{"xz, xw, yw", 3, []monomial.Monomial{{1, 0, 1, 0}, {1, 0, 0, 1}, {0, 1, 0, 1}}, line(3, 1), 0, 4},
	{"xx, xy, yy", 3, []monomial.Monomial{{2, 0, 0, 0}, {1, 1, 0, 0}, {0, 2, 0, 0}}, line(3, 1), 0, 4},
	{"x, yyyy", 3, []monomial.Monomial{{1, 0, 0, 0}, {0, 4, 0, 0}}, line(4, -2), 2, 4},
	{"xx, yy", 3, []monomial.Monomial{{2, 0, 0, 0}, {0, 2, 0, 0}}, line(4, 0), 1, 6},
	{"xy", 3, []monomial.Monomial{{1, 1, 0, 0}}, Interpolate([]int{1, 4, 9}), 0, 2},
	{"xy, xz, yz", 2, []monomial.Monomial{{1, 1, 0}, {1, 0, 1}, {0, 1, 1}}, Poly{3}, 1, 3},
	{"xx, xy", 2, []monomial.Monomial{{2, 0, 0}, {1, 1, 0}}, line(1, 2), 1, 2},
	{"xx, xy, xz", 2, []monomial.Monomial{{2, 0, 0}, {1, 1, 0}, {1, 0, 1}}, line(1, 1), 2, 1},
}

func TestIdeals(t *testing.T) {
	for _, c := range ideals {
		p, s := Of(c.n, c.gens), Start(c.n, c.gens)
		if !slices.Equal(p, c.p) || s != c.start || p.Gotzmann() != c.gotzmann {
			t.Errorf("%s: %v, %d, %d", c.name, p, s, p.Gotzmann())
		}
		for m := s; m < 12; m++ {
			if monomial.Function(c.n+1, c.gens, m) != p.At(m) {
				t.Errorf("%s: wrong value at %d", c.name, m)
			}
		}
	}
}
