package planes

import (
	"slices"
	"testing"
)

var singer = []struct {
	n    int
	base []int
}{
	{7, []int{0, 1, 3}},
	{13, []int{0, 1, 3, 9}},
	{21, []int{3, 6, 7, 12, 14}},
	{91, []int{0, 1, 3, 9, 27, 49, 56, 61, 77, 81}},
}

// The cyclic planes of the text and the exercises are projective planes (ex:plax-small-decks, ex:plax-order-four,
// exr:plax-thirteen, exr:plax-ninety-one).
func TestCyclicPlanes(t *testing.T) {
	for _, s := range singer {
		if !Cyclic(s.n, s.base).IsPlane() {
			t.Errorf("%d points: not a plane", s.n)
		}
	}
	if Cyclic(7, []int{0, 1, 2}).P1() {
		t.Error("0, 1, 2 modulo 7 is no deck")
	}
}

// The planes over the fields with at most 7 elements of prime order. For p = 7 there are 57 lines with 8 points.
func TestFieldPlanes(t *testing.T) {
	for _, p := range []int{2, 3, 5, 7} {
		g, _ := FieldPlane(p)
		if g.Points != p*p+p+1 || len(g.Lines) != g.Points || len(g.Lines[0]) != p+1 || !g.IsPlane() {
			t.Errorf("p = %d", p)
		}
	}
}

// The diameter and the girth of the graphs of Section 1.2: planes, the grid, the triangle and the polygon with 5 sides.
func TestDiameterGirth(t *testing.T) {
	grid := Geometry{9, [][]int{{0, 1, 2}, {3, 4, 5}, {6, 7, 8}, {0, 3, 6}, {1, 4, 7}, {2, 5, 8}}}
	for _, c := range []struct {
		g    Geometry
		d, h int
	}{
		{Cyclic(7, []int{0, 1, 3}), 3, 6},
		{Cyclic(21, singer[2].base), 3, 6},
		{grid, 4, 8},
		{Cyclic(3, []int{0, 1}), 3, 6},
		{Cyclic(5, []int{0, 1}), 5, 10},
	} {
		if d, h := c.g.DiameterGirth(); d != c.d || h != c.h {
			t.Errorf("%v: %d %d", c.g, d, h)
		}
	}
}

// The numbers of ex:plax-free-stages and exr:plax-stages.
func TestFreeStages(t *testing.T) {
	want := [][2]int{{4, 0}, {4, 6}, {7, 6}, {7, 9}, {13, 9}, {13, 33}, {295, 33}}
	g := Geometry{Points: 4}
	for n, w := range want {
		if g.Points != w[0] || len(g.Lines) != w[1] {
			t.Errorf("stage %d: %d points, %d lines", n, g.Points, len(g.Lines))
		}
		if 2*(g.Points+len(g.Lines))-g.Incidences() != 8 {
			t.Errorf("stage %d: %d incidences", n, g.Incidences())
		}
		if n+1 < len(want) {
			g = FreeStage(g, n)
		}
	}
	for _, line := range g.Lines { // stage 6: each of the 33 lines has at least three points
		if len(line) < 3 {
			t.Error("a line with two points")
		}
	}
}

// The plane over the field with p elements has p^2 - 1 elations with a given axis, and all have the order p
// (thm:plax-elation-group). The map of ex:plax-elation-three is one of them.
func TestElations(t *testing.T) {
	for _, p := range []int{2, 3, 5} {
		g, pts := FieldPlane(p)
		l := slices.Index(pts, [3]int{0, 0, 1}) // the line z = 0
		es := Elations(g, l)
		if len(es) != p*p-1 {
			t.Fatalf("p = %d: %d elations", p, len(es))
		}
		for _, f := range es {
			fixed, lines := g.Fixed(f)
			if len(fixed) != p+1 || len(lines) != p+1 {
				t.Errorf("p = %d: %d fixed points, %d fixed lines", p, len(fixed), len(lines))
			}
			h := slices.Clone(f)
			for k := 1; k < p; k++ {
				for i := range h {
					h[i] = f[h[i]]
				}
			}
			for i := range h {
				if h[i] != i {
					t.Fatalf("p = %d: an elation of another order", p)
				}
			}
		}
		if p == 3 {
			f := g.matrix(pts, p, [3][3]int{{1, 0, 1}, {0, 1, 0}, {0, 0, 1}})
			if !slices.ContainsFunc(es, func(e []int) bool { return slices.Equal(e, f) }) {
				t.Error("the elation of the example is missing")
			}
		}
	}
}

