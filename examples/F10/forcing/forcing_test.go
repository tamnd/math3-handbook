package forcing

import (
	"math/rand"
	"testing"
)

func mustCat(t *testing.T, C *Cat) *Cat {
	t.Helper()
	if err := C.Check(); err != nil {
		t.Fatal(err)
	}
	return C
}

// two is the monoid {1, e} with e e = e; arrow 0 is the unit.
func two() *Cat { return Monoid([][]int{{0, 1}, {1, 1}}, 0) }

// z2 is the group with two elements; arrow 0 is the unit.
func z2() *Cat { return Monoid([][]int{{0, 1}, {1, 0}}, 0) }

// discrete is the space {p, q} with all subsets open: 0 = ∅, 1 = {p},
// 2 = {q}, 3 = {p, q}.
func discrete() (*Cat, Topology) { return Opens([]uint{0, 1, 2, 3}) }

// sierpinski is the space {p, q} with the open sets ∅, {p}, {p, q}.
func sierpinski() (*Cat, Topology) { return Opens([]uint{0, 1, 3}) }

// withOmega returns the model whose only sort is Ω_J, with the relation 0
// "p is true".
func withOmega(C *Cat, J Topology) *Model {
	O, closed := C.Omega(J)
	M := &Model{C: C, J: J, Sorts: []Presheaf{O}}
	M.Rels = []Relation{M.HoldsRel(0, closed)}
	return M
}

// TestSites checks the categories and topologies of the tests.
func TestSites(t *testing.T) {
	for _, C := range []*Cat{Chain(4), Graphs(), two(), z2()} {
		mustCat(t, C)
		if !C.IsTopology(C.Trivial()) {
			t.Error("the trivial topology fails an axiom")
		}
	}
	for _, mk := range []func() (*Cat, Topology){discrete, sierpinski} {
		C, J := mk()
		mustCat(t, C)
		if !C.IsTopology(J) {
			t.Error("the open cover topology fails an axiom")
		}
	}
}

// TestOmegaSizes checks Ω_J against Chapters 1 and 3: k + 2 sieves at
// stage k of a chain, 2 and 5 truth values for graphs, and for a space
// one closed sieve for each open subset of U.
func TestOmegaSizes(t *testing.T) {
	C := Chain(5)
	O, _ := C.Omega(C.Trivial())
	for k := 0; k < 5; k++ {
		if O.Size[k] != k+2 {
			t.Errorf("chain stage %d: %d truth values", k, O.Size[k])
		}
	}
	G := Graphs()
	if O, _ := G.Omega(G.Trivial()); O.Size[0] != 2 || O.Size[1] != 5 {
		t.Errorf("graphs: %v truth values, want [2 5]", O.Size)
	}
	D, J := discrete()
	OD, _ := D.Omega(J)
	if OD.Size[0] != 1 || OD.Size[1] != 2 || OD.Size[2] != 2 || OD.Size[3] != 4 {
		t.Errorf("discrete space: %v truth values, want [1 2 2 4]", OD.Size)
	}
	if err := C.CheckPresheaf(O); err != nil {
		t.Error(err)
	}
	if err := D.CheckPresheaf(OD); err != nil {
		t.Error(err)
	}
}

// TestExcludedMiddle checks that "for all p, p or not p" is valid exactly
// in the Boolean examples, and that its double negation is always valid.
func TestExcludedMiddle(t *testing.T) {
	p := Rel(0, "p")
	em := All("p", 0, Disj(p, Neg(p)))
	nnem := All("p", 0, Neg(Neg(Disj(p, Neg(p)))))
	type site struct {
		name    string
		C       *Cat
		J       Topology
		boolean bool
	}
	D, JD := discrete()
	S, JS := sierpinski()
	sites := []site{
		{"chain", Chain(3), Chain(3).Trivial(), false},
		{"graphs", Graphs(), Graphs().Trivial(), false},
		{"monoid", two(), two().Trivial(), false},
		{"group", z2(), z2().Trivial(), true},
		{"discrete space", D, JD, true},
		{"Sierpinski space", S, JS, false},
	}
	for _, s := range sites {
		M := withOmega(s.C, s.J)
		if M.Valid(em) != s.boolean {
			t.Errorf("%s: excluded middle valid = %v", s.name, !s.boolean)
		}
		if !M.Valid(nnem) {
			t.Errorf("%s: double negation of excluded middle not valid", s.name)
		}
	}
}

