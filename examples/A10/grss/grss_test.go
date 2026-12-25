package grss

import (
	"reflect"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A10/chcx"
	"github.com/tamnd/math3-handbook/examples/A10/grco"
)

func groups(t *testing.T, c chcx.Complex) []chcx.Group {
	t.Helper()
	h, err := chcx.Cohomology(c)
	if err != nil {
		t.Fatal(err)
	}
	list := make([]chcx.Group, len(c.Dims))
	for i := range list {
		list[i] = h[i]
	}
	return list
}

func ranks(t *testing.T, c chcx.Complex) []int {
	t.Helper()
	var r []int
	for i, h := range groups(t, c) {
		if len(h.Torsion) > 0 {
			t.Fatalf("degree %d has torsion %v", i, h.Torsion)
		}
		r = append(r, h.Rank)
	}
	return r
}

func TestThreeArcs(t *testing.T) {
	c := Nerve(3, []uint{0b011, 0b101, 0b110})
	want := chcx.Matrix{{-1, 1, 0}, {-1, 0, 1}, {0, -1, 1}}
	if !chcx.Equal(c.Diff[0], want) {
		t.Errorf("the differential is %v", c.Diff[0])
	}
	if r := ranks(t, c); !reflect.DeepEqual(r, []int{1, 1}) {
		t.Errorf("the ranks are %v", r)
	}
}

func TestCovers(t *testing.T) {
	for _, x := range []struct {
		name   string
		n      int
		facets []uint
		want   []int
	}{
		{"one set", 1, []uint{1}, []int{1}},
		{"tetrahedron", 4, []uint{0b0111, 0b1011, 0b1101, 0b1110}, []int{1, 0, 1}},
		{"common point", 4, []uint{0b1111}, []int{1, 0, 0, 0}},
		{"two parts", 4, []uint{0b0011, 0b1100}, []int{2, 0}},
	} {
		if r := ranks(t, Nerve(x.n, x.facets)); !reflect.DeepEqual(r, x.want) {
			t.Errorf("%s: the ranks are %v", x.name, r)
		}
	}
}

// The six points of the triangulation of the projective plane give a cover
// whose Čech groups have torsion.
func TestProjectivePlane(t *testing.T) {
	var facets []uint
	for _, f := range [][3]int{
		{0, 1, 2}, {0, 2, 3}, {0, 3, 4}, {0, 4, 5}, {0, 5, 1},
		{1, 2, 4}, {2, 3, 5}, {3, 4, 1}, {4, 5, 2}, {5, 1, 3},
	} {
		facets = append(facets, 1<<f[0]|1<<f[1]|1<<f[2])
	}
	h := groups(t, Nerve(6, facets))
	if h[0].Rank != 1 || h[1].Rank != 0 || h[2].Rank != 0 ||
		!reflect.DeepEqual(h[2].Torsion, []int64{2}) {
		t.Errorf("the groups are %v", h)
	}
}

func order(h chcx.Group) int {
	if h.Rank > 0 {
		return 0
	}
	n := 1
	for _, d := range h.Torsion {
		n *= int(d)
	}
	return n
}

// The orders from the page are the orders from the bar complex.
func TestOrdersAgainstBarComplex(t *testing.T) {
	for _, u := range []int{1, 2} {
		page, err := Page(3, 2, u, 2)
		if err != nil {
			t.Fatal(err)
		}
		g := Semidirect(3, 2, u)
		h, err := grco.Cohomology(g, grco.Trivial(g), 2)
		if err != nil {
			t.Fatal(err)
		}
		for n, o := range Limit(page) {
			if order(h[n]) != o {
				t.Errorf("u = %d: degree %d has order %d, not %d", u, n, order(h[n]), o)
			}
		}
	}
}

// Over F_p the bar complex is faster. Here each H^n(G, Z) with n > 0 is
// finite and cyclic, so the dimension of H^n(G, F_p) is the number of the
// groups H^n(G, Z) and H^{n+1}(G, Z) with an element of order p. The group
// H^0(G, Z) = Z counts too.
func TestDimensionsAgainstBarComplex(t *testing.T) {
	for _, x := range []struct {
		m, n, u, top int
		primes       []int
	}{
		{3, 2, 2, 3, []int{2, 3}},
		{3, 2, 1, 3, []int{2, 3}},
		{5, 2, 4, 2, []int{2, 5}},
		{3, 4, 2, 2, []int{2, 3}},
		{4, 3, 1, 2, []int{2, 3}},
		{7, 3, 2, 1, []int{3, 7}},
	} {
		page, err := Page(x.m, x.n, x.u, x.top+1)
		if err != nil {
			t.Fatal(err)
		}
		g := Semidirect(x.m, x.n, x.u)
		if err := g.Check(); err != nil {
			t.Fatal(err)
		}
		limit := Limit(page)
		for _, p := range x.primes {
			dim := grco.Dimensions(g, grco.Trivial(g), x.top, int64(p))
			for n, d := range dim {
				want := 0
				if limit[n]%p == 0 {
					want++
				}
				if limit[n+1]%p == 0 {
					want++
				}
				if d != want {
					t.Errorf("%v: the dimension in degree %d over F_%d is %d, not %d", x, n, p, d, want)
				}
			}
		}
	}
}

func TestLimits(t *testing.T) {
	for _, x := range []struct {
		m, n, u int
		want    []int
	}{
		{3, 2, 2, []int{0, 1, 2, 1, 6, 1, 2, 1, 6}},
		{7, 2, 6, []int{0, 1, 2, 1, 14, 1, 2, 1, 14}},
		{5, 4, 2, []int{0, 1, 4, 1, 4, 1, 4, 1, 20}},
		{7, 3, 2, []int{0, 1, 3, 1, 3, 1, 21, 1, 3}},
	} {
		page, err := Page(x.m, x.n, x.u, 8)
		if err != nil {
			t.Fatal(err)
		}
		if got := Limit(page); !reflect.DeepEqual(got, x.want) {
			t.Errorf("(%d, %d, %d): %v", x.m, x.n, x.u, got)
		}
		for p := 1; p <= 8; p++ {
			for q := 1; q <= 8; q++ {
				if page[p][q] != 1 {
					t.Errorf("the place (%d, %d) is not 0", p, q)
				}
			}
		}
	}
	for _, x := range [][3]int{{4, 2, 1}, {5, 2, 2}} {
		if _, err := Page(x[0], x[1], x[2], 2); err == nil {
			t.Errorf("%v has no error", x)
		}
	}
}

// The dimensions of the exercise on S_3.
func TestSymmetricGroup(t *testing.T) {
	g := Semidirect(3, 2, 2)
	for _, x := range []struct {
		p    int64
		want []int
	}{{2, []int{1, 1, 1, 1}}, {3, []int{1, 0, 0, 1}}} {
		if d := grco.Dimensions(g, grco.Trivial(g), 3, x.p); !reflect.DeepEqual(d, x.want) {
			t.Errorf("over F_%d: %v", x.p, d)
		}
	}
}
