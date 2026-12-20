package kan

import (
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A3/perm"
	"github.com/tamnd/math3-handbook/examples/F6/fincat"
	"github.com/tamnd/math3-handbook/examples/F6/finlim"
	"github.com/tamnd/math3-handbook/examples/F6/functors"
)

// cat returns the category with the given objects and arrows, where the
// first arrows are the identities 0, ..., objects-1 and comp gives the
// composites g ∘ f of two arrows that are not identities.
func cat(t *testing.T, objects int, src, tgt []int, comp map[[2]int]int) *fincat.Cat {
	c := &fincat.Cat{Objects: objects, Src: src, Tgt: tgt, Id: make([]int, objects)}
	for x := range c.Id {
		c.Id[x] = x
	}
	m := len(src)
	c.Comp = make([][]int, m)
	for g := 0; g < m; g++ {
		c.Comp[g] = make([]int, m)
		for f := 0; f < m; f++ {
			switch {
			case tgt[f] != src[g]:
				c.Comp[g][f] = fincat.None
			case f < objects:
				c.Comp[g][f] = g
			case g < objects:
				c.Comp[g][f] = f
			default:
				c.Comp[g][f] = comp[[2]int{g, f}]
			}
		}
	}
	if err := c.Check(); err != nil {
		t.Fatal(err)
	}
	return c
}

func poset(t *testing.T, n int, leq func(x, y int) bool) *fincat.Cat {
	c, err := fincat.Preorder(n, leq)
	if err != nil {
		t.Fatal(err)
	}
	return c
}

func functor(t *testing.T, C, D *fincat.Cat, ob, mor []int) *functors.Functor {
	K := &functors.Functor{C: C, D: D, Ob: ob, Mor: mor}
	if err := K.Check(); err != nil {
		t.Fatal(err)
	}
	return K
}

// posetFunctor returns the monotone map ob between two posets as a functor.
func posetFunctor(t *testing.T, C, D *fincat.Cat, ob []int) *functors.Functor {
	mor := make([]int, C.Morphisms())
	for f := range mor {
		mor[f] = D.Hom(ob[C.Src[f]], ob[C.Tgt[f]])[0]
	}
	return functor(t, C, D, ob, mor)
}

func randomDiagram(r *rand.Rand, C *fincat.Cat, size []int) *finlim.Diagram {
	// random maps for all arrows; the caller fixes the identities, and the
	// result is a functor when no two arrows that are not identities compose
	F := &finlim.Diagram{Shape: C, Size: size, Map: make([][]int, C.Morphisms())}
	for f := range F.Map {
		F.Map[f] = make([]int, size[C.Src[f]])
		for x := range F.Map[f] {
			F.Map[f][x] = r.Intn(size[C.Tgt[f]])
		}
	}
	return F
}

// TestCommaPoset checks the comma categories K↓d of the monotone map from
// the poset x ≤ z ≥ y to the chain 0 < 1 < 2 with x ↦ 0, y ↦ 1, z ↦ 2.
func TestCommaPoset(t *testing.T) {
	C := poset(t, 3, func(a, b int) bool { return a == b || b == 2 })
	D := poset(t, 3, func(a, b int) bool { return a <= b })
	K := posetFunctor(t, C, D, []int{0, 1, 2})
	want := [][2]int{{1, 1}, {2, 2}, {3, 5}} // objects and morphisms of K↓0, K↓1, K↓2
	for d := 0; d < 3; d++ {
		k := Over(K, d)
		if err := k.Cat.Check(); err != nil {
			t.Fatal(err)
		}
		if got := [2]int{k.Cat.Objects, k.Cat.Morphisms()}; got != want[d] {
			t.Errorf("K↓%d has %v objects and morphisms, want %v", d, got, want[d])
		}
	}
	wantU := [][2]int{{3, 5}, {2, 3}, {1, 1}} // d↓K: the c with d ≤ K(c)
	for d := 0; d < 3; d++ {
		k := Under(K, d)
		if got := [2]int{k.Cat.Objects, k.Cat.Morphisms()}; got != wantU[d] {
			t.Errorf("%d↓K has %v objects and morphisms, want %v", d, got, wantU[d])
		}
	}
}

