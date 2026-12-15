package nd

import (
	"math/rand"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F2/fol"
)

// L is the language of the derivations of Chapter 6: the constant symbols c and e, the function symbols f and ·, the
// unary relation symbols P, Q and D, and the binary relation symbol R.
var L = &fol.Language{Funcs: map[string]int{"c": 0, "e": 0, "f": 1, "·": 2},
	Rels: map[string]int{"P": 1, "Q": 1, "D": 1, "R": 2}}

// The first-order derivations of the chapter, each with its claim Γ ⊢ φ: the members of Γ, then φ last.
var goodFO = []struct{ claim, text string }{
	// Figure fig:fnd-opening
	{"∀x (P(x) ∧ Q(x)) → ∀x P(x)", `(impI 1 {∀x (P(x) ∧ Q(x)) → ∀x P(x)} (allI {∀x P(x)} (andE1 {P(x)}
		(allE {P(x) ∧ Q(x)} (hyp 1 {∀x (P(x) ∧ Q(x))})))))`},
	{"∀x P(x); P(f(c))", "(allE {P(f(c))} (hyp 0 {∀x P(x)}))"},
	{"∀x ∀y R(x, y); ∀y ∀x R(x, y)", `(allI {∀y ∀x R(x, y)} (allI {∀x R(x, y)} (allE {R(x, y)}
		(allE {∀y R(x, y)} (hyp 0 {∀x ∀y R(x, y)})))))`},
	{"∀x P(x); ∃x P(x)", "(exI {∃x P(x)} (allE {P(x)} (hyp 0 {∀x P(x)})))"},
	{"∃x (P(x) ∧ Q(x)); ∃x P(x) ∧ ∃x Q(x)", `(exE 1 {∃x P(x) ∧ ∃x Q(x)} (hyp 0 {∃x (P(x) ∧ Q(x))})
		(andI {∃x P(x) ∧ ∃x Q(x)} (exI {∃x P(x)} (andE1 {P(x)} (hyp 1 {P(x) ∧ Q(x)})))
			(exI {∃x Q(x)} (andE2 {Q(x)} (hyp 1 {P(x) ∧ Q(x)})))))`},
	{"∀x (P(x) → Q(x)) → (∃x P(x) → ∃x Q(x))", `(impI 1 {∀x (P(x) → Q(x)) → (∃x P(x) → ∃x Q(x))}
		(impI 2 {∃x P(x) → ∃x Q(x)} (exE 3 {∃x Q(x)} (hyp 2 {∃x P(x)}) (exI {∃x Q(x)}
			(impE {Q(x)} (allE {P(x) → Q(x)} (hyp 1 {∀x (P(x) → Q(x))})) (hyp 3 {P(x)}))))))`},
	// Proposition prop:fnd-exchange
	{"∃x ∀y R(x, y); ∀y ∃x R(x, y)", `(allI {∀y ∃x R(x, y)} (exE 1 {∃x R(x, y)} (hyp 0 {∃x ∀y R(x, y)})
		(exI {∃x R(x, y)} (allE {R(x, y)} (hyp 1 {∀y R(x, y)})))))`},
	// Proposition prop:fnd-quantifier-negation, parts 1 to 4
	{"¬∀x P(x); ∃x ¬P(x)", `(raa 2 {∃x ¬P(x)} (impE {⊥} (hyp 0 {¬∀x P(x)}) (allI {∀x P(x)} (raa 1 {P(x)}
		(impE {⊥} (hyp 2 {¬∃x ¬P(x)}) (exI {∃x ¬P(x)} (hyp 1 {¬P(x)})))))))`},
	{"∃x ¬P(x); ¬∀x P(x)", `(impI 1 {¬∀x P(x)} (exE 2 {⊥} (hyp 0 {∃x ¬P(x)})
		(impE {⊥} (hyp 2 {¬P(x)}) (allE {P(x)} (hyp 1 {∀x P(x)})))))`},
	{"¬∃x P(x); ∀x ¬P(x)", `(allI {∀x ¬P(x)} (impI 1 {¬P(x)} (impE {⊥} (hyp 0 {¬∃x P(x)})
		(exI {∃x P(x)} (hyp 1 {P(x)})))))`},
	{"∀x ¬P(x); ¬∃x P(x)", `(impI 1 {¬∃x P(x)} (exE 2 {⊥} (hyp 1 {∃x P(x)})
		(impE {⊥} (allE {¬P(x)} (hyp 0 {∀x ¬P(x)})) (hyp 2 {P(x)}))))`},
	// Proposition prop:fnd-drinker, by the two cases of Figure fig:fnd-drinker
	{"∃x (D(x) → ∀y D(y))", `(orE 1 2 {∃x (D(x) → ∀y D(y))}
		(raa 8 {∀y D(y) ∨ ¬∀y D(y)} (impE {⊥} (hyp 8 {¬(∀y D(y) ∨ ¬∀y D(y))}) (orI2 {∀y D(y) ∨ ¬∀y D(y)}
			(impI 9 {¬∀y D(y)} (impE {⊥} (hyp 8 {¬(∀y D(y) ∨ ¬∀y D(y))})
				(orI1 {∀y D(y) ∨ ¬∀y D(y)} (hyp 9 {∀y D(y)})))))))
		(exI {∃x (D(x) → ∀y D(y))} (impI 3 {D(x) → ∀y D(y)} (hyp 1 {∀y D(y)})))
		(exE 4 {∃x (D(x) → ∀y D(y))}
			(raa 6 {∃y ¬D(y)} (impE {⊥} (hyp 2 {¬∀y D(y)}) (allI {∀y D(y)} (raa 7 {D(y)}
				(impE {⊥} (hyp 6 {¬∃y ¬D(y)}) (exI {∃y ¬D(y)} (hyp 7 {¬D(y)})))))))
			(exI {∃x (D(x) → ∀y D(y))} (impI 5 {D(y) → ∀y D(y)} (botE {∀y D(y)}
				(impE {⊥} (hyp 4 {¬D(y)}) (hyp 5 {D(y)})))))))`},
	// Proposition prop:fnd-equality-derived
	{"x = y; y = x", "(eqE {y = x} (hyp 0 {x = y}) (eqI {x = x}))"},
	{"x = y; y = z; x = z", "(eqE {x = z} (hyp 0 {y = z}) (hyp 0 {x = y}))"},
	{"x = y; f(x) = f(y)", "(eqE {f(x) = f(y)} (hyp 0 {x = y}) (eqI {f(x) = f(x)}))"},
	{"x = y; P(x); P(y)", "(eqE {P(y)} (hyp 0 {x = y}) (hyp 0 {P(x)}))"},
	// Proposition prop:fnd-group-identity
	{"∀x (x · e = x ∧ e · x = x); ∀y (∀x (y · x = x) → y = e)", `(allI {∀y (∀x (y · x = x) → y = e)}
		(impI 1 {∀x (y · x = x) → y = e} (eqE {y = e}
			(andE1 {y · e = y} (allE {y · e = y ∧ e · y = y} (hyp 0 {∀x (x · e = x ∧ e · x = x)})))
			(allE {y · e = e} (hyp 1 {∀x (y · x = x)})))))`},
	// Proposition prop:fnd-renaming
	{"∀x P(x); ∀y P(y)", "(allI {∀y P(y)} (allE {P(y)} (hyp 0 {∀x P(x)})))"},
	{"∃x P(x); ∃y P(y)", "(exE 1 {∃y P(y)} (hyp 0 {∃x P(x)}) (exI {∃y P(y)} (hyp 1 {P(x)})))"},
}

