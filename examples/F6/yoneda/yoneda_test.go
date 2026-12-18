package yoneda

import (
	"math/rand"
	"reflect"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F6/fincat"
)

func preorder(t *testing.T, n int, leq func(x, y int) bool) *fincat.Cat {
	c, err := fincat.Preorder(n, leq)
	if err != nil {
		t.Fatal(err)
	}
	return c
}

// s3 returns the category B S_3 with one object. The elements are the six
// permutations of {0, 1, 2}, the identity first, and g ∘ f is the
// permutation i ↦ g(f(i)).
func s3(t *testing.T) (*fincat.Cat, [][3]int) {
	perms := [][3]int{{0, 1, 2}, {1, 0, 2}, {0, 2, 1}, {2, 1, 0}, {1, 2, 0}, {2, 0, 1}}
	index := map[[3]int]int{}
	for i, p := range perms {
		index[p] = i
	}
	table := make([][]int, 6)
	for g := range table {
		table[g] = make([]int, 6)
		for f := range table[g] {
			var gf [3]int
			for i := 0; i < 3; i++ {
				gf[i] = perms[g][perms[f][i]]
			}
			table[g][f] = index[gf]
		}
	}
	c, err := fincat.Monoid(table, 0)
	if err != nil {
		t.Fatal(err)
	}
	return c, perms
}

// randomGraph returns a random presheaf on the parallel pair: a set F(0)
// of vertices, a set F(1) of edges, and the source F(u) and the target
// F(v) of each edge.
func randomGraph(r *rand.Rand) *Presheaf {
	C := fincat.ParallelPair()
	vertices, edges := r.Intn(4), r.Intn(4)
	if vertices == 0 {
		edges = 0
	}
	F := &Presheaf{C: C, Size: []int{vertices, edges}, Map: [][]int{make([]int, vertices), make([]int, edges), make([]int, edges), make([]int, edges)}}
	for i := 0; i < vertices; i++ {
		F.Map[0][i] = i
	}
	for i := 0; i < edges; i++ {
		F.Map[1][i] = i
		F.Map[2][i] = r.Intn(vertices)
		F.Map[3][i] = r.Intn(vertices)
	}
	return F
}

func TestRepresentablesArePresheaves(t *testing.T) {
	d := []int{1, 2, 3, 4, 6, 12}
	B, _ := s3(t)
	cats := []*fincat.Cat{
		fincat.ParallelPair(),
		preorder(t, 2, func(x, y int) bool { return x <= y }),
		preorder(t, len(d), func(x, y int) bool { return d[y]%d[x] == 0 }),
		B,
	}
	for _, C := range cats {
		for x := 0; x < C.Objects; x++ {
			if err := Representable(C, x).Check(); err != nil {
				t.Fatal(err)
			}
		}
	}
}

func TestBrokenPresheaf(t *testing.T) {
	F := &Presheaf{C: fincat.ParallelPair(), Size: []int{2, 1}, Map: [][]int{{1, 0}, {0}, {0}, {1}}}
	if F.Check() == nil {
		t.Fatal("F(1_0) is not the identity, but Check accepts F")
	}
}

// TestYonedaRandom checks the Yoneda lemma on 200 random presheaves on the
// parallel pair: the transformations from Hom(−, x) to F are exactly the
// transformations Yoneda(F, x, e), one for each element e of F(x).
func TestYonedaRandom(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	C := fincat.ParallelPair()
	for k := 0; k < 200; k++ {
		F := randomGraph(r)
		if err := F.Check(); err != nil {
			t.Fatal(err)
		}
		for x := 0; x < 2; x++ {
			nats := Nats(Representable(C, x), F)
			if len(nats) != F.Size[x] {
				t.Fatalf("|Nat(Hom(−, %d), F)| = %d, want |F(%d)| = %d", x, len(nats), x, F.Size[x])
			}
			for _, alpha := range nats {
				e := Evaluate(C, alpha, x)
				if !reflect.DeepEqual(alpha, Yoneda(F, x, e)) {
					t.Fatalf("a transformation is not the one given by its value %d at the identity", e)
				}
			}
		}
	}
}

// TestGraph is the presheaf of the computing exercise: two vertices and the
// three edges 0 → 1, 1 → 0 and 1 → 1.
func TestGraph(t *testing.T) {
	C := fincat.ParallelPair()
	F := &Presheaf{C: C, Size: []int{2, 3}, Map: [][]int{{0, 1}, {0, 1, 2}, {0, 1, 1}, {1, 0, 1}}}
	if err := F.Check(); err != nil {
		t.Fatal(err)
	}
	if a, b := len(Nats(Representable(C, 0), F)), len(Nats(Representable(C, 1), F)); a != 2 || b != 3 {
		t.Fatalf("got %d and %d transformations, want 2 and 3", a, b)
	}
	if n := len(Nats(F, F)); n != 2 {
		t.Fatalf("got %d endomorphisms of the graph, want 2", n)
	}
	E, _ := Elements(F)
	if err := E.Check(); err != nil {
		t.Fatal(err)
	}
	if E.Objects != 5 || E.Morphisms() != 11 || len(Terminal(E)) != 0 {
		t.Fatalf("the category of elements has %d objects, %d morphisms and %d terminal objects", E.Objects, E.Morphisms(), len(Terminal(E)))
	}
}

