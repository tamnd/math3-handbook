package fincat

import "testing"

func divisorsOf12(t *testing.T) (*Cat, []int) {
	div := []int{1, 2, 3, 4, 6, 12}
	c, err := Preorder(len(div), func(x, y int) bool { return div[y]%div[x] == 0 })
	if err != nil {
		t.Fatal(err)
	}
	return c, div
}

func TestDivisorsOf12(t *testing.T) {
	c, _ := divisorsOf12(t)
	if err := c.Check(); err != nil {
		t.Fatal(err)
	}
	if c.Objects != 6 || c.Morphisms() != 18 {
		t.Fatalf("got %d objects and %d morphisms, want 6 and 18", c.Objects, c.Morphisms())
	}
	// In a poset only the identities are isomorphisms, and every morphism is mono and epi.
	for f := 0; f < c.Morphisms(); f++ {
		_, iso := c.Inverse(f)
		if iso != (c.Src[f] == c.Tgt[f]) {
			t.Errorf("%s: isomorphism %v", c.Name(f), iso)
		}
		if !c.IsMono(f) || !c.IsEpi(f) {
			t.Errorf("%s is not mono and epi", c.Name(f))
		}
	}
}

func TestFiniteCategories(t *testing.T) {
	for n, want := range map[int]int{1: 1, 2: 3, 3: 6} {
		c, err := Preorder(n, func(x, y int) bool { return x <= y })
		if err != nil {
			t.Fatal(err)
		}
		if err := c.Check(); err != nil {
			t.Fatal(err)
		}
		if c.Morphisms() != want {
			t.Errorf("the category %d has %d morphisms, want %d", n, c.Morphisms(), want)
		}
	}
	p := ParallelPair()
	if err := p.Check(); err != nil {
		t.Fatal(err)
	}
	if p.Morphisms() != 4 || len(p.Hom(0, 1)) != 2 {
		t.Errorf("the parallel pair has %d morphisms", p.Morphisms())
	}
	// Only the identity ends at 0 and only the identity starts at 1, so u is mono and epi, but not an isomorphism.
	if !p.IsMono(2) || !p.IsEpi(2) {
		t.Errorf("u should be mono and epi")
	}
	if _, ok := p.Inverse(2); ok {
		t.Errorf("u should not be an isomorphism")
	}
}

func TestNotACategory(t *testing.T) {
	if _, err := Preorder(3, func(x, y int) bool { return x == y || (x == 0 && y == 1) || (x == 1 && y == 2) }); err == nil {
		t.Errorf("a relation that is not transitive gave a category")
	}
	bad := ParallelPair()
	bad.Comp[1][2] = 3 // 1_1 ∘ u = v breaks the identity law
	if bad.Check() == nil {
		t.Errorf("a broken identity law passed the check")
	}
}

func TestCyclicGroup(t *testing.T) {
	n := 3
	table := make([][]int, n)
	for a := range table {
		table[a] = make([]int, n)
		for b := range table[a] {
			table[a][b] = (a + b) % n
		}
	}
	c, err := Monoid(table, 0)
	if err != nil {
		t.Fatal(err)
	}
	for f := 0; f < n; f++ {
		g, ok := c.Inverse(f)
		if !ok || (f+g)%n != 0 {
			t.Errorf("%d has no inverse", f)
		}
	}
}

func TestMonoidsOfOrder3(t *testing.T) {
	want := map[int]int{1: 1, 2: 2, 3: 7}
	for n, w := range want {
		ms := Monoids(n)
		if len(ms) != w {
			t.Errorf("%d monoids of order %d, want %d", len(ms), n, w)
		}
		for _, m := range ms {
			if _, err := Monoid(m, 0); err != nil {
				t.Error(err)
			}
		}
	}
}

func TestMonoEpiInAMonoid(t *testing.T) {
	// The monoid {1, a, 0} with a a = 0: a is neither mono nor epi, since a a = a 0.
	table := [][]int{{0, 1, 2}, {1, 2, 2}, {2, 2, 2}}
	c, err := Monoid(table, 0)
	if err != nil {
		t.Fatal(err)
	}
	if c.IsMono(1) || c.IsEpi(1) {
		t.Errorf("a should be neither mono nor epi")
	}
	if _, ok := c.Retraction(0); !ok {
		t.Errorf("the identity should split")
	}
}
