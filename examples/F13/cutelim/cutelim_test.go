package cutelim

import (
	"fmt"
	"math/rand"
	"testing"
)

func check(t *testing.T, d *Derivation) {
	t.Helper()
	if err := Check(d); err != nil {
		t.Fatal(err)
	}
}

// The derivations of Section sec:focl-lower-bound: heights, sizes, and the instances of the first axiom that stand in
// the derivation after the elimination of the cut.
func TestShort(t *testing.T) {
	towers := []int{1, 2, 4, 16}
	// the table of the section: height and size with the cut, and after the elimination
	before := [][2]int{{4, 9}, {18, 39}, {27, 93}, {33, 195}, {41, 393}}
	after := [][2]int{{2, 3}, {11, 16}, {26, 47}, {104, 186}}
	for k := 0; k <= 8; k++ {
		d := Short(k)
		check(t, d)
		if h := d.Height(); h > 8*k+11 {
			t.Errorf("k = %d: height %d", k, h)
		}
		if d.CutRank() != 4*k+3 {
			t.Errorf("k = %d: cut rank %d", k, d.CutRank())
		}
		if k < len(before) && before[k] != [2]int{d.Height(), d.Size()} {
			t.Errorf("k = %d: height %d, size %d, want %v", k, d.Height(), d.Size(), before[k])
		}
	}
	for k := 0; k <= 3; k++ {
		d, most := Short(k), 0
		for r := d.CutRank() - 1; r >= 0; r-- { // the loop of Eliminate, with the size after each level
			d = Lower(d, r)
			most = max(most, d.Size())
		}
		check(t, d)
		if k == 3 && most != 901 {
			t.Errorf("at most %d sequents at the end of a level, want 901", most)
		}
		n := len(d.Terms(NotHyp1))
		if after[k] != [2]int{d.Height(), d.Size()} {
			t.Errorf("k = %d: after elimination height %d, size %d, want %v", k, d.Height(), d.Size(), after[k])
		}
		if d.CutRank() != 0 || n != towers[k] {
			t.Errorf("k = %d: cut rank %d, %d instances", k, d.CutRank(), n)
		}
	}
}

func random(r *rand.Rand, depth int, vars []string) *Formula {
	term := func() Term {
		t := V(vars[r.Intn(len(vars))])
		if r.Intn(3) == 0 {
			t = F("f", t)
		}
		return t
	}
	if depth == 0 || r.Intn(6) == 0 {
		var f *Formula
		switch r.Intn(4) {
		case 0:
			f = P("=", term(), term())
		case 1:
			f = P("Q", term(), term())
		default:
			f = P("P", term())
		}
		if r.Intn(2) == 0 {
			return Not(f)
		}
		return f
	}
	x := fmt.Sprintf("v%d", len(vars))
	switch r.Intn(4) {
	case 0:
		return Conj(random(r, depth-1, vars), random(r, depth-1, vars))
	case 1:
		return Disj(random(r, depth-1, vars), random(r, depth-1, vars))
	case 2:
		return Forall(x, random(r, depth-1, append(vars, x)))
	default:
		return Exists(x, random(r, depth-1, append(vars, x)))
	}
}

func pow2(n int) int {
	if n > 30 {
		return 1 << 30
	}
	return 1 << n
}

// Random derivations with cuts: d derives f, g with cuts, and the elimination keeps the bound of each step.
func TestEliminateRandom(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for n := 0; n < 300; n++ {
		f, g := random(r, 3, []string{"u", "w"}), random(r, 2, []string{"u", "w"})
		// f, Not(f) by a cut on f, and by a cut on f with a formula g in the context, joined by cuts on parts
		s := Seq(f, Not(f))
		d := CutOf(s, f, Identity(f), Identity(f))
		h := Disj(f, g)
		nh := Not(h)
		left := OrOf(s.Plus(h), h, f, Identity(f))
		right := AndOf(s.Plus(nh), nh, d, CutOf(s.Plus(Not(g)), g, Weaken(d, s.Plus(g)), d))
		right = AndOf(s.Plus(nh), nh, d, right.Prem[1])
		d = CutOf(s, h, left, right)
		check(t, d)
		for rk := d.CutRank() - 1; rk >= 0; rk-- {
			e := Lower(d, rk)
			check(t, e)
			if e.CutRank() > rk || e.Height() > pow2(d.Height()) {
				t.Fatalf("height %d to %d, rank %d", d.Height(), e.Height(), e.CutRank())
			}
			d = e
		}
	}
}

