package pgroup

import (
	"fmt"
	"math/bits"
	"slices"
	"testing"
)

func signature(t Table, p int) string {
	return fmt.Sprint(t.Orders(), len(t.Center()), t.LowerCentral(), len(t.Frattini(p)))
}

// The 14 groups of order 16 are consistent, associative and pairwise different.
func TestOrderSixteen(t *testing.T) {
	seen := map[string]string{}
	// class, d(P), and the numbers of elements of order 2, 4, 8, 16
	want := map[string][6]int{
		"Z/2^4": {1, 1, 1, 2, 4, 8}, "Z/2^3 x Z/2^1": {1, 2, 3, 4, 8, 0},
		"Z/2^2 x Z/2^2": {1, 2, 3, 12, 0, 0}, "Z/2^2 x Z/2^1 x Z/2^1": {1, 3, 7, 8, 0, 0},
		"(Z/2)^4": {1, 4, 15, 0, 0, 0}, "D_4 x Z/2^1": {2, 3, 11, 4, 0, 0},
		"Q_8 x Z/2^1": {2, 3, 3, 12, 0, 0}, "D_4 o Z/4": {2, 3, 7, 8, 0, 0},
		"Z/4 : Z/4": {2, 2, 3, 12, 0, 0}, "M_16": {2, 2, 3, 4, 8, 0},
		"(Z/2)^2 : Z/4": {2, 2, 7, 8, 0, 0}, "D_8": {3, 2, 9, 2, 4, 0},
		"SD_16": {3, 2, 5, 6, 4, 0}, "Q_16": {3, 2, 1, 10, 4, 0},
	}
	groups := OrderSixteen()
	if len(groups) != 14 || len(want) != 14 {
		t.Fatal(len(groups), len(want))
	}
	for _, g := range groups {
		a := g.Table()
		if !g.Consistent() || !a.Associative() {
			t.Error(g.Name, "is not a group")
		}
		o := a.Orders()
		got := [6]int{len(a.LowerCentral()) - 1, 4 - bits.Len(uint(len(a.Frattini(2)))) + 1, o[2], o[4], o[8], o[16]}
		if got != want[g.Name] {
			t.Error(g.Name, got, want[g.Name])
		}
		s := signature(a, 2)
		if seen[s] != "" {
			t.Error(g.Name, "looks like", seen[s])
		}
		seen[s] = g.Name
	}
}

// The numbers of elements of order 2, the center and the lower central series
// of the nonabelian groups with a cyclic subgroup of index 2.
func TestCyclicIndexTwo(t *testing.T) {
	for n := 4; n <= 7; n++ {
		series := []int{1 << n}
		for k := n - 2; k >= 0; k-- {
			series = append(series, 1<<k)
		}
		for _, c := range []struct {
			g    *Group
			invo int
		}{{Dihedral(n), 1<<(n-1) + 1}, {Semidihedral(n), 1<<(n-2) + 1}, {Quaternion(n), 1}} {
			a := c.g.Table()
			if !c.g.Consistent() || a.Orders()[2] != c.invo || len(a.Center()) != 2 || !slices.Equal(a.LowerCentral(), series) {
				t.Error(c.g.Name, a.Orders(), a.Center(), a.LowerCentral())
			}
		}
		m := Modular(2, n)
		a := m.Table()
		if !m.Consistent() || a.Roots(2) != 4 || len(a.Center()) != 1<<(n-2) || !slices.Equal(a.LowerCentral(), []int{1 << n, 2, 1}) {
			t.Error(m.Name, a.Orders(), a.LowerCentral())
		}
	}
	for _, c := range [][2]int{{3, 3}, {3, 4}, {3, 5}, {5, 3}, {5, 4}} {
		m := Modular(c[0], c[1])
		a := m.Table()
		if !m.Consistent() || a.Roots(c[0]) != c[0]*c[0] || a.LowerCentral()[1] != c[0] {
			t.Error(m.Name, a.Orders(), a.LowerCentral())
		}
	}
}

// The product s r s r = 1 in D_8, as in the text.
func TestCollect(t *testing.T) {
	g := Dihedral(4)
	if fmt.Sprint(g.Power, g.Tail[1][0], g.Tail[2][0], g.Tail[3][0]) != "[[] [2] [3] []] [2 3] [3] []" {
		t.Fatal(g.Power, g.Tail)
	}
	if e := g.Collect([]int{0, 1, 0, 1}); !slices.Equal(e, []int{0, 0, 0, 0}) {
		t.Error(e)
	}
}

// Relations that do not fit together are found.
func TestInconsistent(t *testing.T) {
	g := New("bad", 2, 3)
	g.Power[0], g.Tail[1][0] = []int{1}, []int{2} // g_0^2 = g_1 must commute with g_0
	if g.Consistent() {
		t.Error("the relations do not define a group of order 8")
	}
}