func TestCountsOnTwo(t *testing.T) {
	C := preorder(t, 2, func(x, y int) bool { return x <= y })
	// the presheaf F(1) = {0, 1, 2} → F(0) = {0, 1}, sending 0, 1, 2 to 0, 0, 1
	F := &Presheaf{C: C, Size: []int{2, 3}, Map: [][]int{{0, 1}, {0, 0, 1}, {0, 1, 2}}}
	if err := F.Check(); err != nil {
		t.Fatal(err)
	}
	for x := 0; x < 2; x++ {
		if n := len(Nats(Representable(C, x), F)); n != F.Size[x] {
			t.Fatalf("|Nat(Hom(−, %d), F)| = %d, want %d", x, n, F.Size[x])
		}
	}
}

// TestEmbeddingIsFullyFaithful checks that the transformations from
// Hom(−, x) to Hom(−, y) are as many as the morphisms from x to y.
func TestEmbeddingIsFullyFaithful(t *testing.T) {
	d := []int{1, 2, 3, 4, 6, 12}
	B, _ := s3(t)
	for _, C := range []*fincat.Cat{fincat.ParallelPair(), preorder(t, len(d), func(x, y int) bool { return d[y]%d[x] == 0 }), B} {
		for x := 0; x < C.Objects; x++ {
			for y := 0; y < C.Objects; y++ {
				if n, m := len(Nats(Representable(C, x), Representable(C, y))), len(C.Hom(x, y)); n != m {
					t.Fatalf("%d transformations from Hom(−, %d) to Hom(−, %d), but %d morphisms", n, x, y, m)
				}
			}
		}
	}
}

// TestCayley embeds S_3 in S_6: the transformations from Hom(−, ∗) to
// itself are the six left multiplications, and g ↦ (h ↦ g h) is an
// injective homomorphism into the permutations of the six elements.
func TestCayley(t *testing.T) {
	B, _ := s3(t)
	y := Representable(B, 0)
	nats := Nats(y, y)
	if len(nats) != 6 {
		t.Fatalf("got %d transformations, want 6", len(nats))
	}
	left := make([][]int, 6)
	for g := 0; g < 6; g++ {
		left[g] = Yoneda(y, 0, g)[0]
		for h := 0; h < 6; h++ {
			if left[g][h] != B.Comp[g][h] {
				t.Fatalf("the transformation of %d is not the left multiplication", g)
			}
		}
	}
	for g := 0; g < 6; g++ {
		for k := 0; k < 6; k++ {
			if g != k && reflect.DeepEqual(left[g], left[k]) {
				t.Fatal("two elements give the same permutation")
			}
			for h := 0; h < 6; h++ {
				if left[B.Comp[g][k]][h] != left[g][left[k][h]] {
					t.Fatal("g ↦ left multiplication by g is not a homomorphism")
				}
			}
		}
	}
}

// TestElements checks that the terminal objects of the category of
// elements are the universal elements, for random presheaves on the
// parallel pair and for the representable presheaves.
func TestElements(t *testing.T) {
	r := rand.New(rand.NewSource(7))
	C := fincat.ParallelPair()
	var Fs []*Presheaf
	for k := 0; k < 200; k++ {
		Fs = append(Fs, randomGraph(r))
	}
	Fs = append(Fs, Representable(C, 0), Representable(C, 1))
	representable := 0
	for _, F := range Fs {
		E, objs := Elements(F)
		if err := E.Check(); err != nil {
			t.Fatal(err)
		}
		var term [][2]int
		for _, o := range Terminal(E) {
			term = append(term, objs[o])
		}
		if u := Universal(F); !reflect.DeepEqual(term, u) {
			t.Fatalf("terminal objects %v, universal elements %v", term, u)
		}
		if len(term) > 0 {
			representable++
		}
	}
	if representable < 2 {
		t.Fatalf("only %d of the presheaves are representable", representable)
	}
}

// TestActionGroupoid builds the category of elements of S_3 acting on the
// three points, as a presheaf on B S_3 by x · g = g^{-1}(x). It has 18
// morphisms, all isomorphisms, and no terminal object. For the presheaf
// Hom(−, ∗) it has 36 morphisms, one between any two objects.
func TestActionGroupoid(t *testing.T) {
	B, perms := s3(t)
	F := &Presheaf{C: B, Size: []int{3}, Map: make([][]int, 6)}
	for g, p := range perms {
		F.Map[g] = make([]int, 3)
		for i := 0; i < 3; i++ {
			F.Map[g][p[i]] = i // x ↦ g^{-1}(x)
		}
	}
	if err := F.Check(); err != nil {
		t.Fatal(err)
	}
	E, _ := Elements(F)
	if E.Morphisms() != 18 || len(Terminal(E)) != 0 {
		t.Fatalf("got %d morphisms and %d terminal objects, want 18 and 0", E.Morphisms(), len(Terminal(E)))
	}
	for f := 0; f < E.Morphisms(); f++ {
		if _, ok := E.Inverse(f); !ok {
			t.Fatal("a morphism of the action groupoid has no inverse")
		}
	}
	R, _ := Elements(Representable(B, 0))
	if R.Morphisms() != 36 || len(Terminal(R)) != 6 {
		t.Fatalf("got %d morphisms and %d terminal objects, want 36 and 6", R.Morphisms(), len(Terminal(R)))
	}
}
