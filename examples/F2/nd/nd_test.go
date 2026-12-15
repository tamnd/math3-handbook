package nd

import (
	"math/rand"
	"strconv"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F2/formula"
)

// The derivations of the chapter, each with the formulas of its claim Γ ⊢ φ: the members of Γ, then φ last.
var good = []struct{ claim, text string }{
	{"p → (q → p)", "(impI 1 {p → (q → p)} (impI 2 {q → p} (hyp 1 {p})))"},
	{"(p → (q → r)) → ((p → q) → (p → r))", `(impI 1 {(p → (q → r)) → ((p → q) → (p → r))}
		(impI 2 {(p → q) → (p → r)} (impI 3 {p → r} (impE {r}
			(impE {q → r} (hyp 1 {p → (q → r)}) (hyp 3 {p}))
			(impE {q} (hyp 2 {p → q}) (hyp 3 {p}))))))`},
	{"(p → q) → (¬q → ¬p)", `(impI 3 {(p → q) → (¬q → ¬p)} (impI 2 {¬q → ¬p} (impI 1 {¬p}
		(impE {⊥} (hyp 2 {¬q}) (impE {q} (hyp 3 {p → q}) (hyp 1 {p}))))))`},
	{"p ∧ q; q ∧ p", "(andI {q ∧ p} (andE2 {q} (hyp 0 {p ∧ q})) (andE1 {p} (hyp 0 {p ∧ q})))"},
	{"(p ∨ q) → (q ∨ p)", `(impI 1 {(p ∨ q) → (q ∨ p)} (orE 2 3 {q ∨ p} (hyp 1 {p ∨ q})
		(orI2 {q ∨ p} (hyp 2 {p})) (orI1 {q ∨ p} (hyp 3 {q}))))`},
	{"p ∨ ¬p", `(raa 1 {p ∨ ¬p} (impE {⊥} (hyp 1 {¬(p ∨ ¬p)}) (orI2 {p ∨ ¬p} (impI 2 {¬p}
		(impE {⊥} (hyp 1 {¬(p ∨ ¬p)}) (orI1 {p ∨ ¬p} (hyp 2 {p})))))))`},
	{"¬¬p → p", "(impI 1 {¬¬p → p} (raa 2 {p} (impE {⊥} (hyp 1 {¬¬p}) (hyp 2 {¬p}))))"},
	{"((p → q) → p) → p", `(impI 1 {((p → q) → p) → p} (raa 2 {p} (impE {⊥} (hyp 2 {¬p})
		(impE {p} (hyp 1 {(p → q) → p}) (impI 3 {p → q} (botE {q} (impE {⊥} (hyp 2 {¬p}) (hyp 3 {p}))))))))`},
	{"¬(p ∨ q) → (¬p ∧ ¬q)", `(impI 1 {¬(p ∨ q) → (¬p ∧ ¬q)} (andI {¬p ∧ ¬q}
		(impI 2 {¬p} (impE {⊥} (hyp 1 {¬(p ∨ q)}) (orI1 {p ∨ q} (hyp 2 {p}))))
		(impI 3 {¬q} (impE {⊥} (hyp 1 {¬(p ∨ q)}) (orI2 {p ∨ q} (hyp 3 {q}))))))`},
	{"¬¬(p ∨ ¬p)", `(impI 1 {¬¬(p ∨ ¬p)} (impE {⊥} (hyp 1 {¬(p ∨ ¬p)}) (orI2 {p ∨ ¬p} (impI 2 {¬p}
		(impE {⊥} (hyp 1 {¬(p ∨ ¬p)}) (orI1 {p ∨ ¬p} (hyp 2 {p})))))))`},
	{"p ↔ q; q ↔ p", `(andI {q ↔ p} (andE2 {q → p} (hyp 0 {p ↔ q})) (andE1 {p → q} (hyp 0 {p ↔ q})))`},
}

// Faulty derivations, each with the claim and a part of the message that the checker must give.
var bad = []struct{ claim, text, msg string }{
	{"p → (q → p)", "(impI 1 {p → (q → p)} (impI 1 {q → p} (hyp 1 {p})))", "has label 1, which discharges q"},
	{"q → p", "(impI 1 {q → p} (hyp 2 {p}))", "the open assumption p is not in the list"},
	{"p → q; q", "(impE {q} (hyp 0 {p → q}) (hyp 0 {q}))", "the rule impE does not give q"},
	{"p", "(raa 0 {p} (hyp 0 {⊥}))", "label 0 cannot be discharged"},
	{"p ∨ q", "(orI1 {p ∨ q} (hyp 0 {q}))", "the rule orI1 does not give (p ∨ q)"},
}

func claim(s string) ([]*formula.Formula, *formula.Formula) {
	parts := strings.Split(s, ";")
	var fs []*formula.Formula
	for _, p := range parts {
		fs = append(fs, formula.MustParse(strings.TrimSpace(p)))
	}
	return fs[:len(fs)-1], fs[len(fs)-1]
}

func TestGood(t *testing.T) {
	for _, c := range good {
		d, err := Parse(c.text)
		if err != nil {
			t.Fatalf("%s: %v", c.claim, err)
		}
		gamma, phi := claim(c.claim)
		if err := Derives(d, gamma, phi); err != nil {
			t.Errorf("%s: %v", c.claim, err)
		}
		e, err := Parse(d.String())
		if err != nil || e.String() != d.String() {
			t.Errorf("%s: the text format does not read back: %v", c.claim, err)
		}
	}
}