// TestFiniteChain checks the exercise on chains: on a finite chain,
// "for all p, p or not p" holds at the last stage 0 only, and its negation
// holds at no stage.
func TestFiniteChain(t *testing.T) {
	p := Rel(0, "p")
	em := All("p", 0, Disj(p, Neg(p)))
	for n := 1; n <= 5; n++ {
		C := Chain(n)
		M := withOmega(C, C.Trivial())
		if got := M.Stages(em); len(got) != 1 || got[0] != 0 {
			t.Errorf("chain %d: excluded middle at %v", n, got)
		}
		if got := M.Stages(Neg(em)); len(got) != 0 {
			t.Errorf("chain %d: its negation at %v", n, got)
		}
	}
}

// TestSentencesOfMonoid checks that for the monoid {1, e} each sentence
// below is decided, although Ω is not Boolean: Sub(1) has two elements.
func TestSentencesOfMonoid(t *testing.T) {
	M := withOmega(two(), two().Trivial())
	p, q := Rel(0, "p"), Rel(0, "q")
	sentences := []*Formula{
		All("p", 0, Disj(p, Neg(p))),
		Some("p", 0, Conj(Neg(p), Neg(Neg(p)))),
		All("p", 0, Implies(Neg(Neg(p)), p)),
		All("p", 0, Some("q", 0, Conj(Implies(q, p), Neg(Equal("p", "q"))))),
		Some("p", 0, Neg(Disj(p, Neg(p)))),
		All("p", 0, All("q", 0, Disj(Implies(p, q), Implies(q, p)))),
	}
	for i, s := range sentences {
		if !M.Valid(Disj(s, Neg(s))) {
			t.Errorf("sentence %d is not decided", i)
		}
	}
	if M.Valid(sentences[0]) {
		t.Error("excluded middle for p should fail")
	}
}

// TestDoubleNegationOnChain checks the example of Section 6.3: on a chain
// with four stages, y(0) has an element only at the last stage 0, so "there
// is x" holds only there, and its double negation holds at each stage.
func TestDoubleNegationOnChain(t *testing.T) {
	C := Chain(4)
	M := &Model{C: C, J: C.Trivial(), Sorts: []Presheaf{C.Representable(0)}}
	ex := Some("x", 0, T())
	if got := M.Stages(ex); len(got) != 1 || got[0] != 0 {
		t.Errorf("there is x: stages %v", got)
	}
	if !M.Valid(Neg(Neg(ex))) {
		t.Error("not not there is x should hold at each stage")
	}
	if got := M.Stages(Neg(ex)); len(got) != 0 {
		t.Errorf("not there is x: stages %v", got)
	}
}

// TestCovers checks the clauses with a cover on the discrete space
// {p, q}: A and B hold on {p} and on {q}, so "A or B" holds on the whole
// space, where neither holds; and "false" holds exactly at ∅.
func TestCovers(t *testing.T) {
	C, J := discrete()
	one := C.Constant(1)
	inA := func(c int, _ []int) bool { return c == 0 || c == 1 }
	inB := func(c int, _ []int) bool { return c == 0 || c == 2 }
	M := &Model{C: C, J: J, Sorts: []Presheaf{one},
		Rels: []Relation{{Sorts: []int{0}, In: inA}, {Sorts: []int{0}, In: inB}}}
	env := Env{"x": {0, 0}}
	if !M.Forces(3, env, Disj(Rel(0, "x"), Rel(1, "x"))) {
		t.Error("A or B should hold on X")
	}
	if M.Forces(3, env, Rel(0, "x")) || M.Forces(3, env, Rel(1, "x")) {
		t.Error("neither A nor B holds on X")
	}
	if got := M.Stages(F()); len(got) != 1 || got[0] != 0 {
		t.Errorf("false holds at %v, want [0]", got)
	}
}