// TestLanIdentity checks that the extensions along an identity functor
// give the functor back, up to a renaming of the elements.
func TestLanIdentity(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	D := poset(t, 3, func(a, b int) bool { return a <= b })
	K := functors.Identity(D)
	for trial := 0; trial < 20; trial++ {
		F := monotoneDiagram(r, D)
		L, eta := Lan(K, F)
		R, eps := Ran(K, F)
		for d := 0; d < 3; d++ {
			if L.Size[d] != F.Size[d] || R.Size[d] != F.Size[d] {
				t.Fatalf("sizes %v %v, want %v", L.Size, R.Size, F.Size)
			}
		}
		if err := L.Check(); err != nil {
			t.Fatal(err)
		}
		if !IsLan(K, F, L, eta, F) || !IsRan(K, F, R, eps, F) {
			t.Fatal("the universal property fails along the identity")
		}
	}
}

// monotoneDiagram returns a random functor from the chain 0 < 1 < 2 to
// finite sets: random maps for 0 ≤ 1 and 1 ≤ 2, and their composite.
func monotoneDiagram(r *rand.Rand, D *fincat.Cat) *finlim.Diagram {
	size := []int{1 + r.Intn(3), 1 + r.Intn(3), 1 + r.Intn(3)}
	step := [][]int{make([]int, size[0]), make([]int, size[1])}
	for i := range step {
		for x := range step[i] {
			step[i][x] = r.Intn(size[i+1])
		}
	}
	F := &finlim.Diagram{Shape: D, Size: size, Map: make([][]int, D.Morphisms())}
	for f := range F.Map {
		a, b := D.Src[f], D.Tgt[f]
		F.Map[f] = make([]int, size[a])
		for x := range F.Map[f] {
			y := x
			for s := a; s < b; s++ {
				y = step[s][y]
			}
			F.Map[f][x] = y
		}
	}
	return F
}

func s3() []perm.Perm {
	var G []perm.Perm
	for _, s := range []string{"e", "(1 2)", "(1 3)", "(2 3)", "(1 2 3)", "(1 3 2)"} {
		G = append(G, perm.MustParse(s, 3))
	}
	return G
}

// TestInduced checks the counts of @prop:kan-counts for H = {e, (1 2)} in
// S_3 and X = {0, 1}, with the swap and with the trivial action.
func TestInduced(t *testing.T) {
	G := s3()
	tab := Table(G)
	H := []int{0, 1}
	for _, act := range [][][]int{{{0, 1}, {1, 0}}, {{0, 1}, {0, 1}}} {
		class, k, gact := Induced(G, H, act)
		if k != 6 {
			t.Errorf("G ×_H X has %d points, want 6", k)
		}
		size := make([]int, k)
		for _, c := range class {
			size[c]++
		}
		for _, s := range size {
			if s != 2 {
				t.Errorf("a class has %d pairs, want 2", s)
			}
		}
		for a := range G {
			for b := range G {
				for c := 0; c < k; c++ {
					if gact[a][gact[b][c]] != gact[tab[a][b]][c] {
						t.Fatal("G ×_H X is not a G-set")
					}
				}
			}
		}
		phis := Coinduced(G, H, act)
		if len(phis) != 8 {
			t.Errorf("Hom_H(G, X) has %d points, want 2^3 = 8", len(phis))
		}
		// compare with all 2^6 maps G → X
		n := 0
		for _, phi := range finlim.Tuples(repeat(2, 6)) {
			ok := true
			for hi, h := range H {
				for g := range G {
					ok = ok && phi[tab[h][g]] == act[hi][phi[g]]
				}
			}
			if ok {
				n++
			}
		}
		if n != 8 {
			t.Errorf("the search finds %d H-maps, want 8", n)
		}
	}
}

