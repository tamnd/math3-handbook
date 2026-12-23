package density

import (
	"slices"
	"testing"
)

var (
	k4      = Complete(4, 2)
	k3      = Complete(3, 2)
	tetra   = Complete(4, 3)
	c4      = FromLists(4, 2, [][]int{{0, 1}, {1, 2}, {2, 3}, {3, 0}})
	octa    = FromLists(6, 2, [][]int{{0, 2}, {0, 3}, {0, 4}, {0, 5}, {1, 2}, {1, 3}, {1, 4}, {1, 5}, {2, 4}, {2, 5}, {3, 4}, {3, 5}})
	fanoLns = [][]int{{0, 1, 3}, {1, 2, 4}, {2, 3, 5}, {3, 4, 6}, {4, 5, 0}, {5, 6, 1}, {6, 0, 2}}
)

func TestExSmall(t *testing.T) {
	for _, c := range []struct {
		name string
		h    Hypergraph
		from int
		want []int
	}{
		{"K3", k3, 3, []int{2, 4, 6, 9, 12, 16}},
		{"K4", k4, 4, []int{5, 8, 12, 16}},
		{"C4", c4, 4, []int{4, 6, 7, 9}},
		{"octahedron", octa, 6, []int{13, 17}},
		{"tetrahedron", tetra, 4, []int{3, 7, 14, 23}},
	} {
		for i, w := range c.want {
			if got := Ex(c.from+i, c.h); got != w {
				t.Errorf("ex(%d, %s) = %d, want %d", c.from+i, c.name, got, w)
			}
		}
	}
}

func TestTuran(t *testing.T) {
	want := []int{3, 7, 14, 23, 36, 54, 75, 102, 136}
	for n := 4; n <= 12; n++ {
		h := Turan(n)
		if len(h.Edges) != want[n-4] {
			t.Errorf("Turan(%d) has %d edges, want %d", n, len(h.Edges), want[n-4])
		}
		if Contains(h, tetra) {
			t.Errorf("Turan(%d) contains a complete hypergraph on 4 vertices", n)
		}
	}
}

func TestAverage(t *testing.T) {
	for _, c := range []struct {
		ex, m, k int
		want     []int
	}{
		{5, 4, 2, []int{5, 8, 12, 16, 21, 27}},
		{2, 3, 2, []int{2, 4, 6, 9, 12}},
		{3, 4, 3, []int{3, 7, 14, 24, 38, 57}},
		{23, 7, 3, []int{23, 36, 54, 77}},
		{17, 7, 2, []int{17, 22, 28, 35}},
	} {
		if got := Average(c.ex, c.m, c.m+len(c.want)-1, c.k); !slices.Equal(got, c.want) {
			t.Errorf("Average(%d, %d) = %v, want %v", c.ex, c.m, got, c.want)
		}
	}
	u := Average(23, 7, 1000, 3)
	if d := float64(u[len(u)-1]) / float64(Binomial(1000, 3)); d >= 0.6260 || d <= 0.6259 {
		t.Errorf("the density bound for N = 1000 is %v", d)
	}
	for i, x := range Average(3, 4, 10000, 3) {
		if 3*x <= 2*Binomial(4+i, 3) {
			t.Fatalf("the chain from 3 is at most 2/3 for n = %d", 4+i)
		}
	}
}

func TestDeCaen(t *testing.T) {
	want := []int{3, 7, 15, 25, 40, 60}
	for n := 4; n <= 9; n++ {
		if got := DeCaen(n); got != want[n-4] {
			t.Errorf("DeCaen(%d) = %d, want %d", n, got, want[n-4])
		}
	}
}

func TestContains(t *testing.T) {
	fano := FromLists(7, 3, fanoLns)
	if Contains(fano, tetra) {
		t.Error("the Fano plane contains a complete hypergraph on 4 vertices")
	}
	if !Contains(Complete(7, 3), fano) {
		t.Error("the complete hypergraph on 7 vertices does not contain the Fano plane")
	}
	// All triples that meet both parts {0, 1, 2, 3} and {4, 5, 6, 7} contain no Fano plane.
	h := Hypergraph{N: 8, K: 3}
	for _, e := range Subsets(8, 3) {
		if e&15 != 0 && e&240 != 0 {
			h.Edges = append(h.Edges, e)
		}
	}
	if Contains(h, fano) {
		t.Error("the hypergraph with two parts contains the Fano plane")
	}
	if n := len(Copies(6, octa)); n != 15 {
		t.Errorf("%d octahedra in K6, want 15", n)
	}
}
