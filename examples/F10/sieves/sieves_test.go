package sieves

import "testing"

func mustCat(t *testing.T, C *Cat) *Cat {
	t.Helper()
	if err := C.Check(); err != nil {
		t.Fatal(err)
	}
	return C
}

func chain(n int) *Cat { return Preorder(n, func(a, b int) bool { return a <= b }) }

// TestChainCounts checks that stage k of a chain with n elements has k + 2
// sieves: the empty sieve and the down-sets {0, ..., j} for j ≤ k.
func TestChainCounts(t *testing.T) {
	for n := 1; n <= 6; n++ {
		C := mustCat(t, chain(n))
		for k := 0; k < n; k++ {
			if got := len(C.Sieves(k)); got != k+2 {
				t.Errorf("chain %d, stage %d: %d sieves, want %d", n, k, got, k+2)
			}
		}
	}
}

// TestSquare checks the square poset of U ∩ V ≤ U, V ≤ U ∪ V: 2, 3, 3, 6.
func TestSquare(t *testing.T) {
	// 0 = U ∩ V, 1 = U, 2 = V, 3 = U ∪ V
	leq := func(a, b int) bool { return a == b || a == 0 || b == 3 }
	C := mustCat(t, Preorder(4, leq))
	want := []int{2, 3, 3, 6}
	for c, w := range want {
		if got := len(C.Sieves(c)); got != w {
			t.Errorf("square, object %d: %d sieves, want %d", c, got, w)
		}
	}
}

func monoid(t *testing.T, table [][]int) *Cat { return mustCat(t, Monoid(table, 0)) }

// TestMonoids checks the counts of right ideals for small monoids.
func TestMonoids(t *testing.T) {
	// the group Z/3
	z3 := [][]int{{0, 1, 2}, {1, 2, 0}, {2, 0, 1}}
	// {1, e} with ee = e
	idem := [][]int{{0, 1}, {1, 1}}
	// {1, a, b} with xy = x for x, y in {a, b}: left zero
	left := [][]int{{0, 1, 2}, {1, 1, 1}, {2, 2, 2}}
	// {1, a, b} with xy = y for x, y in {a, b}: right zero
	right := [][]int{{0, 1, 2}, {1, 1, 2}, {2, 1, 2}}
	// all maps of {0, 1}: 0 = id, 1 = swap, 2 = const 0, 3 = const 1,
	// with fg the map i ↦ f(g(i))
	maps := [][2]int{{0, 1}, {1, 0}, {0, 0}, {1, 1}}
	all := make([][]int, 4)
	for f := range all {
		all[f] = make([]int, 4)
		for g := range all[f] {
			fg := [2]int{maps[f][maps[g][0]], maps[f][maps[g][1]]}
			for h, m := range maps {
				if m == fg {
					all[f][g] = h
				}
			}
		}
	}
	for _, tc := range []struct {
		name  string
		table [][]int
		want  int
	}{{"Z/3", z3, 2}, {"idempotent", idem, 3}, {"left zero", left, 5}, {"right zero", right, 3}, {"maps of {0,1}", all, 5}} {
		if got := len(monoid(t, tc.table).Sieves(0)); got != tc.want {
			t.Errorf("%s: %d sieves, want %d", tc.name, got, tc.want)
		}
	}
	// ({0, ..., k}, max) has k + 2 right ideals
	for k := 0; k <= 5; k++ {
		table := make([][]int, k+1)
		for a := range table {
			table[a] = make([]int, k+1)
			for b := range table[a] {
				table[a][b] = max(a, b)
			}
		}
		if got := len(monoid(t, table).Sieves(0)); got != k+2 {
			t.Errorf("max monoid %d: %d sieves, want %d", k, got, k+2)
		}
	}
}

// graph returns the presheaf on Graphs of a graph with nv vertices and the
// edges (source, target).
func graph(nv int, edges [][2]int) *Presheaf {
	s := make([]int, len(edges))
	tg := make([]int, len(edges))
	for i, e := range edges {
		s[i], tg[i] = e[0], e[1]
	}
	idv := make([]int, nv)
	for i := range idv {
		idv[i] = i
	}
	ide := make([]int, len(edges))
	for i := range ide {
		ide[i] = i
	}
	return &Presheaf{C: Graphs(), Size: []int{nv, len(edges)}, Act: [][]int{idv, ide, s, tg}}
}