func TestBad(t *testing.T) {
	for _, c := range bad {
		d, err := Parse(c.text)
		if err != nil {
			t.Fatalf("%s: %v", c.claim, err)
		}
		gamma, phi := claim(c.claim)
		err = Derives(d, gamma, phi)
		if err == nil || !strings.Contains(err.Error(), c.msg) {
			t.Errorf("%s: got %v, want a message with %q", c.claim, err, c.msg)
		}
	}
}

func TestParseErrors(t *testing.T) {
	for _, s := range []string{"(hyp {p})", "(foo 1 {p})", "(impI 1 {p → p})", "(hyp 1 {p}", "(hyp 1 {p) "} {
		if _, err := Parse(s); err == nil {
			t.Errorf("Parse(%q) gives no error", s)
		}
	}
}

// identity is the Hilbert derivation of p → p in five lines.
func identity(p *formula.Formula) []Line {
	imp := formula.Impl
	pp := imp(p, p)
	return []Line{
		{F: imp(imp(p, imp(pp, p)), imp(imp(p, pp), pp)), Why: "H2"},
		{F: imp(p, imp(pp, p)), Why: "H1"},
		{F: imp(imp(p, pp), pp), Why: "mp", From: [2]int{0, 1}},
		{F: imp(p, pp), Why: "H1"},
		{F: pp, Why: "mp", From: [2]int{2, 3}},
	}
}

func TestNotAxioms(t *testing.T) {
	for _, c := range []struct{ f, why string }{{"p → (q → q)", "H1"}, {"¬¬p → q", "H3"},
		{"(p → (q → r)) → ((p → q) → (q → r))", "H2"}} {
		if Axiom(formula.MustParse(c.f), c.why) {
			t.Errorf("%s is taken for an instance of %s", c.f, c.why)
		}
	}
}

func TestHilbertIdentity(t *testing.T) {
	p := formula.V("p")
	lines := identity(p)
	if err := CheckHilbert(lines, nil); err != nil {
		t.Fatal(err)
	}
	d := ToND(lines)
	if err := Derives(d, nil, formula.Impl(p, p)); err != nil {
		t.Fatal(err)
	}
	if d.Size() != 18 { // 10 nodes for H2, 3 for each H1, 1 for each mp
		t.Errorf("the tree of p → p has %d nodes", d.Size())
	}
}

func TestDeduce(t *testing.T) {
	p, q, r := formula.V("p"), formula.V("q"), formula.V("r")
	imp := formula.Impl
	gamma := []*formula.Formula{imp(p, q), imp(q, r)}
	lines := []Line{
		{F: p, Why: "hyp"},
		{F: imp(p, q), Why: "hyp"},
		{F: q, Why: "mp", From: [2]int{1, 0}},
		{F: imp(q, r), Why: "hyp"},
		{F: r, Why: "mp", From: [2]int{3, 2}},
	}
	if err := CheckHilbert(lines, append(gamma, p)); err != nil {
		t.Fatal(err)
	}
	out := Deduce(lines, p)
	if err := CheckHilbert(out, gamma); err != nil {
		t.Fatal(err)
	}
	if !Same(out[len(out)-1].F, imp(p, r)) || len(out) > 3*len(lines)+2 {
		t.Errorf("Deduce gives %d lines ending with %s", len(out), out[len(out)-1].F)
	}
	if err := Derives(ToND(out), gamma, imp(p, r)); err != nil {
		t.Fatal(err)
	}
}

// random is a random formula with about size connectives in p1, p2, p3.
func random(r *rand.Rand, size int) *formula.Formula {
	if size <= 0 {
		return formula.V("p" + strconv.Itoa(1+r.Intn(3)))
	}
	if r.Intn(4) == 0 {
		return formula.Neg(random(r, size-1))
	}
	k := r.Intn(size)
	kinds := []formula.Kind{formula.And, formula.Or, formula.Imp}
	return formula.Binary(kinds[r.Intn(3)], random(r, k), random(r, size-1-k))
}

// TestAxioms checks on random instances that Axiom knows each scheme and that ToND derives each instance.
func TestAxioms(t *testing.T) {
	rr := rand.New(rand.NewSource(3))
	imp := formula.Impl
	for trial := 0; trial < 200; trial++ {
		a, b, c := random(rr, rr.Intn(4)), random(rr, rr.Intn(4)), random(rr, rr.Intn(4))
		for _, inst := range []struct {
			f   *formula.Formula
			why string
		}{
			{imp(a, imp(b, a)), "H1"},
			{imp(imp(a, imp(b, c)), imp(imp(a, b), imp(a, c))), "H2"},
			{imp(formula.Neg(formula.Neg(a)), a), "H3"},
		} {
			if !Axiom(inst.f, inst.why) {
				t.Fatalf("%s is not an instance of %s", inst.f, inst.why)
			}
			if err := Derives(ToND([]Line{{F: inst.f, Why: inst.why}}), nil, inst.f); err != nil {
				t.Fatalf("%s: %v", inst.f, err)
			}
		}
	}
}
