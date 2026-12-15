package sat

import (
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F2/formula"
)

// entails decides Γ ⊨ φ by the truth table of the implication from the conjunction of Γ to φ.
func entails(gamma []*formula.Formula, phi *formula.Formula) bool {
	f := phi
	for _, g := range gamma {
		f = formula.Impl(g, f)
	}
	return formula.Tautology(f)
}

// The tautologies of F1, Chapter 1 have no countermodel, and the other formulas have one.
func TestCountermodelTautologies(t *testing.T) {
	yes := []string{
		"(p ∨ ¬p)",
		"¬(p ∧ ¬p)",
		"((p → q) ↔ (¬q → ¬p))",
		"(¬(p ∧ q) ↔ (¬p ∨ ¬q))",
		"(¬(p ∨ q) ↔ (¬p ∧ ¬q))",
		"((p ∧ (p → q)) → q)",
		"(((p → q) ∧ (q → r)) → (p → r))",
		"((p → q) ↔ (¬p ∨ q))",
		"(¬¬p ↔ p)",
		"((p ∧ (q ∨ r)) ↔ ((p ∧ q) ∨ (p ∧ r)))",
		"(⊥ → p)",
		"(((p → q) → p) → p)",
	}
	for _, s := range yes {
		if a, ok := Countermodel(nil, formula.MustParse(s)); ok {
			t.Errorf("%s is a tautology, but Countermodel gives %v", s, a)
		}
	}
	gamma := []*formula.Formula{formula.MustParse("(p → q)"), formula.MustParse("q")}
	a, ok := Countermodel(gamma, formula.MustParse("p"))
	if !ok || a["p"] != 0 || a["q"] != 1 {
		t.Errorf("p → q, q do not entail p: want p = 0, q = 1, got %v", a)
	}
}

// On random sets Γ and formulas φ, Countermodel agrees with the truth table, and each assignment that it returns
// satisfies Γ and not φ. The test runs until it has met 100 non-consequences.
func TestCountermodelRandom(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	found := 0
	for found < 100 {
		m := 1 + r.Intn(6)
		var gamma []*formula.Formula
		for range r.Intn(4) {
			gamma = append(gamma, random(r, 1+r.Intn(8), m))
		}
		phi := random(r, 1+r.Intn(8), m)
		a, ok := Countermodel(gamma, phi)
		if ok == entails(gamma, phi) {
			t.Fatalf("Countermodel(%v, %v) = %v, but the table says otherwise", gamma, phi, ok)
		}
		if !ok {
			continue
		}
		found++
		for _, g := range gamma {
			if g.Eval(a) != 1 {
				t.Fatalf("the countermodel %v of %v does not satisfy %v", a, phi, g)
			}
		}
		if phi.Eval(a) != 0 {
			t.Fatalf("the countermodel %v satisfies %v", a, phi)
		}
	}
}

// Branch finds a branch exactly when Γ is satisfiable, and the branch satisfies Γ.
func TestBranch(t *testing.T) {
	r := rand.New(rand.NewSource(6))
	vars := []string{"p1", "p2", "p3", "p4", "p5", "p6"}
	for range 300 {
		var gamma []*formula.Formula
		for range 1 + r.Intn(5) {
			gamma = append(gamma, random(r, 1+r.Intn(6), len(vars)))
		}
		a, nodes, ok := Branch(gamma, vars)
		f := formula.Falsum()
		for _, g := range gamma {
			f = formula.Impl(g, f)
		}
		if ok == formula.Tautology(f) {
			t.Fatalf("Branch(%v) = %v, but the table says otherwise", gamma, ok)
		}
		if nodes > 1<<(len(vars)+1)-1 {
			t.Fatalf("Branch visits %d nodes, more than the tree has", nodes)
		}
		for _, g := range gamma {
			if ok && g.Eval(a) != 1 {
				t.Fatalf("the branch %v does not satisfy %v", a, g)
			}
		}
	}
	// The example of the text: p ∨ q, ¬p, q → r in the order p, q, r.
	gamma := []*formula.Formula{formula.MustParse("(p ∨ q)"), formula.MustParse("¬p"), formula.MustParse("(q → r)")}
	a, nodes, ok := Branch(gamma, []string{"p", "q", "r"})
	if !ok || a["p"] != 0 || a["q"] != 1 || a["r"] != 1 || nodes != 6 {
		t.Errorf("Branch on the example: %v, %d nodes, %v", a, nodes, ok)
	}
}
