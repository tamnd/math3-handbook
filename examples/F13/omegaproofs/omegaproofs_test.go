package omegaproofs

import (
	"fmt"
	"math/rand"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F13/cutelim"
	"github.com/tamnd/math3-handbook/examples/F13/ordinals"
)

func want(t *testing.T, got any, want string) {
	t.Helper()
	if fmt.Sprint(got) != want {
		t.Errorf("got %v, want %s", got, want)
	}
}

func first(Rule) int { return 0 }

// TestSmall has the table of Section 4.8: the names on the path of first premises from the small name after two
// signs of elimination, with their ordinals and rules. It also has the names of the section before the elimination.
func TestSmall(t *testing.T) {
	h := Small(3)
	want(t, h.Ord(), "w+1")
	want(t, h.CutRank(), "2")
	e := Eliminate(h)
	want(t, e.Ord(), "w^(w+1)")
	want(t, e.Rule(), "repeat")
	r := e.Part(0)
	want(t, r, "R(E(Comb),E(Ex3(Id)))")
	want(t, r.Ord(), "w^w+w")
	want(t, r.Rule(), "cut: X(3)")
	want(t, r.Part(0), "I3(E(Comb))")
	want(t, r.Part(0).Ord(), "w^w")
	want(t, r.Part(0).Rule(), "repeat")
	want(t, r.Part(0).Part(0), "I3(E("+Tooth(h.Sub[0].F, 3).String()+"))")
	want(t, r.Part(0).Part(0).Ord(), "w^6")
	want(t, r.Part(1), "R(E(Comb),E(Id))")
	want(t, r.Part(1).Ord(), "w^w+1")
	want(t, r.Part(1).Rule(), "axiom")

	e2 := Eliminate(e)
	want(t, e2.CutRank(), "0")
	var ords, rules []string
	for _, g := range Path(e2, 100, first) {
		ords = append(ords, g.Ord().String())
		s, _, _ := strings.Cut(g.Rule().String(), ":")
		rules = append(rules, s)
	}
	want(t, strings.Join(ords, " "),
		"w^(w^(w+1)) w^(w^w+w) w^(w^w+1)+w^(w^w) w^(w^6) w^(w^5) w^(w^4) w^(w^3) w^(w^2) w^w w")
	want(t, strings.Join(rules, " "), "repeat repeat repeat exists 2 and exists 1 and exists 0 and axiom")
	p := Path(e2, 100, first)
	want(t, p[2], "R(E(I3(E(Comb))),E(R(E(Comb),E(Id))))")
	want(t, p[9].End(), "X(0), X(3), ¬X(0)")
}

// TestTwenty is the exercise on the first twenty names: the path for Small(n) has 2n + 4 names
// for n from 1 to 9, and the second premise of each step for ∧ on it is an axiom with the ordinal w.
func TestTwenty(t *testing.T) {
	for n := 1; n < 10; n++ {
		want(t, len(Path(WithoutCuts(Small(n)), 100, first)), fmt.Sprint(2*n+4))
	}
	p := Path(WithoutCuts(Small(8)), 100, first)
	want(t, p[3].Ord(), "w^(w^16)")
	want(t, p[18].Ord(), "w^w")
	want(t, p[19].Rule(), "axiom")

	for n := 1; n < 10; n++ {
		p := Path(WithoutCuts(Small(n)), 100, first)
		for i := 4; i < len(p)-1; i += 2 {
			q := p[i].Part(1)
			want(t, q.Rule(), "axiom")
			want(t, q.Ord(), "w")
		}
	}
}