// TestGraphs checks the example of Section 6.3. For the graph with one
// edge from a to b, "there is x" holds at V and at E, so it is valid,
// though the graph has no loop, so no global element. For a graph with
// vertices and no edges it holds at V only.
func TestGraphs(t *testing.T) {
	G := Graphs()
	edge := G.Representable(1)
	ex := Some("x", 0, T())
	M := &Model{C: G, J: G.Trivial(), Sorts: []Presheaf{edge}}
	if !M.Valid(ex) {
		t.Error("there is x should be valid for an edge")
	}
	loops := 0
	for e := 0; e < edge.Size[1]; e++ {
		if edge.Act[2][e] == edge.Act[3][e] {
			loops++
		}
	}
	if loops != 0 {
		t.Errorf("an edge has %d loops", loops)
	}
	dots := Presheaf{Size: []int{2, 0}, Act: [][]int{{0, 1}, {}, {}, {}}}
	M = &Model{C: G, J: G.Trivial(), Sorts: []Presheaf{dots}}
	if got := M.Stages(ex); len(got) != 1 || got[0] != 0 {
		t.Errorf("two dots: there is x at %v", got)
	}
}

// TestTwoVertices checks an exercise: for the graph with the vertices u, v
// and the edges u -> v and u -> u, "there are x and y with not x = y" holds
// at V and fails at E, since the two edges have the same source.
func TestTwoVertices(t *testing.T) {
	G := Graphs()
	// vertices u = 0, v = 1; edges 0: u -> v, 1: u -> u
	P := Presheaf{Size: []int{2, 2}, Act: [][]int{{0, 1}, {0, 1}, {0, 0}, {1, 0}}}
	if err := G.CheckPresheaf(P); err != nil {
		t.Fatal(err)
	}
	M := &Model{C: G, J: G.Trivial(), Sorts: []Presheaf{P}}
	two := Some("x", 0, Some("y", 0, Neg(Equal("x", "y"))))
	if got := M.Stages(two); len(got) != 1 || got[0] != 0 {
		t.Errorf("two different elements at %v, want [0]", got)
	}
}

// TestGroupAction checks the example of Section 6.9: the group with two
// elements acting on itself. "There is x" holds, and no element is fixed,
// so the epi to 1 has no section.
func TestGroupAction(t *testing.T) {
	C := z2()
	X := Presheaf{Size: []int{2}, Act: [][]int{{0, 1}, {1, 0}}}
	if err := C.CheckPresheaf(X); err != nil {
		t.Fatal(err)
	}
	M := &Model{C: C, J: C.Trivial(), Sorts: []Presheaf{X}}
	if !M.Valid(Some("x", 0, T())) {
		t.Error("there is x should hold")
	}
	for x := 0; x < 2; x++ {
		if X.Act[1][x] == x {
			t.Errorf("%d is fixed", x)
		}
	}
}

// TestImplicationOnTree checks the figure of Section 6.3: the root 2 with
// the two later stages 0 and 1. P holds at 0, Q holds at 0, so P ⇒ Q holds
// at the root; Q' holds nowhere, and P ⇒ Q' fails at the root.
func TestImplicationOnTree(t *testing.T) {
	C := Poset(3, func(a, b int) bool { return a == b || b == 2 })
	mustCat(t, C)
	at := func(stages ...int) Relation {
		return Relation{Sorts: []int{0}, In: func(c int, _ []int) bool {
			for _, s := range stages {
				if s == c {
					return true
				}
			}
			return false
		}}
	}
	M := &Model{C: C, J: C.Trivial(), Sorts: []Presheaf{C.Constant(1)},
		Rels: []Relation{at(0), at(0), at()}}
	env := Env{"x": {0, 0}}
	if !M.Forces(2, env, Implies(Rel(0, "x"), Rel(1, "x"))) {
		t.Error("P implies Q should hold at the root")
	}
	if M.Forces(2, env, Implies(Rel(0, "x"), Rel(2, "x"))) {
		t.Error("P implies Q' should fail at the root")
	}
	if !M.Forces(2, env, Neg(Rel(2, "x"))) || M.Forces(2, env, Neg(Rel(0, "x"))) {
		t.Error("negations at the root")
	}
}

