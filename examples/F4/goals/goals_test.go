package goals

import (
	"fmt"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F4/stlc"
)

var (
	p = stlc.Base("p")
	q = stlc.Base("q")
	r = stlc.Base("r")
)

// The proof of Section 3.2, run in the engine: intro, apply and exact on
// the goal (p -> q) -> (q -> r) -> p -> r.
func Example() {
	// region run
	target := stlc.Arrow(stlc.Arrow(p, q), stlc.Arrow(stlc.Arrow(q, r), stlc.Arrow(p, r)))
	s := Start(target)
	s.Intro("hpq")
	s.Intro("hqr")
	s.Intro("hp")
	fmt.Println(s)
	s.Apply("hqr")
	s.Apply("hpq")
	s.Exact(stlc.Var("hp"))
	term, _ := s.Term()
	fmt.Println(Show(term))
	a, err := stlc.Check(stlc.Context{}, term)
	fmt.Println(a, err, stlc.Equal(a, target))
	// endregion

	// Output:
	// hpq : (p -> q)
	// hqr : (q -> r)
	// hp : p
	// ⊢ r
	// fun hpq => fun hqr => fun hp => hqr (hpq hp)
	// ((p -> q) -> ((q -> r) -> (p -> r))) <nil> true
}

// Split makes two goals, and the term is a pair.
func ExampleState_Split() {
	s := Start(stlc.Arrow(stlc.Prod(p, q), stlc.Prod(q, p)))
	s.Intro("h")
	s.Split()
	fmt.Println(s)
	fmt.Println()
	s.Exact(stlc.Snd(stlc.Var("h")))
	s.Exact(stlc.Fst(stlc.Var("h")))
	term, _ := s.Term()
	fmt.Println(Show(term))
	// Output:
	// h : (p × q)
	// ⊢ q
	//
	// h : (p × q)
	// ⊢ p
	//
	// fun h => ⟨h.2, h.1⟩
}

// A wrong tactic makes a wrong term, and the kernel rejects it.
func TestTrustIsCaught(t *testing.T) {
	// region trust
	target := stlc.Arrow(p, stlc.Arrow(q, r))
	s := Start(target)
	s.Intro("hp")
	s.Intro("hq")
	s.Trust("hq") // closes the goal r with hq : q, a bug
	term, _ := s.Term()
	a, err := stlc.Check(stlc.Context{}, term)
	accepted := err == nil && stlc.Equal(a, target)
	// endregion
	if accepted {
		t.Fatalf("the kernel accepted %s", Show(term))
	}
	t.Logf("%s has type %s, not %s", Show(term), a, target)
}

func TestErrors(t *testing.T) {
	s := Start(p)
	if err := s.Intro("x"); err == nil {
		t.Error("intro on p must fail")
	}
	if err := s.Exact(stlc.Var("x")); err == nil {
		t.Error("exact with an unknown variable must fail")
	}
	s = Start(stlc.Arrow(p, q))
	s.Intro("hp")
	if err := s.Apply("hp"); err == nil {
		t.Error("apply hp : p on the goal q must fail")
	}
	if _, err := s.Term(); err == nil {
		t.Error("Term with goals left must fail")
	}
}

// Assumption finds a hypothesis of the right type, and the kernel checks
// the term.
func ExampleState_Assumption() {
	// region assumption-run
	target := stlc.Arrow(stlc.Prod(p, q), stlc.Arrow(p, p))
	s := Start(target)
	s.Intro("h")
	s.Intro("hp")
	err := s.Assumption()
	term, _ := s.Term()
	a, _ := stlc.Check(stlc.Context{}, term)
	fmt.Println(err, Show(term), stlc.Equal(a, target))
	// endregion

	// Output:
	// <nil> fun h => fun hp => hp true
}