// TestHeights has the heights of Section 4.4 for a formula A of rank r: 2r + 2n for the tooth n, w for the comb,
// w + 4 + k for the closure, and the numbers of the elimination in Section 4.5.
func TestHeights(t *testing.T) {
	x, y := cutelim.V("x"), cutelim.V("y")
	set := cutelim.Forall("x", cutelim.P("X", x))
	even := cutelim.Forall("x", cutelim.Exists("y", cutelim.Disj(
		cutelim.P("=", x, cutelim.F("+", y, y)), cutelim.P("=", x, cutelim.F("S", cutelim.F("+", y, y))))))
	for _, f := range []*Formula{set, even} {
		r := f.Rank() - 1
		for n := range 6 {
			want(t, Tooth(f, n).Ord(), fmt.Sprint(2*r+2*n))
			whole(t, Tooth(f, n), 3)
		}
		want(t, Induct(f).Ord(), "w")
		h := Closure(Value(Induction(f), nil), 0)
		want(t, h.Ord(), "w+4")
		want(t, len(h.End()), "1")
		whole(t, h, 3)
	}
	p := cutelim.Forall("x", cutelim.P("=", cutelim.F("+", x, y), cutelim.F("+", y, x)))
	h := Closure(cutelim.Forall("y", Induction(p)), 1)
	want(t, h.Ord(), "w+5")
	whole(t, h, 3)

	a := ordinals.Add(ordinals.Omega, ordinals.Nat(5))
	want(t, ordinals.Exp2(a), "w*32")
	want(t, ordinals.Exp2(ordinals.Exp2(a)), "w^32")
}

// whole checks each step of h, where only the premises 0 to width of the ω-rule are followed. The derivation must be
// small enough for this.
func whole(t *testing.T, h *Name, width int) {
	t.Helper()
	r := h.Rule()
	m := r.Premises()
	if m < 0 {
		m = width + 1
	}
	if m == 0 {
		if err := h.Local(0); err != nil {
			t.Fatal(err)
		}
	}
	for i := range m {
		if err := h.Local(i); err != nil {
			t.Fatal(err)
		}
		whole(t, h.Part(i), width)
	}
}

func axiomsOfQ() []*Formula {
	x, y, z, zero := cutelim.V("x"), cutelim.V("y"), cutelim.V("z"), Num(0)
	f, eq := cutelim.F, func(s, t Term) *Formula { return cutelim.P("=", s, t) }
	imp := func(a, b *Formula) *Formula { return cutelim.Disj(cutelim.Not(a), b) }
	less, sum := cutelim.P("<", x, y), cutelim.Exists("z", eq(f("+", x, f("S", z)), y))
	all := func(a *Formula) *Formula { return cutelim.Forall("x", a) }
	all2 := func(a *Formula) *Formula { return all(cutelim.Forall("y", a)) }
	return []*Formula{
		all(cutelim.Not(eq(f("S", x), zero))),
		all2(imp(eq(f("S", x), f("S", y)), eq(x, y))),
		all(cutelim.Disj(eq(x, zero), cutelim.Exists("y", eq(x, f("S", y))))),
		all(eq(f("+", x, zero), x)),
		all2(eq(f("+", x, f("S", y)), f("S", f("+", x, y)))),
		all(eq(f("*", x, zero), zero)),
		all2(eq(f("*", x, f("S", y)), f("+", f("*", x, y), x))),
		all2(cutelim.Conj(imp(less, sum), imp(sum, less))),
	}
}

// TestAxiomsOfQ checks the derivations of the eight axioms for the premises 0 to 7 of each ω-rule.
func TestAxiomsOfQ(t *testing.T) {
	for _, f := range axiomsOfQ() {
		whole(t, Truth(f), 7)
	}
	want(t, Truth(axiomsOfQ()[7]).Ord(), "5")
}

func zeroPlus(t *testing.T) *Name {
	d, j, q4, q5 := LeftIdentity()
	if err := cutelim.Check(d); err != nil {
		t.Fatal(err)
	}
	return Theorem(Finite(d, nil), Closure(Value(j, nil), 0), Truth(q4), Truth(q5))
}

// TestLeftIdentity has the numbers of Section 4.9 for the proof of ∀x (0 + x = x) by induction.
func TestLeftIdentity(t *testing.T) {
	d, j, _, _ := LeftIdentity()
	want(t, d.Height(), "7")
	want(t, d.CutRank(), "0")
	want(t, j.Rank(), "4")
	h := zeroPlus(t)
	want(t, h.End(), "∀x.0 +(0,x.0)=x.0")
	want(t, h.Ord(), "w+7")
	want(t, h.CutRank(), "5")
	e := WithoutCuts(h)
	want(t, e.Ord(), "w^(w^(w^(w^(w^(w+7)))))")
	p := Path(e, 100, func(r Rule) int {
		if r.Kind == AllR {
			return 5
		}
		return 0
	})
	n := 0
	for p[n].Rule().Kind == RepR {
		n++
	}
	want(t, n, "8")
	want(t, p[n].Rule(), "omega: ∀x.0 +(0,x.0)=x.0")
	want(t, len(p)-1, "9")
	want(t, p[len(p)-1].End().Has(cutelim.P("=", Num(5), Num(5))), "true")
}