// TestInducedAsLan computes G ×_H X and Hom_H(G, X) as the extensions
// along BH → BG, and checks their universal properties.
func TestInducedAsLan(t *testing.T) {
	G := s3()
	BG, err := fincat.Monoid(Table(G), 0)
	if err != nil {
		t.Fatal(err)
	}
	BH, err := fincat.Monoid([][]int{{0, 1}, {1, 0}}, 0)
	if err != nil {
		t.Fatal(err)
	}
	K := functor(t, BH, BG, []int{0}, []int{0, 1})
	F := &finlim.Diagram{Shape: BH, Size: []int{2}, Map: [][]int{{0, 1}, {1, 0}}}
	L, eta := Lan(K, F)
	R, eps := Ran(K, F)
	if L.Size[0] != 6 || R.Size[0] != 8 {
		t.Fatalf("Lan has %d points and Ran %d, want 6 and 8", L.Size[0], R.Size[0])
	}
	if err := L.Check(); err != nil {
		t.Fatal(err)
	}
	if err := R.Check(); err != nil {
		t.Fatal(err)
	}
	// test G-sets: a point, the sign action on 2 points, and G/H
	sign := make([]int, 6)
	for g, p := range G {
		sign[g] = (1 - p.Sign()) / 2
	}
	pt := &finlim.Diagram{Shape: BG, Size: []int{1}, Map: make([][]int, 6)}
	sg := &finlim.Diagram{Shape: BG, Size: []int{2}, Map: make([][]int, 6)}
	co := &finlim.Diagram{Shape: BG, Size: []int{3}, Map: make([][]int, 6)}
	for g, p := range G {
		pt.Map[g] = []int{0}
		sg.Map[g] = []int{sign[g], 1 - sign[g]}
		co.Map[g] = []int{p[0], p[1], p[2]} // G acts on {1, 2, 3}, which is G/H as a G-set, H the stabilizer of 3
	}
	for _, S := range []*finlim.Diagram{pt, sg, co} {
		if err := S.Check(); err != nil {
			t.Fatal(err)
		}
		if !IsLan(K, F, L, eta, S) {
			t.Error("Lan fails the universal property")
		}
		if !IsRan(K, F, R, eps, S) {
			t.Error("Ran fails the universal property")
		}
	}
}

// cone returns the parallel pair u, v: 0 → 1 with a cone point 2 and an
// arrow h: 1 → 2 with h ∘ u = h ∘ v = w, and its inclusion functor.
func cone(t *testing.T) (*functors.Functor, *fincat.Cat) {
	P := fincat.ParallelPair()
	src := []int{0, 1, 2, 0, 0, 1, 0}
	tgt := []int{0, 1, 2, 1, 1, 2, 2}
	D := cat(t, 3, src, tgt, map[[2]int]int{{5, 3}: 6, {5, 4}: 6})
	return functor(t, P, D, []int{0, 1}, []int{0, 1, 3, 4}), P
}

