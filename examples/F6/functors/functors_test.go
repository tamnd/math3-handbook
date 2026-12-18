package functors

import (
	"testing"

	"github.com/tamnd/math3-handbook/examples/F6/fincat"
)

// chain returns the category of the order 0 < 1 < ... < n-1.
func chain(t *testing.T, n int) *fincat.Cat {
	c, err := fincat.Preorder(n, func(x, y int) bool { return x <= y })
	if err != nil {
		t.Fatal(err)
	}
	return c
}

// group returns the category with one object of a group given by its
// elements and product.
func group(t *testing.T, n int, mul func(a, b int) int, e int) *fincat.Cat {
	table := make([][]int, n)
	for a := range table {
		table[a] = make([]int, n)
		for b := range table[a] {
			table[a][b] = mul(a, b)
		}
	}
	c, err := fincat.Monoid(table, e)
	if err != nil {
		t.Fatal(err)
	}
	return c
}

// s3 returns the six permutations of {0, 1, 2} and their product, first
// the right one.
func s3() (perms [][3]int, mul func(a, b int) int) {
	for _, p := range [][3]int{{0, 1, 2}, {1, 0, 2}, {0, 2, 1}, {2, 1, 0}, {1, 2, 0}, {2, 0, 1}} {
		perms = append(perms, p)
	}
	index := func(p [3]int) int {
		for i, q := range perms {
			if p == q {
				return i
			}
		}
		return -1
	}
	mul = func(a, b int) int {
		var r [3]int
		for i := 0; i < 3; i++ {
			r[i] = perms[a][perms[b][i]]
		}
		return index(r)
	}
	return perms, mul
}

// morphism returns the morphism of a preorder category from x to y.
func morphism(c *fincat.Cat, x, y int) int { return c.Hom(x, y)[0] }

func TestMonotoneMapIsAFunctor(t *testing.T) {
	three, two := chain(t, 3), chain(t, 2)
	ob := []int{0, 1, 1}
	F := &Functor{C: three, D: two, Ob: ob, Mor: make([]int, three.Morphisms())}
	for f := range F.Mor {
		F.Mor[f] = morphism(two, ob[three.Src[f]], ob[three.Tgt[f]])
	}
	if err := F.Check(); err != nil {
		t.Fatalf("the monotone map 0, 1, 2 -> 0, 1, 1 is not a functor: %v", err)
	}
	// a map that is not monotone has nowhere to send the morphism 0 -> 1
	if len(two.Hom(1, 0)) != 0 {
		t.Fatal("the category 2 has a morphism from 1 to 0")
	}
}

func TestBrokenFunctor(t *testing.T) {
	p := fincat.ParallelPair() // 1_0, 1_1, u, v
	F := &Functor{C: p, D: p, Ob: []int{0, 1}, Mor: []int{0, 0, 2, 3}}
	if F.Check() == nil {
		t.Fatal("a map that sends 1_1 to 1_0 passed the check")
	}
}

func TestCenterAsNaturalTransformations(t *testing.T) {
	_, mul := s3()
	g := group(t, 6, mul, 0)
	if n := len(Nats(Identity(g), Identity(g))); n != 1 {
		t.Fatalf("S3 has a center of order 1, got %d natural transformations", n)
	}
	z4 := group(t, 4, func(a, b int) int { return (a + b) % 4 }, 0)
	if n := len(Nats(Identity(z4), Identity(z4))); n != 4 {
		t.Fatalf("Z/4 is abelian, got %d natural transformations, want 4", n)
	}
}

func TestFullFaithful(t *testing.T) {
	p := fincat.ParallelPair()
	two := chain(t, 2)
	arrow := morphism(two, 0, 1)
	// the parallel pair onto 2: u and v both go to the one arrow
	F := &Functor{C: p, D: two, Ob: []int{0, 1}, Mor: []int{two.Id[0], two.Id[1], arrow, arrow}}
	if err := F.Check(); err != nil {
		t.Fatal(err)
	}
	if faithful, full := FullFaithful(F); faithful || !full {
		t.Fatalf("parallel pair to 2: faithful %v, full %v, want false, true", faithful, full)
	}
	// 2 into the parallel pair, sending the arrow to u
	G := &Functor{C: two, D: p, Ob: []int{0, 1}}
	G.Mor = make([]int, two.Morphisms())
	G.Mor[two.Id[0]], G.Mor[two.Id[1]], G.Mor[arrow] = 0, 1, 2
	if err := G.Check(); err != nil {
		t.Fatal(err)
	}
	if faithful, full := FullFaithful(G); !faithful || full {
		t.Fatalf("2 to the parallel pair: faithful %v, full %v, want true, false", faithful, full)
	}
}

func TestSetNats(t *testing.T) {
	two := chain(t, 2)
	arrow := morphism(two, 0, 1)
	// F(0) = {0, 1, 2}, F(1) = {0, 1}, F(arrow) = 0, 1, 2 -> 0, 0, 1
	maps := func(m []int) [][]int {
		out := make([][]int, two.Morphisms())
		out[two.Id[0]] = []int{0, 1, 2}
		out[two.Id[1]] = []int{0, 1}
		out[arrow] = m
		return out
	}
	F := &SetFunctor{C: two, Size: []int{3, 2}, Map: maps([]int{0, 0, 1})}
	if err := F.Check(); err != nil {
		t.Fatal(err)
	}
	if n := SetNats(F, F); n != 15 {
		t.Fatalf("got %d natural transformations from F to F, want 15", n)
	}
	// G(0) = G(1) = {0, 1}, G(arrow) = the identity map
	gmaps := make([][]int, two.Morphisms())
	gmaps[two.Id[0]] = []int{0, 1}
	gmaps[two.Id[1]] = []int{0, 1}
	gmaps[arrow] = []int{0, 1}
	G := &SetFunctor{C: two, Size: []int{2, 2}, Map: gmaps}
	if err := G.Check(); err != nil {
		t.Fatal(err)
	}
	if n := SetNats(F, G); n != 4 {
		t.Fatalf("got %d natural transformations from F to G, want 4", n)
	}
}