// TestGraphOmega checks that Ω for graphs has 2 vertices and 5 edges, and
// that the edges go as in the chapter.
func TestGraphOmega(t *testing.T) {
	C := mustCat(t, Graphs())
	O, list := Omega(C)
	if err := O.Check(); err != nil {
		t.Fatal(err)
	}
	if O.Size[0] != 2 || O.Size[1] != 5 {
		t.Fatalf("Ω has %v, want 2 vertices and 5 edges", O.Size)
	}
	// the sieves on E as sets of arrows among 1_E, s, t
	names := map[uint64]string{0: "none", 1 << 2: "s", 1 << 3: "t", 1<<2 | 1<<3: "st", 1<<1 | 1<<2 | 1<<3: "all"}
	srcTop := map[string]bool{"none": false, "s": true, "t": false, "st": true, "all": true}
	tgtTop := map[string]bool{"none": false, "s": false, "t": true, "st": true, "all": true}
	for i, S := range list[1] {
		n, ok := names[S]
		if !ok {
			t.Fatalf("unexpected sieve %b on E", S)
		}
		if (list[0][O.Act[2][i]] != 0) != srcTop[n] || (list[0][O.Act[3][i]] != 0) != tgtTop[n] {
			t.Errorf("edge %s of Ω has the wrong ends", n)
		}
	}
	// global elements of Ω: 3
	one := graph(1, [][2]int{{0, 0}})
	if got := len(Nat(one, O)); got != 3 {
		t.Errorf("Ω has %d global elements, want 3", got)
	}
}

// TestClassifier checks for small graphs that A ↦ χ_A is a bijection from
// subpresheaves of P to maps P → Ω, and that A is the pullback of ⊤.
func TestClassifier(t *testing.T) {
	C := Graphs()
	O, list := Omega(C)
	for _, P := range []*Presheaf{
		graph(3, [][2]int{{0, 1}, {1, 2}, {2, 0}}),
		graph(2, [][2]int{{0, 1}, {0, 1}, {1, 1}}),
		graph(1, [][2]int{{0, 0}, {0, 0}}),
	} {
		if err := P.Check(); err != nil {
			t.Fatal(err)
		}
		subs := P.Subs()
		maps := Nat(P, O)
		if len(subs) != len(maps) {
			t.Errorf("%d subgraphs but %d maps to Ω", len(subs), len(maps))
		}
		seen := map[string]bool{}
		for _, A := range subs {
			chi := P.Classify(A)
			key := ""
			for c := range chi {
				for x, S := range chi[c] {
					if (S == C.Top(c)) != A[c][x] {
						t.Errorf("A is not the pullback of ⊤")
					}
					found := false
					for i, T := range list[c] {
						if T == S {
							found = true
							key += string(rune('a' + i))
						}
					}
					if !found {
						t.Errorf("χ_A(x) is not a sieve")
					}
				}
			}
			seen[key] = true
		}
		if len(seen) != len(subs) {
			t.Errorf("two subgraphs have one classifying map")
		}
	}
}

// TestTriangle checks the worked example: in the triangle 0 → 1 → 2 → 0,
// the subgraph with the vertices 0, 1 and no edge gives the edge values
// {s, t}, {s} and {t}, and ¬¬A is the induced subgraph on 0, 1.
func TestTriangle(t *testing.T) {
	P := graph(3, [][2]int{{0, 1}, {1, 2}, {2, 0}})
	A := Sub{{true, true, false}, {false, false, false}}
	if !P.IsSub(A) {
		t.Fatal("A is not a subgraph")
	}
	chi := P.Classify(A)
	want := []uint64{1<<2 | 1<<3, 1 << 2, 1 << 3}
	for e, w := range want {
		if chi[1][e] != w {
			t.Errorf("edge %d has the value %b, want %b", e, chi[1][e], w)
		}
	}
	notA := P.Not(A)
	if !Equal(notA, Sub{{false, false, true}, {false, false, false}}) {
		t.Errorf("¬A = %v", notA)
	}
	nn := P.Not(notA)
	if !Equal(nn, Sub{{true, true, false}, {true, false, false}}) {
		t.Errorf("¬¬A = %v", nn)
	}
	regular := 0
	for _, B := range P.Subs() {
		if Equal(P.Not(P.Not(B)), B) {
			regular++
		}
	}
	if regular != 8 {
		t.Errorf("%d regular subgraphs, want 8", regular)
	}
}

// TestHeyting checks on several presheaves that ⇒ is the right adjoint of
// ∧ and that ¬¬¬A = ¬A.
func TestHeyting(t *testing.T) {
	sq := Preorder(4, func(a, b int) bool { return a == b || a == 0 || b == 3 })
	y3, _ := Representable(sq, 3)
	tri := graph(3, [][2]int{{0, 1}, {1, 2}, {2, 0}})
	for _, P := range []*Presheaf{y3, tri} {
		subs := P.Subs()
		for _, A := range subs {
			if !Equal(P.Not(P.Not(P.Not(A))), P.Not(A)) {
				t.Errorf("¬¬¬A ≠ ¬A")
			}
			for _, B := range subs {
				AB := P.Implies(A, B)
				if !P.IsSub(AB) {
					t.Fatal("A ⇒ B is not a subpresheaf")
				}
				for _, X := range subs {
					if Leq(P.Meet(X, A), B) != Leq(X, AB) {
						t.Errorf("X ∧ A ≤ B and X ≤ A ⇒ B differ")
					}
				}
			}
		}
	}
}

