package levels

import (
	"math/rand/v2"
	"testing"
)

// The four groupoids of the figure of Section 5.5, with their levels.
var figure = []struct {
	g     Groupoid
	level int
}{
	{Groupoid{{1, Cyclic(1)}}, -2},
	{Groupoid{}, -1},
	{Groupoid{{2, Cyclic(1)}, {1, Cyclic(1)}}, 0},
	{Groupoid{{1, Cyclic(2)}}, 1},
}

func TestFigure(t *testing.T) {
	for i, f := range figure {
		if l := f.g.Level(); l != f.level {
			t.Errorf("groupoid %d: level %d, want %d", i, l, f.level)
		}
	}
}

func TestProductWithEmpty(t *testing.T) {
	for i, f := range figure {
		if l := Product(f.g, Groupoid{}).Level(); l != -1 {
			t.Errorf("groupoid %d times the empty groupoid: level %d, want -1", i, l)
		}
	}
}

// random returns a groupoid with 0 to 3 components. A loop group is Z/1, Z/2, Z/3 or Z/2 x Z/2.
func random(r *rand.Rand) Groupoid {
	groups := [][][]int{Cyclic(1), Cyclic(2), Cyclic(3), ProductGroup(Cyclic(2), Cyclic(2))}
	g := Groupoid{}
	for range r.IntN(4) {
		g = append(g, Component{1 + r.IntN(3), groups[r.IntN(len(groups))]})
	}
	return g
}

func TestProductRule(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 2026))
	for range 1000 {
		g, h := random(r), random(r)
		p := Product(g, h)
		want := max(g.Level(), h.Level())
		if len(g) == 0 || len(h) == 0 {
			want = -1
		}
		if l := p.Level(); l != want {
			t.Fatalf("levels %d and %d: product level %d, want %d", g.Level(), h.Level(), l, want)
		}
		if len(p) != len(g)*len(h) {
			t.Fatalf("%d components, want %d", len(p), len(g)*len(h))
		}
		for _, c := range p {
			if c.Objects < 1 || !IsGroup(c.Group) {
				t.Fatalf("a component of the product is not valid")
			}
		}
	}
}

func TestGroups(t *testing.T) {
	for n := 1; n <= 6; n++ {
		if !IsGroup(Cyclic(n)) {
			t.Errorf("Z/%d is not a group", n)
		}
	}
	if !IsGroup(ProductGroup(Cyclic(2), Cyclic(3))) {
		t.Error("Z/2 x Z/3 is not a group")
	}
	if IsGroup([][]int{{0, 1}, {1, 1}}) {
		t.Error("a table without inverses passed")
	}
}