// Reduce keeps the bound a + b on pairs of derivations with a cut formula of each form.
func TestReduceBound(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for n := 0; n < 300; n++ {
		c := random(r, 4, []string{"u", "w"})
		s := Seq(c, Not(c), random(r, 2, []string{"a0", "u"}))
		d, e := Weaken(Identity(c), s), Weaken(Identity(c), s)
		if n%2 == 0 { // a last step with a free choice
			g := Forall("a0", Disj(c, P("P", V("a0"))))
			s = s.Plus(g)
			d = AllOf(s, g, "a1", Or2Of(s.Plus(g.Inst(V("a1"))), g.Inst(V("a1")), d))
		}
		x := Reduce(d, e, c, s)
		check(t, x)
		if x.Height() > d.Height()+e.Height() || x.CutRank() > c.Rank() {
			t.Fatalf("heights %d + %d gave %d", d.Height(), e.Height(), x.Height())
		}
	}
}

func TestIdentityHeight(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for n := 0; n < 500; n++ {
		f := random(r, 4, []string{"u"})
		d := Identity(f)
		check(t, d)
		if d.Height() != 2*f.Rank() {
			t.Fatalf("%s: height %d, rank %d", f, d.Height(), f.Rank())
		}
	}
}

func TestAxiom(t *testing.T) {
	a, b, c := F("a"), F("b"), F("c")
	fa, fb := F("f", a), F("f", b)
	for _, x := range []struct {
		s    Sequent
		want bool
	}{
		{Seq(P("P", a), N("P", a)), true},
		{Seq(P("P", a), N("P", b)), false},
		{Seq(P("P", a), N("P", b), N("=", a, b)), true},
		{Seq(P("=", a, a)), true},
		{Seq(P("=", a, b)), false},
		{Seq(P("=", fa, fb), N("=", b, a)), true},
		{Seq(P("=", a, c), N("=", a, b), N("=", c, b)), true},
		// f(f(f(a))) = a and f(f(f(f(f(a))))) = a give f(a) = a
		{Seq(P("=", fa, a), N("=", F("f", F("f", fa)), a), N("=", F("f", F("f", F("f", F("f", fa)))), a)), true},
		{Seq(P("=", fa, a), N("=", F("f", F("f", fa)), a), N("=", F("f", F("f", F("f", fa))), a)), true},
		{Seq(P("=", fa, a), N("=", F("f", fa), a), N("=", F("f", F("f", F("f", fa))), a)), false},
		{Seq(True), true},
		{Seq(False), false},
		{Seq(), false},
	} {
		if Axiom(x.s) != x.want {
			t.Errorf("Axiom(%s) = %v", x.s, !x.want)
		}
	}
}

// The checker refuses a wrong eigenvariable, a wrong part and a wrong axiom.
func TestCheckRefuses(t *testing.T) {
	x := V("x")
	all := Forall("x", P("P", x))
	bad := []*Derivation{
		AxOf(Seq(P("P", x))),
		{Rule: AllR, Seq: Seq(N("P", x), all), Main: all, Var: "x", Prem: []*Derivation{AxOf(Seq(N("P", x), P("P", x)))}},
		{Rule: OrR, Seq: Seq(N("P", x), Disj(P("Q", x), P("Q", x))), Main: Disj(P("Q", x), P("Q", x)), Side: P("P", x),
			Prem: []*Derivation{AxOf(Seq(N("P", x), P("P", x)))}},
	}
	for _, d := range bad {
		if Check(d) == nil {
			t.Errorf("accepted: %s", d.Seq)
		}
	}
}
