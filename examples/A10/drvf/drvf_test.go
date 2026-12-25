package drvf

import (
	"reflect"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A10/chcx"
)

func space(t *testing.T, n int, pairs ...[2]int) Space {
	t.Helper()
	s, err := NewSpace(n, pairs...)
	if err != nil {
		t.Fatal(err)
	}
	return s
}

func TestCircle(t *testing.T) {
	s := space(t, 4, [2]int{0, 2}, [2]int{1, 2}, [2]int{0, 3}, [2]int{1, 3})
	for _, p := range []int64{2, 3, 7} {
		if h := Cohomology(Constant(s), p); !reflect.DeepEqual(h, []int{1, 1}) {
			t.Errorf("p = %d: %v", p, h)
		}
	}
}

func TestSphere(t *testing.T) {
	// Two points on top of the circle give the suspension, with H^2.
	var pairs [][2]int
	for x := range 6 {
		for y := range x / 2 * 2 {
			pairs = append(pairs, [2]int{y, x})
		}
	}
	if h := Cohomology(Constant(space(t, 6, pairs...)), 5); !reflect.DeepEqual(h, []int{1, 0, 1}) {
		t.Error(h)
	}
}

func TestSierpinski(t *testing.T) {
	s := space(t, 2, [2]int{1, 0})
	if h := Cohomology(Constant(s), 2); !reflect.DeepEqual(h, []int{1, 0}) {
		t.Error(h)
	}
	// The kernel of the restriction to the point 1 lives at the closed point,
	// and the sheaf with the stalk at 1 only has no section and no H^1.
	f := Sheaf{Space: s, Dim: []int{0, 1}, Res: map[[2]int]chcx.Matrix{{0, 1}: chcx.Zero(1, 0)}}
	if h := Cohomology(f, 2); !reflect.DeepEqual(h, []int{0, 0}) {
		t.Error(h)
	}
}

// posets returns one space for each class of isomorphic orders on n points.
func posets(n int) []Space {
	var list []Space
	seen := make(map[string]bool)
	var pairs [][2]int
	for y := range n {
		for x := y + 1; x < n; x++ {
			pairs = append(pairs, [2]int{y, x})
		}
	}
	perms := permutations(n)
	for mask := range 1 << len(pairs) {
		var chosen [][2]int
		for i, p := range pairs {
			if mask>>i&1 == 1 {
				chosen = append(chosen, p)
			}
		}
		s, err := NewSpace(n, chosen...)
		if err != nil {
			continue
		}
		best := ""
		for _, g := range perms {
			code := make([]byte, 0, n*n)
			for y := range n {
				for x := range n {
					b := byte('0')
					if s.Less[g[y]][g[x]] {
						b = '1'
					}
					code = append(code, b)
				}
			}
			if best == "" || string(code) < best {
				best = string(code)
			}
		}
		if !seen[best] {
			seen[best] = true
			list = append(list, s)
		}
	}
	return list
}

func permutations(n int) [][]int {
	if n == 0 {
		return [][]int{{}}
	}
	var out [][]int
	for _, p := range permutations(n - 1) {
		for i := range n {
			out = append(out, slices.Insert(slices.Clone(p), i, n-1))
		}
	}
	return out
}

func components(s Space) int {
	mark, count := make([]bool, s.N), 0
	var visit func(x int)
	visit = func(x int) {
		mark[x] = true
		for y := range s.N {
			if !mark[y] && (s.Less[x][y] || s.Less[y][x]) {
				visit(y)
			}
		}
	}
	for x := range s.N {
		if !mark[x] {
			count++
			visit(x)
		}
	}
	return count
}

func TestSmallSpaces(t *testing.T) {
	for n, want := range map[int]int{1: 1, 2: 2, 3: 5, 4: 16} {
		list := posets(n)
		if len(list) != want {
			t.Errorf("%d points: %d spaces", n, len(list))
		}
		circles := 0
		for _, s := range list {
			h := Cohomology(Constant(s), 2)
			if h[0] != components(s) {
				t.Errorf("H^0 = %d for %v", h[0], s.Less)
			}
			for _, d := range h[1:] {
				circles += d
			}
			for x := range n {
				sky := Cohomology(Skyscraper(s, x), 2)
				if sky[0] != 1 || slices.Max(append(sky[1:], 0)) != 0 {
					t.Errorf("skyscraper at %d in %v: %v", x, s.Less, sky)
				}
			}
		}
		if n < 4 && circles != 0 || n == 4 && circles != 1 {
			t.Errorf("%d points: %d classes of positive degree", n, circles)
		}
	}
}

func TestShrinks(t *testing.T) {
	two := chcx.Matrix{{2}}
	got, err := Shrinks([]int{1, 1, 1, 1, 1}, []chcx.Matrix{two, two, two, two}, 1)
	if err != nil || !reflect.DeepEqual(got, []int{2, 3, 4}) {
		t.Error(got, err)
	}
	// Z^2 -> Z^2, (x, y) -> (x, 0): the image is constant after one step.
	e := chcx.Matrix{{1, 0}, {0, 0}}
	got, err = Shrinks([]int{2, 2, 2, 2}, []chcx.Matrix{e, e, e}, 0)
	if err != nil || !reflect.DeepEqual(got, []int{1}) {
		t.Error(got, err)
	}
}