// matrix returns the map of the points of FieldPlane(p) given by a matrix.
func (g Geometry) matrix(pts [][3]int, p int, m [3][3]int) []int {
	f := make([]int, g.Points)
	for i, x := range pts {
		var y [3]int
		for r := range 3 {
			y[r] = (m[r][0]*x[0] + m[r][1]*x[1] + m[r][2]*x[2]) % p
		}
		f[i] = slices.IndexFunc(pts, func(z [3]int) bool {
			return (y[0]*z[1]-y[1]*z[0])%p == 0 && (y[0]*z[2]-y[2]*z[0])%p == 0 && (y[1]*z[2]-y[2]*z[1])%p == 0
		})
	}
	return f
}

// The elations of the Fano plane with the axis {0, 1, 3} (exr:plax-fano-elations).
func TestFanoElations(t *testing.T) {
	es := Elations(Cyclic(7, []int{0, 1, 3}), 0)
	want := [][]int{{0, 1, 6, 3, 5, 4, 2}, {0, 1, 4, 3, 2, 6, 5}, {0, 1, 5, 3, 6, 2, 4}}
	if !slices.EqualFunc(es, want, slices.Equal[[]int]) {
		t.Errorf("%v", es)
	}
}

// The classes of residues in the planes with 21 and 91 points are Baer subplanes (ex:plax-order-four,
// exr:plax-ninety-one): each is a plane, and each line contains one of its points or m + 1 of them.
func TestBaerSubplanes(t *testing.T) {
	for _, c := range []struct{ i, d, m int }{{2, 3, 2}, {3, 7, 3}} {
		g := Cyclic(singer[c.i].n, singer[c.i].base)
		for r := range c.d {
			var s []int
			for x := r; x < g.Points; x += c.d {
				s = append(s, x)
			}
			if h := g.Sub(s); !h.IsPlane() || h.Points != c.m*c.m+c.m+1 {
				t.Errorf("%d points, class %d", g.Points, r)
			}
			for _, line := range g.Lines {
				n := 0
				for _, x := range line {
					if slices.Contains(s, x) {
						n++
					}
				}
				if n != 1 && n != c.m+1 {
					t.Errorf("a line with %d points in the subplane", n)
				}
			}
		}
	}
}

// Multiplication by 2 on the Fano plane has the order 3, one fixed point and one fixed line (chk:plax-involutions).
func TestFanoDouble(t *testing.T) {
	g := Cyclic(7, []int{0, 1, 3})
	f := []int{0, 2, 4, 6, 1, 3, 5}
	pts, lines := g.Fixed(f)
	if !g.IsCollineation(f) || !slices.Equal(pts, []int{0}) || len(lines) != 1 || !slices.Equal(g.Lines[lines[0]], []int{1, 2, 4}) {
		t.Errorf("%v %v", pts, lines)
	}
}

// The linear space with six points and seven lines (exr:plax-six-seven), and a near-pencil that is no plane.
func TestLinearSpaces(t *testing.T) {
	g := Geometry{6, [][]int{{0, 1, 2}, {0, 3, 4}, {1, 3, 5}, {2, 4, 5}, {0, 5}, {1, 4}, {2, 3}}}
	if !g.P1() || g.P2() {
		t.Error("six points and seven lines")
	}
	n := Geometry{5, [][]int{{0, 1, 2, 3}, {0, 4}, {1, 4}, {2, 4}, {3, 4}}}
	if !n.P1() || !n.P2() || n.P3() {
		t.Error("near-pencil with five points")
	}
}