// The numbers of solutions of x^2 = 1 are 2^2n + 2^n and 2^2n - 2^n.
func TestExtraspecial(t *testing.T) {
	for n := 1; n <= 4; n++ {
		plus := Extraspecial("plus", 2, n)
		minus := Extraspecial("minus", 2, n, 0, 1)
		for i, g := range []*Group{plus, minus} {
			roots := 0
			for k := range g.Size() {
				x := g.Elem(k)
				if g.Index(g.Mul(x, x)) == 0 {
					roots++
				}
			}
			if want := 1<<(2*n) + (1-2*i)*(1<<n); !g.Consistent() || roots != want {
				t.Error(n, g.Name, roots, want)
			}
		}
	}
	// Two planes of type Q give the group of type +.
	a := Extraspecial("Q o Q", 2, 2, 0, 1, 2, 3).Table()
	b := Extraspecial("D o D", 2, 2).Table()
	c := Extraspecial("D o Q", 2, 2, 0, 1).Table()
	if signature(a, 2) != signature(b, 2) || a.Roots(2) != 20 || c.Roots(2) != 12 || len(a.Center()) != 2 {
		t.Error(signature(a, 2), signature(b, 2), c.Roots(2))
	}
	// For p = 3 the exponent is 3 or 9.
	d := Extraspecial("U o U", 3, 2).Table()
	e := Extraspecial("M o M", 3, 2, 1, 3).Table()
	f := Extraspecial("M o U", 3, 2, 1).Table()
	if d.Roots(3) != 243 || signature(e, 3) != signature(f, 3) || e.Roots(3) != 81 {
		t.Error(d.Roots(3), signature(e, 3), signature(f, 3))
	}
}

// Sylow 2-subgroups of S_4 x S_4 and S_8, and their largest abelian subgroups.
func TestThompson(t *testing.T) {
	d4 := Dihedral(3).Table()
	if len(d4.LargestAbelian()) != 3 || len(d4.Thompson()) != 8 {
		t.Error("D_4", d4.LargestAbelian())
	}
	for _, g := range []*Group{Dihedral(4), Semidihedral(4), Quaternion(4)} {
		if a := g.Table(); len(a.LargestAbelian()) != 1 || len(a.Thompson()) != 8 {
			t.Error(g.Name)
		}
	}
	a, b := []int{1, 0, 2, 3, 4, 5, 6, 7}, []int{2, 3, 0, 1, 4, 5, 6, 7}
	a2, b2 := []int{0, 1, 2, 3, 5, 4, 6, 7}, []int{0, 1, 2, 3, 6, 7, 4, 5}
	c := []int{4, 5, 6, 7, 0, 1, 2, 3}
	base, w := FromPerms(a, b, a2, b2), FromPerms(a, b, c)
	if len(base) != 64 || len(base.LargestAbelian()) != 9 || len(base.Thompson()) != 64 {
		t.Error("D_4 x D_4", len(base), len(base.LargestAbelian()))
	}
	l := w.LargestAbelian()
	if len(w) != 128 || len(l) != 9 || len(l[0]) != 16 || len(w.Thompson()) != 64 {
		t.Error("D_4 wr S_2", len(w), len(l))
	}
	if !slices.Equal(w.LowerCentral(), []int{128, 16, 4, 2, 1}) || len(w.Frattini(2)) != 16 || len(w.Center()) != 2 {
		t.Error(w.LowerCentral(), len(w.Frattini(2)))
	}
	z := FromPerms([]int{1, 2, 0, 3, 4, 5, 6, 7, 8}, []int{3, 4, 5, 6, 7, 8, 0, 1, 2})
	if !slices.Equal(z.LowerCentral(), []int{81, 9, 3, 1}) {
		t.Error("Z/3 wr Z/3", z.LowerCentral())
	}
}

// The numbers of subspaces in Higman's proof against the numbers of groups of
// order 2^n.
func TestHigman(t *testing.T) {
	want := []string{"1", "2", "3", "4", "7", "20", "339", "23646", "8445532", "48675385828", "1773495872887972", "1057757010876089922270"}
	groups := []int64{1, 2, 5, 14, 51, 267, 2328, 56092, 10494213, 49487367289}
	for i, s := range want {
		h := Higman(2, i+1)
		if h.String() != s {
			t.Error(i+1, h)
		}
		if i < len(groups) && h.Int64() > groups[i] {
			t.Error("too many", i+1)
		}
		t.Log(i+1, h)
	}
	if s := Orbits(2, 10, 6).String(); s != "47595212443" {
		t.Error(s)
	}
	if s := GL(2, 6).String(); s != "20158709760" {
		t.Error(s)
	}
}
