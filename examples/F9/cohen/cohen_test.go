package cohen

import (
	"fmt"
	"testing"
)

func isDelta(sets []Set) bool {
	if len(sets) < 2 {
		return true
	}
	root := sets[0] & sets[1]
	for i, a := range sets {
		for _, b := range sets[i+1:] {
			if a == b || a&b != root {
				return false
			}
		}
	}
	return true
}

func TestDelta(t *testing.T) {
	path := []Set{Of(1, 2), Of(2, 3), Of(3, 4), Of(4, 5), Of(5, 6), Of(6, 7), Of(7, 8)}
	chain := []Set{Of(0), Of(0, 1), Of(0, 1, 2), Of(0, 1, 2, 3), Of(0, 1, 2, 3, 4)}
	for _, c := range []struct {
		name   string
		family []Set
		k      int
		want   bool
	}{
		{"seven pairs on a path", path, 3, true},
		{"seven pairs on a path, four members", path, 4, true},
		{"seven pairs on a path, five members", path, 5, false},
		{"two triangles", Triangles(), 3, false},
		{"two triangles, two members", Triangles(), 2, true},
		{"a chain", chain, 3, false},
		{"twenty triples", Twenty(), 3, false},
		{"twenty triples and one more", append(Twenty(), Of(0, 6, 12)), 3, true},
		{"six triples of the check", []Set{Of(1, 2, 3), Of(1, 2, 4), Of(1, 3, 4), Of(1, 5, 6), Of(2, 3, 7), Of(1, 7, 8)}, 3, true},
		{"empty family", nil, 2, false},
	} {
		got, ok := Delta(c.family, c.k)
		if ok != c.want {
			t.Errorf("%s: found %v, want %v", c.name, ok, c.want)
		}
		if ok && (len(got) != c.k || !isDelta(got)) {
			t.Errorf("%s: %v is not a Δ-system of %d members", c.name, got, c.k)
		}
	}
}

func TestSixPairsAndNotSeven(t *testing.T) {
	if FreePairFamilies(6) == 0 {
		t.Errorf("no family of six pairs found")
	}
	if n := FreePairFamilies(7); n != 0 {
		t.Errorf("%d families of seven pairs without a Δ-system, want none", n)
	}
}

func TestTwenty(t *testing.T) {
	family := Twenty()
	if len(family) != 20 {
		t.Fatalf("%d triples, want 20", len(family))
	}
	for i, s := range family {
		if s.Size() != 3 {
			t.Errorf("set %d has %d points, want 3", i, s.Size())
		}
		if contains(family[:i], s) {
			t.Errorf("set %d occurs twice", i)
		}
	}
	for _, pair := range Subsets(6, 2) {
		n := 0
		for _, s := range family[:10] {
			if s&pair == pair {
				n++
			}
		}
		if n != 2 {
			t.Errorf("the pair %b is in %d triples, want 2", pair, n)
		}
	}
	for _, s := range Subsets(13, 3) {
		if !contains(family, s) && fits(family, s) {
			t.Errorf("the triple %b can be added", s)
		}
	}
}

func TestLargest(t *testing.T) {
	for _, c := range []struct{ points, size, want int }{
		{3, 2, 3}, {4, 2, 4}, {5, 2, 5}, {6, 2, 6}, {7, 2, 6},
		{4, 3, 4}, {5, 3, 6}, {6, 3, 10},
	} {
		family := Largest(c.points, c.size)
		if len(family) != c.want {
			t.Errorf("%d points, sets of size %d: %d members, want %d", c.points, c.size, len(family), c.want)
		}
		if _, ok := Delta(family, 3); ok {
			t.Errorf("%d points, sets of size %d: the family has a Δ-system", c.points, c.size)
		}
	}
}

func TestSeparating(t *testing.T) {
	for _, c := range []struct{ n, m int }{{2, 1}, {2, 2}, {2, 3}, {2, 4}, {3, 1}, {3, 2}, {3, 3}, {4, 2}} {
		var separating, all int64
		Conditions(c.n, c.m, func(p [][]int) {
			all++
			if Differ(p, 0, 1) {
				separating++
			}
		})
		s, a := Separating(c.n, c.m)
		if s.Int64() != separating || a.Int64() != all {
			t.Errorf("n = %d, m = %d: formula %v of %v, count %d of %d", c.n, c.m, s, a, separating, all)
		}
	}
}

func ExampleSeparating() {
	for _, m := range []int{1, 2, 10} {
		s, a := Separating(2, m)
		x, _ := s.Float64()
		y, _ := a.Float64()
		fmt.Printf("%d columns: %v of %v, %.3f\n", m, s, a, x/y)
	}
	// Output:
	// 1 columns: 2 of 9, 0.222
	// 2 columns: 32 of 81, 0.395
	// 10 columns: 3204309152 of 3486784401, 0.919
}

func ExampleAllDiffer() {
	for _, m := range []int{1, 2, 3, 4} {
		fmt.Println(m, AllDiffer(3, m))
	}
	// Output:
	// 1 0
	// 2 48
	// 3 3264
	// 4 147936
}