// Faulty first-order derivations, each with its claim and a part of the message that the checker must give.
var badFO = []struct{ claim, text, msg string }{
	// Figure fig:fnd-faulty-forall
	{"∀x (P(x) → ∀x P(x))", `(allI {∀x (P(x) → ∀x P(x))} (impI 1 {P(x) → ∀x P(x)}
		(allI {∀x P(x)} (hyp 1 {P(x)}))))`,
		"allI on x breaks the eigenvariable condition: x is free in the open assumption P(x)"},
	{"P(x); ∀x P(x)", "(allI {∀x P(x)} (hyp 0 {P(x)}))", "x is free in the open assumption P(x)"},
	{"∃x P(x); P(x)", "(exE 1 {P(x)} (hyp 0 {∃x P(x)}) (hyp 1 {P(x)}))", "x is free in the conclusion P(x)"},
	{"∃x P(x); Q(x); ∃x (P(x) ∧ Q(x))", `(exE 1 {∃x (P(x) ∧ Q(x))} (hyp 0 {∃x P(x)})
		(exI {∃x (P(x) ∧ Q(x))} (andI {P(x) ∧ Q(x)} (hyp 1 {P(x)}) (hyp 0 {Q(x)}))))`,
		"exE on x breaks the eigenvariable condition: x is free in the open assumption Q(x)"},
	{"∀x ∃y R(x, y); ∃y R(y, y)", "(allE {∃y R(y, y)} (hyp 0 {∀x ∃y R(x, y)}))",
		"the rule allE does not give"},
	{"x = y; ∀y P(x); ∀y P(y)", "(eqE {∀y P(y)} (hyp 0 {x = y}) (hyp 0 {∀y P(x)}))", "the rule eqE does not give"},
	{"P(c); ∃x P(x)", "(exI {∃x Q(x)} (hyp 0 {P(c)}))", "the rule exI does not give"},
	// Exercise exr:fnd-compute
	{"¬∃x P(x); P(x); ∀x ⊥", "(allI {∀x ⊥} (impE {⊥} (hyp 0 {¬∃x P(x)}) (exI {∃x P(x)} (hyp 1 {P(x)}))))",
		"allI on x breaks the eigenvariable condition: x is free in the open assumption P(x)"},
}

func claimFO(s string) ([]*fol.Formula, *fol.Formula) {
	var fs []*fol.Formula
	for _, p := range strings.Split(s, ";") {
		fs = append(fs, L.MustParse(strings.TrimSpace(p)))
	}
	return fs[:len(fs)-1], fs[len(fs)-1]
}