// TestEmptySort checks Section 6.4: with a sort that is empty, "for all y,
// false" holds and "there is y" fails, while in the context with y the
// sequent from "for all" to "there is" holds, since there is no tuple.
func TestEmptySort(t *testing.T) {
	C := Chain(1)
	empty := Presheaf{Size: []int{0}, Act: [][]int{{}}}
	M := &Model{C: C, J: C.Trivial(), Sorts: []Presheaf{empty}}
	all := All("y", 0, F())
	ex := Some("y", 0, F())
	if !M.Valid(all) || M.Valid(Implies(all, ex)) {
		t.Error("for all does not give there is in the empty context")
	}
	if got := M.Truth([]Var{{"y", 0}}, Implies(all, ex)); len(got[0]) != 0 {
		t.Error("the context with y has no tuples")
	}
}

// randFormula returns a random formula with the free variable x of sort 0,
// the relations 0 and 1 on sort 0, and quantifiers over sort 0.
func randFormula(r *rand.Rand, depth int, vars []string) *Formula {
	if depth == 0 || r.Intn(4) == 0 {
		v := vars[r.Intn(len(vars))]
		switch r.Intn(5) {
		case 0:
			return T()
		case 1:
			return F()
		case 2:
			return Equal(v, vars[r.Intn(len(vars))])
		default:
			return Rel(r.Intn(2), v)
		}
	}
	a := func() *Formula { return randFormula(r, depth-1, vars) }
	switch r.Intn(5) {
	case 0:
		return Conj(a(), a())
	case 1:
		return Disj(a(), a())
	case 2:
		return Implies(a(), a())
	default:
		y := string(rune('a' + len(vars)))
		inner := randFormula(r, depth-1, append(append([]string{}, vars...), y))
		if r.Intn(2) == 0 {
			return Some(y, 0, inner)
		}
		return All(y, 0, inner)
	}
}

// sheafModels returns models whose sort is a sheaf and whose two relations
// are subsheaves: the truth values Ω_J with "p is true" and "not p".
func sheafModels() []*Model {
	D, JD := discrete()
	S, JS := sierpinski()
	var out []*Model
	for _, s := range []struct {
		C *Cat
		J Topology
	}{{Chain(3), Chain(3).Trivial()}, {Graphs(), Graphs().Trivial()}, {two(), two().Trivial()}, {D, JD}, {S, JS}} {
		M := withOmega(s.C, s.J)
		M.Rels = append(M.Rels, Relation{Sorts: []int{0}, In: func(c int, xs []int) bool {
			return M.Forces(c, Env{"p": {0, xs[0]}}, Neg(Rel(0, "p")))
		}})
		out = append(out, M)
	}
	return out
}

// TestLocal checks the proposition that truth is stable under restriction
// and local: for random formulas, the set of the elements that force a
// formula is a subpresheaf, and it is closed for J.
func TestLocal(t *testing.T) {
	r := rand.New(rand.NewSource(6))
	for _, M := range sheafModels() {
		C, P := M.C, M.Sorts[0]
		for k := 0; k < 60; k++ {
			phi := randFormula(r, 3, []string{"x"})
			forced := func(c, x int) bool { return M.Forces(c, Env{"x": {0, x}}, phi) }
			for c := 0; c < C.Objects; c++ {
				for x := 0; x < P.Size[c]; x++ {
					var S Sieve
					for _, f := range C.Into(c) {
						if forced(C.Dom[f], P.Act[f][x]) {
							S |= 1 << uint(f)
						}
					}
					if forced(c, x) && S != C.Max(c) {
						t.Fatalf("not stable under restriction")
					}
					if M.J[c][S] && !forced(c, x) {
						t.Fatalf("not local")
					}
				}
			}
		}
	}
}

