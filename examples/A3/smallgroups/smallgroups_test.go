package smallgroups

import (
	"testing"

	"github.com/tamnd/math3-handbook/examples/A3/products"
)

var orders = []int{1, 2, 3, 4, 4, 5, 6, 6, 7, 8, 8, 8, 8, 8, 9, 9, 10, 10, 11, 12, 12, 12, 12, 12, 13, 14, 14, 15}

func TestAll(t *testing.T) {
	all := All()
	if len(all) != 28 {
		t.Fatalf("%d groups, want 28", len(all))
	}
	for i, g := range all {
		if len(g.Table) != orders[i] || !products.Associative(g.Table) {
			t.Errorf("%s: order %d", g.Name, len(g.Table))
		}
	}
}

// TestPairwise checks that no two of the 28 groups are isomorphic, and
// that two groups of the same order always have different order profiles.
func TestPairwise(t *testing.T) {
	all := All()
	for i, g := range all {
		if Isomorphism(g.Table, g.Table) == nil {
			t.Errorf("%s: no isomorphism to itself", g.Name)
		}
		for _, h := range all[i+1:] {
			if Isomorphism(g.Table, h.Table) != nil {
				t.Errorf("%s and %s are isomorphic", g.Name, h.Name)
			}
			if len(g.Table) == len(h.Table) && ProfileString(Profile(g.Table)) == ProfileString(Profile(h.Table)) {
				t.Errorf("%s and %s have the same profile", g.Name, h.Name)
			}
		}
	}
}

func TestProfiles(t *testing.T) {
	want := map[string]string{
		"Z/4 x Z/2":       "1:1 2:3 4:4",
		"Z/2 x Z/2 x Z/2": "1:1 2:7",
		"D_4":             "1:1 2:5 4:2",
		"Q_8":             "1:1 2:1 4:6",
		"Z/2 x Z/6":       "1:1 2:3 3:2 6:6",
		"A_4":             "1:1 2:3 3:8",
		"D_6":             "1:1 2:7 3:2 6:2",
		"Dic_3":           "1:1 2:1 3:2 4:6 6:2",
	}
	for _, g := range All() {
		if w, ok := want[g.Name]; ok && ProfileString(Profile(g.Table)) != w {
			t.Errorf("%s: profile %s, want %s", g.Name, ProfileString(Profile(g.Table)), w)
		}
	}
}

// TestSixteen checks that Z/4 x Z/4 and Z/4 ⋊ Z/4 have the same order
// profile, and that they are not isomorphic.
func TestSixteen(t *testing.T) {
	a, b := Direct(Cyclic(4), Cyclic(4)), Twist(4, 4, 3)
	if ProfileString(Profile(a)) != "1:1 2:3 4:12" || ProfileString(Profile(b)) != "1:1 2:3 4:12" {
		t.Errorf("profiles %s and %s", ProfileString(Profile(a)), ProfileString(Profile(b)))
	}
	if Center(a) != 16 || Center(b) != 4 || Isomorphism(a, b) != nil {
		t.Errorf("centers %d and %d", Center(a), Center(b))
	}
}

// TestNamed checks the groups of the exercises: U(15) and U(16) are both
// Z/4 x Z/2, and the two groups of order 21.
func TestNamed(t *testing.T) {
	units := func(n int) [][]int {
		var us []int
		for a := 1; a < n; a++ {
			if gcd(a, n) == 1 {
				us = append(us, a)
			}
		}
		idx := map[int]int{}
		for i, a := range us {
			idx[a] = i
		}
		tab := make([][]int, len(us))
		for i, a := range us {
			tab[i] = make([]int, len(us))
			for j, b := range us {
				tab[i][j] = idx[a*b%n]
			}
		}
		return tab
	}
	z42 := Direct(Cyclic(4), Cyclic(2))
	for _, n := range []int{15, 16} {
		if Isomorphism(units(n), z42) == nil {
			t.Errorf("U(%d) is not Z/4 x Z/2", n)
		}
	}
	g21 := Twist(7, 3, 2)
	if Center(g21) != 1 || Isomorphism(g21, Cyclic(21)) != nil || Isomorphism(g21, Twist(7, 3, 4)) == nil {
		t.Errorf("order 21")
	}
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// TestReport prints the data of the table of the chapter.
func TestReport(t *testing.T) {
	for _, g := range All() {
		t.Logf("%-16s %2d  center %2d  subgroups %2d  %s", g.Name, len(g.Table), Center(g.Table), Subgroups(g.Table),
			ProfileString(Profile(g.Table)))
	}
}
