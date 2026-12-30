package nerve

import "testing"

func TestCounts(t *testing.T) {
	for _, x := range []struct {
		g             Group
		all, nondegen []int
	}{
		{Cyclic(2), []int{1, 2, 4, 8, 16}, []int{1, 1, 1, 1, 1}},
		{Symmetric(), []int{1, 6, 36, 216}, []int{1, 5, 25, 125}},
	} {
		for n := range x.all {
			if a, b := len(x.g.Simplices(n)), x.g.Nondegenerate(n); a != x.all[n] || b != x.nondegen[n] {
				t.Errorf("dimension %d: %d and %d", n, a, b)
			}
		}
	}
}

// Each horn of dimension 1 has one filler for each group element, and each
// horn of dimension 2 to 4 has exactly one filler.
func TestHorns(t *testing.T) {
	for _, x := range []struct {
		g   Group
		top int
	}{{Cyclic(2), 4}, {Cyclic(3), 3}, {Symmetric(), 3}} {
		for k := range 2 {
			if h, a, b := x.g.Horns(1, k); h != 1 || a != len(x.g.Mul) || b != a {
				t.Errorf("dimension 1: %d %d %d", h, a, b)
			}
		}
		for n := 2; n <= x.top; n++ {
			want := 1
			for range n {
				want *= len(x.g.Mul)
			}
			for k := 0; k <= n; k++ {
				if h, a, b := x.g.Horns(n, k); h != want || a != 1 || b != 1 {
					t.Errorf("dimension %d, k = %d: %d %d %d", n, k, h, a, b)
				}
			}
		}
	}
}

// The three fillers of the exercise on S_3, with (1 2) as element 1 and
// (1 2 3) as element 4.
func TestThreeHorns(t *testing.T) {
	g := Symmetric()
	a, b := 1, 4
	want := []int{3, 3, 2}
	for _, s := range g.Simplices(2) {
		x, y, z := s[Edge{0, 1}], s[Edge{1, 2}], s[Edge{0, 2}]
		if x == a && z == b && y != want[0] || x == a && y == b && z != want[1] || z == a && y == b && x != want[2] {
			t.Error(x, y, z)
		}
	}
}