// TestPeirce checks the failure of ((a ⇒ b) ⇒ a) ⇒ a on y(1) for the chain
// 0 < 1, with a = y(0) and b = 0.
func TestPeirce(t *testing.T) {
	P, _ := Representable(chain(2), 1)
	a := Sub{{true}, {false}}
	b := P.Empty()
	got := P.Implies(P.Implies(P.Implies(a, b), a), a)
	if !Equal(got, a) {
		t.Errorf("Peirce gives %v, want %v", got, a)
	}
}

// TestImplication checks the 3-chain example: in y(2), with A = y(1) and B
// the empty set at 1 and 2 but containing 0, A ⇒ B = y(0).
func TestImplication(t *testing.T) {
	P, _ := Representable(chain(3), 2)
	A := Sub{{true}, {true}, {false}}
	B := Sub{{true}, {false}, {false}}
	got := P.Implies(A, B)
	if !Equal(got, B) {
		t.Errorf("A ⇒ B = %v", got)
	}
	C := P.Implies(B, A)
	if !Equal(C, P.All()) {
		t.Errorf("B ⇒ A = %v", C)
	}
}

// TestBoolean checks that Ω(c) has two elements at each c exactly for the
// groupoids among some small categories.
func TestBoolean(t *testing.T) {
	z3 := [][]int{{0, 1, 2}, {1, 2, 0}, {2, 0, 1}}
	idem := [][]int{{0, 1}, {1, 1}}
	for _, tc := range []struct {
		C        *Cat
		groupoid bool
	}{{Monoid(z3, 0), true}, {Monoid(idem, 0), false}, {chain(2), false}, {chain(1), true}, {Graphs(), false}} {
		boolean := true
		for c := 0; c < tc.C.Objects; c++ {
			if len(tc.C.Sieves(c)) != 2 {
				boolean = false
			}
		}
		if boolean != tc.groupoid {
			t.Errorf("Boolean %v, groupoid %v", boolean, tc.groupoid)
		}
	}
}

// TestExponential checks the worked examples on graphs: for the graph A
// with one edge 0 → 1, A^A has 4 vertices and 4 edges, and the power
// object of y(V) has 2 vertices and 4 edges.
func TestExponential(t *testing.T) {
	C := Graphs()
	A, _ := Representable(C, 1)
	if A.Size[0] != 2 || A.Size[1] != 1 {
		t.Fatalf("y(E) has %v", A.Size)
	}
	if got := Exponential(A, A); got[0] != 4 || got[1] != 4 {
		t.Errorf("A^A has %v, want [4 4]", got)
	}
	if got := len(Nat(A, A)); got != 1 {
		t.Errorf("%d maps A → A, want 1", got)
	}
	O, _ := Omega(C)
	yv, _ := Representable(C, 0)
	if got := Exponential(yv, O); got[0] != 2 || got[1] != 4 {
		t.Errorf("P y(V) has %v, want [2 4]", got)
	}
}

// TestGroupExponential checks the exponentials of Z/3-sets: Q^P is the set
// of all functions P → Q, and its global elements are the maps of G-sets.
func TestGroupExponential(t *testing.T) {
	z3 := mustCat(t, Monoid([][]int{{0, 1, 2}, {1, 2, 0}, {2, 0, 1}}, 0))
	y, _ := Representable(z3, 0)
	trivial := func(n int) *Presheaf {
		P := &Presheaf{C: z3, Size: []int{n}, Act: make([][]int, 3)}
		for g := range P.Act {
			for x := 0; x < n; x++ {
				P.Act[g] = append(P.Act[g], x)
			}
		}
		return P
	}
	two, one := trivial(2), trivial(1)
	cases := []struct {
		name         string
		P, Q         *Presheaf
		size, global int
	}{
		{"2^y", y, two, 8, 2},
		{"y^2", two, y, 9, 0},
		{"y^1", one, y, 3, 0},
		{"y^y", y, y, 27, 3},
	}
	for _, k := range cases {
		if got := Exponential(k.P, k.Q)[0]; got != k.size {
			t.Errorf("%s has %d elements, want %d", k.name, got, k.size)
		}
		if got := len(Nat(k.P, k.Q)); got != k.global {
			t.Errorf("%s has %d global elements, want %d", k.name, got, k.global)
		}
	}
}