// TestCoequalizerAsLan checks that the extension along the inclusion of
// the parallel pair has the coequalizer at the cone point.
func TestCoequalizerAsLan(t *testing.T) {
	K, P := cone(t)
	r := rand.New(rand.NewSource(2))
	for trial := 0; trial < 50; trial++ {
		m, n := 1+r.Intn(5), 1+r.Intn(8)
		F := &finlim.Diagram{Shape: P, Size: []int{m, n}, Map: [][]int{identity(m), identity(n), make([]int, m), make([]int, m)}}
		for x := 0; x < m; x++ {
			F.Map[2][x], F.Map[3][x] = r.Intn(n), r.Intn(n)
		}
		L, _ := Lan(K, F)
		_, k := finlim.Coequalizer(n, F.Map[2], F.Map[3])
		if L.Size[2] != k || L.Size[0] != m || L.Size[1] != n {
			t.Fatalf("Lan has sizes %v, want %d, %d, %d", L.Size, m, n, k)
		}
	}
	F := &finlim.Diagram{Shape: P, Size: []int{2, 3}, Map: [][]int{identity(2), identity(3), {0, 1}, {1, 2}}}
	L, eta := Lan(K, F)
	if L.Size[2] != 1 {
		t.Fatalf("Lan has %d points at the cone point, want 1", L.Size[2])
	}
	D := K.D
	S := &finlim.Diagram{Shape: D, Size: []int{2, 2, 2}, Map: [][]int{identity(2), identity(2), identity(2), {0, 1}, {0, 1}, {0, 0}, {0, 0}}}
	if err := S.Check(); err != nil {
		t.Fatal(err)
	}
	if !IsLan(K, F, L, eta, S) {
		t.Error("the universal property fails at the cone point")
	}
}

func identity(n int) []int {
	s := make([]int, n)
	for i := range s {
		s[i] = i
	}
	return s
}

// TestLimitsAsKan checks @prop:kan-limits: along the functor to the
// category 1, the extensions are the colimit and the limit.
func TestLimitsAsKan(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	D := poset(t, 3, func(a, b int) bool { return a <= b })
	one := poset(t, 1, func(a, b int) bool { return true })
	K := posetFunctor(t, D, one, []int{0, 0, 0})
	for trial := 0; trial < 20; trial++ {
		F := monotoneDiagram(r, D)
		L, _ := Lan(K, F)
		R, _ := Ran(K, F)
		_, _, k := F.Colimit()
		if L.Size[0] != k || R.Size[0] != len(F.Limit()) {
			t.Fatalf("got %d and %d, want %d and %d", L.Size[0], R.Size[0], k, len(F.Limit()))
		}
	}
}

// TestDiscrete checks the extension along the inclusion of the discrete
// category {0, 1} in the chain 0 < 1: Lan F is F(0) → F(0) ⊔ F(1), and
// Ran F is F(0) × F(1) → F(1).
func TestDiscrete(t *testing.T) {
	C := poset(t, 2, func(a, b int) bool { return a == b })
	D := poset(t, 2, func(a, b int) bool { return a <= b })
	K := posetFunctor(t, C, D, []int{0, 1})
	F := &finlim.Diagram{Shape: C, Size: []int{2, 3}, Map: [][]int{identity(2), identity(3)}}
	L, _ := Lan(K, F)
	R, _ := Ran(K, F)
	if L.Size[0] != 2 || L.Size[1] != 5 || R.Size[0] != 6 || R.Size[1] != 3 {
		t.Errorf("Lan has sizes %v and Ran %v, want [2 5] and [6 3]", L.Size, R.Size)
	}
}

// TestRandomUniversal checks both universal properties for random
// functors between small posets.
func TestRandomUniversal(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	C := poset(t, 3, func(a, b int) bool { return a == b || b == 2 })
	D := poset(t, 3, func(a, b int) bool { return a <= b })
	K := posetFunctor(t, C, D, []int{0, 1, 2})
	for trial := 0; trial < 10; trial++ {
		size := []int{1 + r.Intn(2), 1 + r.Intn(2), 1 + r.Intn(2)}
		F := randomDiagram(r, C, size)
		for f := range C.Src { // identities must act as identities
			if C.Src[f] == C.Tgt[f] {
				F.Map[f] = identity(size[C.Src[f]])
			}
		}
		if F.Check() != nil {
			continue
		}
		L, eta := Lan(K, F)
		R, eps := Ran(K, F)
		S := monotoneDiagram(r, D)
		if !IsLan(K, F, L, eta, S) || !IsRan(K, F, R, eps, S) {
			t.Fatal("a universal property fails")
		}
	}
}
