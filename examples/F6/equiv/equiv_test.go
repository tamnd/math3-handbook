package equiv

import (
	"testing"

	"github.com/tamnd/math3-handbook/examples/F6/fincat"
	"github.com/tamnd/math3-handbook/examples/F6/functors"
)

func preorder(t *testing.T, n int, leq func(x, y int) bool) *fincat.Cat {
	c, err := fincat.Preorder(n, leq)
	if err != nil {
		t.Fatal(err)
	}
	return c
}

func TestDivisorsOfTwelveAreSkeletal(t *testing.T) {
	d := []int{1, 2, 3, 4, 6, 12}
	c := preorder(t, len(d), func(x, y int) bool { return d[y]%d[x] == 0 })
	s, inc := Skeleton(c)
	if s.Objects != 6 || s.Morphisms() != c.Morphisms() {
		t.Fatalf("the skeleton has %d objects and %d morphisms, want 6 and %d", s.Objects, s.Morphisms(), c.Morphisms())
	}
	if err := inc.Check(); err != nil {
		t.Fatal(err)
	}
}

func TestGroupoidWithTwoClasses(t *testing.T) {
	// six objects, with x ≅ y exactly when x and y are both < 3 or both >= 3
	c := preorder(t, 6, func(x, y int) bool { return (x < 3) == (y < 3) })
	if n := len(Classes(c)); n != 2 {
		t.Fatalf("got %d classes, want 2", n)
	}
	s, inc := Skeleton(c)
	if err := s.Check(); err != nil {
		t.Fatal(err)
	}
	if s.Objects != 2 || s.Morphisms() != 2 {
		t.Fatalf("the skeleton has %d objects and %d morphisms, want 2 and 2", s.Objects, s.Morphisms())
	}
	if err := inc.Check(); err != nil {
		t.Fatal(err)
	}
	if ff, es := IsEquivalence(inc); !ff || !es {
		t.Fatalf("the inclusion of the skeleton: fully faithful %v, essentially surjective %v", ff, es)
	}
}

func TestTwoIsNotEquivalentToOne(t *testing.T) {
	two := preorder(t, 2, func(x, y int) bool { return x <= y })
	one := preorder(t, 1, func(x, y int) bool { return true })
	F := &functors.Functor{C: two, D: one, Ob: []int{0, 0}, Mor: make([]int, two.Morphisms())}
	if err := F.Check(); err != nil {
		t.Fatal(err)
	}
	if ff, es := IsEquivalence(F); ff || !es {
		t.Fatalf("2 -> 1: fully faithful %v, essentially surjective %v, want false, true", ff, es)
	}
}

func TestFinSets(t *testing.T) {
	c, maps := FinSets(4)
	if err := c.Check(); err != nil {
		t.Fatal(err)
	}
	if c.Morphisms() != 499 || len(maps) != 499 {
		t.Fatalf("got %d maps between the sets of size at most 4, want 499", c.Morphisms())
	}
	for m := 0; m <= 4; m++ {
		for n := 0; n <= 4; n++ {
			want := 1
			for i := 0; i < m; i++ {
				want *= n
			}
			if got := len(c.Hom(m, n)); got != want {
				t.Fatalf("Hom(%d, %d) has %d maps, want %d", m, n, got, want)
			}
		}
	}
	if s, _ := Skeleton(c); s.Objects != 5 {
		t.Fatalf("FinSets(4) should be skeletal, its skeleton has %d objects", s.Objects)
	}
}

func TestInverseImageIsABooleanMap(t *testing.T) {
	f := []int{0, 0, 1} // {0, 1, 2} -> {0, 1}
	inv := InverseImage(f, 2)
	if len(inv) != 4 {
		t.Fatalf("P({0, 1}) has %d elements, want 4", len(inv))
	}
	full := 1<<len(f) - 1
	for S := range inv {
		if inv[S^3] != inv[S]^full {
			t.Fatalf("the inverse image does not keep the complement of %b", S)
		}
		for T := range inv {
			if inv[S|T] != inv[S]|inv[T] || inv[S&T] != inv[S]&inv[T] {
				t.Fatalf("the inverse image does not keep the union or the meet of %b and %b", S, T)
			}
		}
	}
	if inv[0] != 0 || inv[3] != full {
		t.Fatal("the inverse image does not keep the empty set and the whole set")
	}
	if n := len(InverseImage([]int{0, 1, 2}, 3)); n != 8 {
		t.Fatalf("P({a, b, c}) has %d elements, want 8", n)
	}
}