// TestSoundness checks some derivable sequents in context x on random
// formulas: distributivity, the law of Frobenius, double negation of
// excluded middle, and from "for all y" to "there is y" in the context x, y.
func TestSoundness(t *testing.T) {
	r := rand.New(rand.NewSource(7))
	for _, M := range sheafModels() {
		for k := 0; k < 40; k++ {
			a := randFormula(r, 2, []string{"x"})
			b := randFormula(r, 2, []string{"x"})
			c := randFormula(r, 2, []string{"x"})
			bxy := randFormula(r, 2, []string{"x", "y"})
			seqs := []*Formula{
				Implies(Conj(a, Disj(b, c)), Disj(Conj(a, b), Conj(a, c))),
				Implies(Some("y", 0, Conj(a, bxy)), Conj(a, Some("y", 0, bxy))),
				Implies(Conj(a, Some("y", 0, bxy)), Some("y", 0, Conj(a, bxy))),
				Neg(Neg(Disj(a, Neg(a)))),
				Implies(Neg(Disj(a, b)), Conj(Neg(a), Neg(b))),
			}
			for i, s := range seqs {
				if got := M.Truth([]Var{{"x", 0}}, s); !full(M, got, 1) {
					t.Fatalf("sequent %d fails", i)
				}
			}
			s := Implies(All("y", 0, bxy), bxy)
			if got := M.Truth([]Var{{"x", 0}, {"y", 0}}, s); !full(M, got, 2) {
				t.Fatal("for all y gives each y")
			}
		}
	}
}

// full reports whether truth holds all tuples of n elements of sort 0.
func full(M *Model, truth [][][]int, n int) bool {
	for c := range truth {
		want := 1
		for i := 0; i < n; i++ {
			want *= M.Sorts[0].Size[c]
		}
		if len(truth[c]) != want {
			return false
		}
	}
	return true
}

// TestLoops checks the example of Section 6.3 on loops. The graph has the
// vertices u, v, a loop at u and an edge from u to v. The subgraph L holds
// the loops and the vertices that carry one. "For all x, x in L" holds at
// V when each vertex has a loop, and at E when each edge is a loop.
func TestLoops(t *testing.T) {
	G := Graphs()
	all := All("x", 0, Rel(0, "x"))
	some := Some("x", 0, Rel(0, "x"))
	// vertices u = 0, v = 1; edges 0: u -> u, 1: u -> v, 2: v -> v
	for _, c := range []struct {
		edges    int
		wantAll  []int
		wantSome bool
	}{{2, nil, true}, {3, []int{0}, true}} {
		P := Presheaf{Size: []int{2, c.edges}, Act: [][]int{{0, 1}, []int{0, 1, 2}[:c.edges], []int{0, 0, 1}[:c.edges], []int{0, 1, 1}[:c.edges]}}
		if err := G.CheckPresheaf(P); err != nil {
			t.Fatal(err)
		}
		loop := func(e int) bool { return P.Act[2][e] == P.Act[3][e] }
		inL := func(s int, xs []int) bool {
			if s == 1 {
				return loop(xs[0])
			}
			for e := 0; e < c.edges; e++ {
				if loop(e) && P.Act[2][e] == xs[0] {
					return true
				}
			}
			return false
		}
		M := &Model{C: G, J: G.Trivial(), Sorts: []Presheaf{P}, Rels: []Relation{{Sorts: []int{0}, In: inL}}}
		if got := M.Stages(all); len(got) != len(c.wantAll) || (len(got) == 1 && got[0] != c.wantAll[0]) {
			t.Errorf("%d edges: for all x in L at %v", c.edges, got)
		}
		if M.Valid(some) != c.wantSome {
			t.Errorf("%d edges: there is x in L", c.edges)
		}
	}
}
