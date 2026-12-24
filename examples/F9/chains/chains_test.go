package chains

import (
	"math/rand"
	"slices"
	"testing"
)

// family gives n different subsets of {0, ..., m-1} with k elements each.
func family(r *rand.Rand, n, m, k int) [][]int {
	var list [][]int
	for len(list) < n {
		a := r.Perm(m)[:k]
		slices.Sort(a)
		if !slices.ContainsFunc(list, func(b []int) bool { return slices.Equal(a, b) }) {
			list = append(list, a)
		}
	}
	return list
}

// TestRandom checks for random families that Find returns a Δ-system, and that it is not larger than the largest one.
func TestRandom(t *testing.T) {
	r := rand.New(rand.NewSource(7))
	for trial := 0; trial < 300; trial++ {
		k := 1 + r.Intn(4)
		f := family(r, 1+r.Intn(10*k), 12, k)
		found, best := Find(f), Largest(f)
		if !IsDeltaSystem(f, found) || !IsDeltaSystem(f, best) {
			t.Fatalf("no Δ-system: %v or %v in %v", found, best, f)
		}
		if len(found.Members) > len(best.Members) {
			t.Fatalf("Find has %d members, Largest has %d", len(found.Members), len(best.Members))
		}
		if len(f) > 0 && len(found.Members) == 0 {
			t.Fatal("empty system")
		}
	}
	// Sets of different sizes, with repetitions and with the empty set.
	mixed := [][]int{{}, {1, 2}, {1, 2}, {1}, {}, {1, 5, 9}, {1, 3}}
	if s := Find(mixed); !IsDeltaSystem(mixed, s) {
		t.Errorf("mixed: %v", s)
	}
}

// TestSizes checks the table of Section 7.9 on families of 3-element subsets of {0, ..., 19}.
func TestSizes(t *testing.T) {
	want := []struct{ n, found, largest int }{{10, 0, 0}, {20, 0, 0}, {40, 0, 0}, {80, 0, 0}, {160, 0, 0}}
	r := rand.New(rand.NewSource(1))
	all := family(r, 160, 20, 3)
	for _, w := range want {
		f := all[:w.n]
		s, b := Find(f), Largest(f)
		if len(s.Members) != w.found || len(b.Members) != w.largest {
			t.Errorf("n = %d: found %d %v, largest %d %v", w.n, len(s.Members), s.Root, len(b.Members), b.Root)
		}
	}
}

// TestExample checks the example of Section 7.9.
func TestExample(t *testing.T) {
	f := [][]int{{0, 2, 5}, {1, 3, 5}, {0, 2, 6}, {0, 4, 7}, {0, 2, 8}, {1, 2, 9}, {0, 2, 6, 11}, {0, 2, 10}}
	s := Find(f)
	t.Log(s)
	if !slices.Equal(s.Root, []int{0, 2}) || !slices.Equal(s.Members, []int{0, 2, 4, 7}) {
		t.Errorf("got %v", s)
	}
}

// TestSeven checks the exercise on the 35 subsets of a 7-element set with 3 elements.
func TestSeven(t *testing.T) {
	f := Subsets(7, 3)
	byRoot := map[int]int{}
	for i := range f {
		for j := range f[:i] {
			best := System{}
			root := Meet(f[i], f[j])
			extend(f, System{Root: root}, 0, &best)
			byRoot[len(root)] = max(byRoot[len(root)], len(best.Members))
		}
	}
	if len(f) != 35 || byRoot[0] != 2 || byRoot[1] != 3 || byRoot[2] != 5 {
		t.Errorf("%d sets, sizes by the root %v", len(f), byRoot)
	}
	if n := len(Largest(f).Members); n != 5 {
		t.Errorf("largest: %d", n)
	}
	if n := len(Find(f).Members); n != 5 {
		t.Errorf("found: %d", n)
	}
}

// TestNames checks the table of the cardinals in Section 7.9 and the worked examples of Sections 7.2, 7.4 and 7.7.
func TestNames(t *testing.T) {
	cards := []Aleph{{0, 0}, {0, 1}, {0, 2}, {0, 3}, {0, 4}, {1, 0}, {1, 1}, {1, 2}}
	rows := []struct {
		name string
		gap  Gap
		want []string
	}{
		{"Fn(w, w1)", Collapse(0, Aleph{0, 1}),
			[]string{"aleph_0", "-", "aleph_1", "aleph_2", "aleph_3", "aleph_omega", "aleph_omega+1", "aleph_omega+2"}},
		{"Fn(w1, w3, w1)", Collapse(1, Aleph{0, 3}),
			[]string{"aleph_0", "aleph_1", "-", "-", "aleph_2", "aleph_omega", "aleph_omega+1", "aleph_omega+2"}},
		{"Fn(w, w_w)", Collapse(0, Aleph{1, 0}),
			[]string{"aleph_0", "-", "-", "-", "-", "-", "aleph_1", "aleph_2"}},
		{"Fn(w1, w_w, w1)", Collapse(1, Aleph{1, 0}),
			[]string{"aleph_0", "aleph_1", "-", "-", "-", "-", "-", "aleph_2"}},
		{"Fn(w3 x w1, 2, w1), GCH", Gap{1, Aleph{0, 1}},
			[]string{"aleph_0", "aleph_1", "aleph_2", "aleph_3", "aleph_4", "aleph_omega", "aleph_omega+1", "aleph_omega+2"}},
		{"Fn(w3 x w1, 2, w1), c = aleph_2", Gap{1, Aleph{0, 2}},
			[]string{"aleph_0", "aleph_1", "-", "aleph_2", "aleph_3", "aleph_omega", "aleph_omega+1", "aleph_omega+2"}},
	}
	for _, r := range rows {
		for i, c := range cards {
			got := "-"
			if n, ok := r.gap.Name(c); ok {
				got = n.String()
			}
			if got != r.want[i] {
				t.Errorf("%s: %s is %s, want %s", r.name, c, got, r.want[i])
			}
		}
	}
	if n, ok := Collapse(0, Aleph{0, 1}).Name(Aleph{0, 4}); !ok || n != (Aleph{0, 3}) {
		t.Errorf("the fourth cardinal of the extension: %v", n)
	}
	if n, ok := Collapse(2, Aleph{1, 0}).Name(Aleph{2, 3}); !ok || n != (Aleph{1, 3}) {
		t.Errorf("above the gap by a limit: %v", n)
	}
}
