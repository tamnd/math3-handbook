package formula

import (
	"strings"
	"testing"
)

var samples = []string{
	"p",
	"⊥",
	"¬¬p",
	"(p ∧ q)",
	"((p → q) → r)",
	"(p → (q → r))",
	"(¬(p ∧ q) ↔ (¬p ∨ ¬q))",
	"((p1 ∨ ⊥) → ¬(p2 ↔ p10))",
}

// Parse then print gives the input back.
func TestRoundTrip(t *testing.T) {
	for _, s := range samples {
		f, err := ParseStrict(s)
		if err != nil {
			t.Fatalf("%s: %v", s, err)
		}
		if f.String() != s {
			t.Errorf("parse then print: %q became %q", s, f.String())
		}
	}
}

// The Polish form and the infix form name the same formula.
func TestPolish(t *testing.T) {
	want := map[string]string{
		"((p → q) → r)":          "→→pqr",
		"(p → (q → r))":          "→p→qr",
		"(¬(p ∧ q) ↔ (¬p ∨ ¬q))": "↔¬∧pq∨¬p¬q",
	}
	for _, s := range samples {
		f := MustParse(s)
		g, err := ParsePolish(f.Polish())
		if err != nil || !Equal(f, g) {
			t.Errorf("%s: Polish %s does not read back (%v)", s, f.Polish(), err)
		}
		if w, ok := want[s]; ok && f.Polish() != w {
			t.Errorf("%s: Polish %s, want %s", s, f.Polish(), w)
		}
	}
}

// Strings that are not formulas are refused.
func TestRejects(t *testing.T) {
	for _, s := range []string{"", "p ∧ q ∨ r", "(p ∧ q ∨ r)", "((p)", "(p)", "p q", "¬", "(p ∧ q))", "∧pq", "P"} {
		if _, err := ParseStrict(s); err == nil {
			t.Errorf("%q was accepted", s)
		}
	}
	if _, err := Parse("p ∧ q"); err != nil {
		t.Errorf("p ∧ q with the outer parentheses left out: %v", err)
	}
	if _, err := ParsePolish("∧p"); err == nil {
		t.Errorf("∧p was accepted in Polish notation")
	}
}

// The tautologies of F1, Chapter 1 have the value 1 under all assignments, and the other formulas do not.
func TestTautologies(t *testing.T) {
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
	no := []string{"(p → q)", "((p → q) → (q → p))", "((q ∧ (p → q)) → p)", "⊥", "(p ↔ ¬p)"}
	for _, s := range yes {
		if !Tautology(MustParse(s)) {
			t.Errorf("%s is a tautology", s)
		}
	}
	for _, s := range no {
		if Tautology(MustParse(s)) {
			t.Errorf("%s is not a tautology", s)
		}
	}
	if Satisfiable(MustParse("(p ↔ ¬p)")) || !Satisfiable(MustParse("(p → q)")) {
		t.Errorf("satisfiability is wrong")
	}
}

// The table of (p → q) → r in the order of F1, and the value of the opening formula.
func TestTable(t *testing.T) {
	tab := TruthTable(MustParse("((p → q) → r)"))
	want := [][]int{{1, 1, 1, 1}, {1, 1, 0, 0}, {1, 0, 1, 1}, {1, 0, 0, 1}, {0, 1, 1, 1}, {0, 1, 0, 0}, {0, 0, 1, 1}, {0, 0, 0, 0}}
	if strings.Join(tab.Vars, "") != "pqr" {
		t.Fatalf("variables %v", tab.Vars)
	}
	for i, row := range want {
		for j := range row {
			if tab.Rows[i][j] != row[j] {
				t.Fatalf("row %d: %v, want %v", i, tab.Rows[i], row)
			}
		}
	}
	f := MustParse("((p ∧ q) → ¬r)")
	if got := f.Eval(Assignment{"p": 1, "q": 1, "r": 0}); got != 1 {
		t.Errorf("value %d", got)
	}
	if got := f.Eval(Assignment{"p": 1, "q": 1, "r": 1}); got != 0 {
		t.Errorf("value %d", got)
	}
}

// all lists the formulas over the variables p and q with exactly k connectives, from ¬ and ∧.
func all(k int) []*Formula {
	if k == 0 {
		return []*Formula{V("p"), V("q")}
	}
	var out []*Formula
	for _, a := range all(k - 1) {
		out = append(out, Neg(a))
	}
	for i := 0; i < k; i++ {
		for _, a := range all(i) {
			for _, b := range all(k - 1 - i) {
				out = append(out, Conj(a, b))
			}
		}
	}
	return out
}

// The parenthesis count lemma: a formula has as many ( as ), and each nonempty proper initial segment has more ( than )
// or is made of ¬ signs only. So no proper initial segment of a formula is a formula.
func TestParenthesisCount(t *testing.T) {
	n := 0
	for k := 0; k <= 4; k++ {
		for _, f := range all(k) {
			toks, _ := Tokens(f.String())
			c := 0
			for i, s := range toks {
				switch s {
				case "(":
					c++
				case ")":
					c--
				}
				onlyNeg := strings.Count(strings.Join(toks[:i+1], ""), "¬") == i+1
				if i < len(toks)-1 && c <= 0 && !onlyNeg {
					t.Fatalf("%s: the segment of %d symbols has count %d", f, i+1, c)
				}
				if i < len(toks)-1 {
					if _, err := ParseStrict(strings.Join(toks[:i+1], " ")); err == nil {
						t.Fatalf("%s: a proper initial segment is a formula", f)
					}
				}
			}
			if c != 0 {
				t.Fatalf("%s: count %d at the end", f, c)
			}
			n++
		}
	}
	if n != 2+6+30+186+1290 { // a(k) = a(k-1) + sum of a(i) a(k-1-i), from a(0) = 2
		t.Errorf("%d formulas", n)
	}
}

// Size and depth: a formula of depth d has at most 2^(d+2) - 3 symbols.
func TestSizeDepth(t *testing.T) {
	f := MustParse("(¬(p ∧ q) ↔ (¬p ∨ ¬q))")
	if f.Size() != 16 || f.Depth() != 3 || len(f.Subformulas()) != 8 {
		t.Errorf("size %d, depth %d, %d subformulas", f.Size(), f.Depth(), len(f.Subformulas()))
	}
	for k := 0; k <= 4; k++ {
		for _, g := range all(k) {
			if g.Size() > 1<<(g.Depth()+2)-3 {
				t.Fatalf("%s: size %d, depth %d", g, g.Size(), g.Depth())
			}
		}
	}
}

// The formulas over the one variable p with n signs ∧ and no other connective are counted by the Catalan numbers.
func TestCatalan(t *testing.T) {
	var build func(n int) []*Formula
	build = func(n int) []*Formula {
		if n == 0 {
			return []*Formula{V("p")}
		}
		var out []*Formula
		for i := 0; i < n; i++ {
			for _, a := range build(i) {
				for _, b := range build(n - 1 - i) {
					out = append(out, Conj(a, b))
				}
			}
		}
		return out
	}
	want := []int{1, 1, 2, 5, 14, 42, 132}
	for n, w := range want {
		fs := build(n)
		seen := map[string]bool{}
		for _, f := range fs {
			seen[f.String()] = true
		}
		if len(fs) != w || len(seen) != w {
			t.Errorf("n = %d: %d formulas, %d distinct, want %d", n, len(fs), len(seen), w)
		}
	}
}