// random gives a formula of rank at most depth. Its free variables are in vars.
func random(r *rand.Rand, depth int, vars []string) *Formula {
	term := func() Term {
		t := Num(r.Intn(3))
		if len(vars) > 0 && r.Intn(4) > 0 {
			t = cutelim.V(vars[r.Intn(len(vars))])
		}
		switch r.Intn(4) {
		case 0:
			t = cutelim.F("S", t)
		case 1:
			t = cutelim.F("+", t, t)
		}
		return t
	}
	if depth == 0 || r.Intn(8) == 0 {
		f := cutelim.P("X", term())
		switch r.Intn(4) {
		case 0:
			f = cutelim.P("=", term(), term())
		case 1:
			f = cutelim.P("<", term(), term())
		}
		if r.Intn(2) == 0 {
			return cutelim.Not(f)
		}
		return f
	}
	x := fmt.Sprintf("v%d", len(vars))
	switch r.Intn(4) {
	case 0:
		return cutelim.Conj(random(r, depth-1, vars), random(r, depth-1, vars))
	case 1:
		return cutelim.Disj(random(r, depth-1, vars), random(r, depth-1, vars))
	case 2:
		return cutelim.Forall(x, random(r, depth-1, append(vars[:len(vars):len(vars)], x)))
	default:
		return cutelim.Exists(x, random(r, depth-1, append(vars[:len(vars):len(vars)], x)))
	}
}

// samples has the name of zeroPlus, small names, and names with cuts on random formulas and on random inductions.
func samples(t *testing.T, r *rand.Rand) []*Name {
	hs := []*Name{zeroPlus(t), Small(3), Small(8)}
	for range 47 {
		f := Value(random(r, 3, nil), nil)
		all := Value(cutelim.Forall("x", random(r, 2, []string{"x"})), nil)
		id := Cut(f, Identity(f), Identity(f))
		n := r.Intn(4)
		use := Cut(all, Induct(all), Exists(cutelim.Not(all), n, Identity(at(all, n))))
		b := cutelim.Conj(f, all)
		hs = append(hs, Cut(b, And(b, id, Induct(all)), Or(cutelim.Not(b), 1, use)))
	}
	return hs
}

// TestPaths goes along 1000 random paths, half of them in derivations with cuts and half after the elimination. The
// premises of an ω-rule are chosen from 0 to 5. Each step is checked by Local, so the ordinals go down. After the
// elimination no step is a cut and each formula is a subformula of the first sequent.
func TestPaths(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	hs := samples(t, r)
	longest, steps := 0, 0
	for n := range 1000 {
		h := hs[n/2%len(hs)]
		if n%2 == 1 {
			h = WithoutCuts(h)
		}
		end, k := h.End(), 0
		for rule := h.Rule(); rule.Kind != AxR; k++ {
			c := 0
			switch rule.Premises() {
			case 2:
				c = r.Intn(2)
			case -1:
				c = r.Intn(6)
			}
			if err := h.Local(c); err != nil {
				t.Fatal(err)
			}
			h = h.Part(c)
			if rule = h.Rule(); n%2 == 0 {
				continue
			}
			if h.CutRank() > 0 || rule.Kind == CutR {
				t.Fatalf("a cut in %s", h)
			}
			for _, f := range h.End() {
				if !partOf(f, end) {
					t.Fatalf("%s is no subformula of %s", f, end)
				}
			}
		}
		if err := h.Local(0); err != nil {
			t.Fatal(err)
		}
		longest, steps = max(longest, k), steps+k
	}
	t.Logf("%d steps, longest path %d", steps, longest)
}

func partOf(f *Formula, s Sequent) bool {
	for _, g := range s {
		if sub(f, g) {
			return true
		}
	}
	return false
}

// sub says whether f is a subformula of g, where an instance of a quantified formula for a number counts as a part.
func sub(f, g *Formula) bool {
	if f.Eq(g) {
		return true
	}
	switch g.Op {
	case cutelim.And, cutelim.Or:
		return sub(f, g.A) || sub(f, g.B)
	case cutelim.All, cutelim.Ex:
		for n := range largest(f) + 1 {
			if sub(f, at(g, n)) {
				return true
			}
		}
	}
	return false
}
