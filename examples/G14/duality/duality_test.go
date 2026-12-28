package duality

import (
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G14/projective"
)

var (
	// planes are two planes in P^4 with one common point: x_0 = x_1 = 0 and x_2 = x_3 = 0.
	planes = [][]int{{1, 0, 1, 0, 0}, {1, 0, 0, 1, 0}, {0, 1, 1, 0, 0}, {0, 1, 0, 1, 0}}
	// axes are three lines of P^3 through one point.
	axes = [][]int{{1, 1, 0, 0}, {0, 1, 1, 0}, {1, 0, 1, 0}}
	// pentagon are five lines in P^4 that form a closed chain.
	pentagon = [][]int{{1, 1, 0, 0, 0}, {0, 1, 1, 0, 0}, {0, 0, 1, 1, 0}, {0, 0, 0, 1, 1}, {1, 0, 0, 0, 1}}
)

// TestQuartic compares h^i(O_C(m)) and h^(1-i)(O_C(1-m)) for a plane curve of degree 4.
func TestQuartic(t *testing.T) {
	want := map[int][]int{-2: {0, 10}, -1: {0, 6}, 0: {1, 3}, 1: {3, 1}, 2: {6, 0}, 3: {10, 0}, 4: {14, 0}}
	for m := -8; m <= 9; m++ {
		h, dual := projective.Intersection(2, []int{4}, m), projective.Intersection(2, []int{4}, 1-m)
		if h[0] != dual[1] || h[1] != dual[0] {
			t.Errorf("m = %d: %v and %v", m, h, dual)
		}
		if w, ok := want[m]; ok && !slices.Equal(h, w) {
			t.Errorf("m = %d: got %v, want %v", m, h, w)
		}
	}
	// The monomial curve x^4 = 0 has the same numbers.
	for m := -4; m <= 5; m++ {
		if got, want := Proj(5, m, [][]int{{4, 0, 0}})[:2], projective.Intersection(2, []int{4}, m); !slices.Equal(got, want) {
			t.Errorf("m = %d: got %v, want %v", m, got, want)
		}
	}
}

// TestPlanes finds h^1(O_X(-q)) = 1 for two planes with one common point.
func TestPlanes(t *testing.T) {
	for _, p := range []int{2, 3, 5} {
		for m := -5; m <= 2; m++ {
			h1 := 0
			if m < 0 {
				h1 = 1
			}
			h0 := max(0, (m+1)*(m+2)-1)
			if m < 0 {
				h0 = 0
			}
			want := []int{h0, h1, 2 * projective.Binomial(-m-1, 2), 0, 0}
			if got := Proj(p, m, planes); !slices.Equal(got, want) {
				t.Errorf("p = %d, m = %d: got %v, want %v", p, m, got, want)
			}
		}
	}
}

// TestDuality compares h^j(O_X(m)) with the dimension of Ext^(n-j)(A/I, A) in degree -m-n-1 for all j >= 1.
func TestDuality(t *testing.T) {
	ideals := [][][]int{planes, axes, pentagon, {{2, 0, 0}, {1, 1, 0}}, {{2, 0, 0, 0}, {1, 1, 0, 0}, {0, 2, 0, 0}}}
	for number, ideal := range ideals {
		n := len(ideal[0]) - 1
		for m := -5; m <= 3; m++ {
			h, ext := Proj(3, m, ideal), Ext(3, -m-n-1, ideal)
			for j := 1; j <= n; j++ {
				dual := 0
				if n-j < len(ext) {
					dual = ext[n-j]
				}
				if h[j] != dual {
					t.Errorf("ideal %d, m = %d, j = %d: %d and %d", number, m, j, h[j], dual)
				}
			}
		}
	}
}

// TestFiveIdeals finds the degrees i with Ext^i(A/I, A) not 0.
func TestFiveIdeals(t *testing.T) {
	for _, c := range []struct {
		name  string
		ideal [][]int
		codim int
		want  []int
	}{
		{"x^2, xy", [][]int{{2, 0}, {1, 1}}, 1, []int{1, 2}},
		{"x^2, xy, y^2", [][]int{{2, 0}, {1, 1}, {0, 2}}, 2, []int{2}},
		{"xy, yz, zx", [][]int{{1, 1, 0}, {0, 1, 1}, {1, 0, 1}}, 2, []int{2}},
		{"xz, xw, yz, yw", [][]int{{1, 0, 1, 0}, {1, 0, 0, 1}, {0, 1, 1, 0}, {0, 1, 0, 1}}, 2, []int{2, 3}},
		{"pentagon", pentagon, 3, []int{3}},
	} {
		found := map[int]bool{}
		for d := -6; d <= 3; d++ {
			for i, dim := range Ext(5, d, c.ideal) {
				found[i] = found[i] || dim > 0
			}
		}
		var got []int
		for i := range len(c.ideal) + 1 {
			if found[i] {
				got = append(got, i)
			}
		}
		if !slices.Equal(got, c.want) {
			t.Errorf("%s: Ext^i is not 0 for i in %v, want %v", c.name, got, c.want)
		}
		if CohenMacaulay(5, c.codim, c.ideal) != (len(c.want) == 1) {
			t.Errorf("%s: wrong answer of the test by Ext", c.name)
		}
	}
}

// TestProjectivePlane finds that the ring of the six-vertex projective plane is Cohen-Macaulay over F_3 but not over F_2.
func TestProjectivePlane(t *testing.T) {
	faces := map[[3]int]bool{}
	for _, f := range [][3]int{{0, 1, 2}, {0, 2, 3}, {0, 3, 4}, {0, 4, 5}, {0, 1, 5}, {1, 2, 4}, {2, 3, 5}, {1, 3, 4}, {2, 4, 5}, {1, 3, 5}} {
		faces[f] = true
	}
	var ideal [][]int
	for i := range 6 {
		for j := i + 1; j < 6; j++ {
			for k := j + 1; k < 6; k++ {
				if !faces[[3]int{i, j, k}] {
					g := make([]int, 6)
					g[i], g[j], g[k] = 1, 1, 1
					ideal = append(ideal, g)
				}
			}
		}
	}
	if len(ideal) != 10 {
		t.Fatalf("%d generators, want 10", len(ideal))
	}
	if !CohenMacaulay(3, 3, ideal) || CohenMacaulay(2, 3, ideal) {
		t.Error("the characteristic 2 must be the exception")
	}
}