func TestGoodFO(t *testing.T) {
	for _, c := range goodFO {
		d, err := ParseFO(L, c.text)
		if err != nil {
			t.Fatalf("%s: %v", c.claim, err)
		}
		gamma, phi := claimFO(c.claim)
		if err := DerivesFO(d, gamma, phi); err != nil {
			t.Errorf("%s: %v", c.claim, err)
		}
		e, err := ParseFO(L, d.String())
		if err != nil || e.String() != d.String() {
			t.Errorf("%s: the text format does not read back: %v", c.claim, err)
		}
	}
}

func TestBadFO(t *testing.T) {
	for _, c := range badFO {
		d, err := ParseFO(L, c.text)
		if err != nil {
			t.Fatalf("%s: %v", c.claim, err)
		}
		gamma, phi := claimFO(c.claim)
		err = DerivesFO(d, gamma, phi)
		if err == nil || !strings.Contains(err.Error(), c.msg) {
			t.Errorf("%s: got %v, want a message with %q", c.claim, err, c.msg)
		}
	}
}

// random structure for L with n elements, with tables chosen at random.
func randomStructure(r *rand.Rand, n int) *fol.Structure {
	f := make([]int, n)
	dot := make([]int, n*n)
	for i := range f {
		f[i] = r.Intn(n)
	}
	for i := range dot {
		dot[i] = r.Intn(n)
	}
	c, e := r.Intn(n), r.Intn(n)
	rel := map[string]func([]int) bool{}
	for _, name := range []string{"P", "Q", "D"} {
		mask := r.Intn(1 << n)
		rel[name] = func(a []int) bool { return mask>>a[0]&1 == 1 }
	}
	mask := r.Intn(1 << (n * n))
	rel["R"] = func(a []int) bool { return mask>>(a[0]*n+a[1])&1 == 1 }
	return &fol.Structure{N: n, Rels: rel, Funcs: map[string]func([]int) int{
		"c": func([]int) int { return c },
		"e": func([]int) int { return e },
		"f": func(a []int) int { return f[a[0]] },
		"·": func(a []int) int { return dot[a[0]*n+a[1]] },
	}}
}

// TestSoundness checks Theorem thm:fnd-soundness on the derivations of the chapter: in random structures with one to
// three elements, under random assignments, each assignment that satisfies the open assumptions of a derivation
// satisfies its conclusion. It also checks that the conclusion of the faulty derivation of Figure fig:fnd-faulty-forall
// fails in the structure of that figure.
func TestSoundness(t *testing.T) {
	type claim struct {
		open  []*fol.Formula
		concl *fol.Formula
	}
	var claims []claim
	for _, c := range goodFO {
		d, _ := ParseFO(L, c.text)
		open, _ := CheckFO(d)
		claims = append(claims, claim{open, d.Concl})
	}
	r := rand.New(rand.NewSource(6))
	for trial := 0; trial < 3000; trial++ {
		m := randomStructure(r, 1+r.Intn(3))
		s := fol.Assignment{"x": r.Intn(m.N), "y": r.Intn(m.N), "z": r.Intn(m.N)}
		for _, c := range claims {
			open := c.open
			ok := true
			for _, a := range open {
				ok = ok && m.Sat(a, s)
			}
			if ok && !m.Sat(c.concl, s) {
				t.Fatalf("%s fails under %v", c.concl, s)
			}
		}
	}
	two := &fol.Structure{N: 2, Rels: map[string]func([]int) bool{"P": func(a []int) bool { return a[0] == 0 }}}
	if two.True(L.MustParse("∀x (P(x) → ∀x P(x))")) {
		t.Error("the conclusion of the faulty derivation holds in the structure of the figure")
	}
	eq := &fol.Structure{N: 2, Rels: map[string]func([]int) bool{"R": func(a []int) bool { return a[0] == a[1] }}}
	if !eq.True(L.MustParse("∀y ∃x R(x, y)")) || eq.True(L.MustParse("∃x ∀y R(x, y)")) {
		t.Error("the structure of Figure fig:fnd-exchange is not a countermodel")
	}
}

// TestEigenvariableChain checks that an open assumption is tested against each step of allI between it and the root.
func TestEigenvariableChain(t *testing.T) {
	// ∀y ∀x R(x, y) from ∀x ∀y R(x, y), with the assumption open below both steps of allI
	d, _ := ParseFO(L, goodFO[2].text)
	if open, err := CheckFO(d); err != nil || len(open) != 1 {
		t.Fatalf("got %v, %v", open, err)
	}
	// the same tree with the open assumption ∀y R(x, y): the inner allI on x must fail
	e, _ := ParseFO(L, "(allI {∀y ∀x R(x, y)} (allI {∀x R(x, y)} (allE {R(x, y)} (hyp 0 {∀y R(x, y)}))))")
	if _, err := CheckFO(e); err == nil || !strings.Contains(err.Error(), "allI on x") {
		t.Errorf("got %v", err)
	}
}
