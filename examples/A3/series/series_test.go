package series

import (
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A3/cayley"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
	"github.com/tamnd/math3-handbook/examples/A3/subgroups"
)

// table returns the Cayley table of the permutation group with the given
// generators, written in cycle notation on the points 1, ..., n.
func table(n int, gens ...string) [][]int {
	ps := make([]perm.Perm, len(gens))
	for i, s := range gens {
		ps[i] = perm.MustParse(s, n)
	}
	return cayley.Closure(perm.Identity(n), ps, perm.Mul, perm.Perm.Key).Table()
}

// cyclic returns the table of Z/n under addition.
func cyclic(n int) [][]int {
	t := make([][]int, n)
	for a := range t {
		t[a] = make([]int, n)
		for b := range t[a] {
			t[a][b] = (a + b) % n
		}
	}
	return t
}

func q8() [][]int {
	gens := []subgroups.Q{{Sign: 1, Unit: 'i'}, {Sign: 1, Unit: 'j'}}
	return cayley.Closure(subgroups.Q{Sign: 1, Unit: '1'}, gens, subgroups.QMul, subgroups.Q.Key).Table()
}

// sorted returns the factor orders in increasing order.
func sorted(f []int) []int {
	g := slices.Clone(f)
	slices.Sort(g)
	return g
}

func TestFactors(t *testing.T) {
	cases := []struct {
		name    string
		t       [][]int
		factors []int // sorted orders of the composition factors
		count   int   // number of composition series
	}{
		{"Z/12", cyclic(12), []int{2, 2, 3}, 3},
		{"Z/60", cyclic(60), []int{2, 2, 3, 5}, 12},
		{"Z/24", cyclic(24), []int{2, 2, 2, 3}, 4},
		{"S_4", table(4, "(1 2)", "(1 2 3 4)"), []int{2, 2, 2, 3}, 3},
		{"D_6", table(6, "(1 2 3 4 5 6)", "(1 6)(2 5)(3 4)"), []int{2, 2, 3}, 4},
		{"Q_8", q8(), []int{2, 2, 2}, 3},
		{"A_5", table(5, "(1 2 3)", "(1 2 3 4 5)"), []int{60}, 1},
	}
	for _, c := range cases {
		s := Composition(c.t)
		if len(s[0]) != len(c.t) || len(s[len(s)-1]) != 1 {
			t.Errorf("%s: the series does not run from G to {e}", c.name)
		}
		if got := sorted(FactorOrders(s)); !slices.Equal(got, c.factors) {
			t.Errorf("%s: factors %v, want %v", c.name, got, c.factors)
		}
		all := AllComposition(c.t)
		for _, s := range all {
			if got := sorted(FactorOrders(s)); !slices.Equal(got, c.factors) {
				t.Errorf("%s: a series has factors %v, want %v", c.name, got, c.factors)
			}
		}
		if c.count > 0 && len(all) != c.count {
			t.Errorf("%s: %d composition series, want %d", c.name, len(all), c.count)
		}
	}
}

func TestS4Series(t *testing.T) {
	g := table(4, "(1 2)", "(1 2 3 4)")
	got := FactorOrders(Composition(g))
	if !slices.Equal(got, []int{2, 3, 2, 2}) {
		t.Errorf("S_4: factors in order %v, want [2 3 2 2]", got)
	}
}

func TestMaximalNormal(t *testing.T) {
	g := table(4, "(1 2)", "(1 2 3 4)")
	subs := subgroups.All(g)
	whole := subs[len(subs)-1]
	m := MaximalNormal(g, subs, whole)
	if len(m) != 1 || len(m[0]) != 12 {
		t.Errorf("S_4: maximal normal subgroups %v, want A_4 only", m)
	}
	a4 := m[0]
	m = MaximalNormal(g, subs, a4)
	if len(m) != 1 || len(m[0]) != 4 {
		t.Errorf("A_4: maximal normal subgroups %v, want V only", m)
	}
	m = MaximalNormal(g, subs, m[0])
	if len(m) != 3 {
		t.Errorf("V: %d maximal normal subgroups, want 3", len(m))
	}
	z := cyclic(60)
	zs := subgroups.All(z)
	if got := len(MaximalNormal(z, zs, zs[len(zs)-1])); got != 3 {
		t.Errorf("Z/60: %d maximal subgroups, want 3 (one for each prime)", got)
	}
}
