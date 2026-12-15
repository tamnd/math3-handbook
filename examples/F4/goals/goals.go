// Package goals is a small tactic engine for the simply typed lambda
// calculus of package stlc, as in Section 3.7 of F4 Formal Mathematics.
//
// A proof state is a list of goals. Each goal has a context of hypotheses,
// a target type and a hole: a numbered gap in the proof term. A tactic acts
// on the first goal. It fills the hole of that goal with a piece of term
// that may hold new holes, and puts one new goal in the list for each new
// hole. When no goal is left, the holes are all filled, and Term returns the
// whole proof term.
//
// The engine is not trusted. Term does not check what the tactics built;
// the caller checks the term with stlc.Check, which is the kernel of this
// small system, and compares its type with the statement. A wrong tactic,
// such as Trust below, makes a term that this check rejects.
//
// The text prints the regions between a line "// region <name>" and the next
// line "// endregion".
package goals

import (
	"fmt"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F4/stlc"
)

// Hyp is a hypothesis: a name and its type.
type Hyp struct {
	Name string
	Type *stlc.Type
}

// Goal is one goal: the hypotheses in order, the target and the number of
// its hole.
type Goal struct {
	Hyps   []Hyp
	Target *stlc.Type
	Hole   int
}

// State is a proof state.
type State struct {
	Goals []Goal
	fill  map[int]*stlc.Term // the piece of term put in each filled hole
	next  int                // the number of the next new hole
}

// hole makes the term that stands for hole n. Its kind is not a kind of
// stlc, so a term with a hole left in it fails the check.
func hole(n int) *stlc.Term { return &stlc.Term{Kind: "hole", Name: fmt.Sprint(n)} }

// Start makes the state with one goal: the target, with no hypotheses.
func Start(target *stlc.Type) *State {
	return &State{Goals: []Goal{{Target: target, Hole: 0}}, fill: map[int]*stlc.Term{}, next: 1}
}

func (s *State) newGoal(hyps []Hyp, target *stlc.Type) (Goal, *stlc.Term) {
	g := Goal{Hyps: hyps, Target: target, Hole: s.next}
	s.next++
	return g, hole(g.Hole)
}

func (s *State) first() (Goal, error) {
	if len(s.Goals) == 0 {
		return Goal{}, fmt.Errorf("no goals")
	}
	return s.Goals[0], nil
}

func (g Goal) lookup(name string) (*stlc.Type, bool) {
	for i := len(g.Hyps) - 1; i >= 0; i-- { // the last hypothesis of a name wins
		if g.Hyps[i].Name == name {
			return g.Hyps[i].Type, true
		}
	}
	return nil, false
}

// region intro-apply
// Intro turns a goal A -> B into the goal B with x : A in the context.
// The hole gets fun (x : A) => ?new.
func (s *State) Intro(x string) error {
	g, err := s.first()
	if err != nil {
		return err
	}
	if g.Target.Kind != "->" {
		return fmt.Errorf("intro: the target %s is not an implication", g.Target)
	}
	hyps := append(append([]Hyp{}, g.Hyps...), Hyp{x, g.Target.Left})
	ng, h := s.newGoal(hyps, g.Target.Right)
	s.fill[g.Hole] = stlc.Fun(x, g.Target.Left, h)
	s.Goals = append([]Goal{ng}, s.Goals[1:]...)
	return nil
}

// Apply uses a hypothesis f : A1 -> ... -> An -> B on a goal B. The hole
// gets f ?1 ... ?n, and the goals A1, ..., An take the place of the goal.
func (s *State) Apply(f string) error {
	g, err := s.first()
	if err != nil {
		return err
	}
	t, ok := g.lookup(f)
	if !ok {
		return fmt.Errorf("apply: unknown hypothesis %s", f)
	}
	term := stlc.Var(f)
	var goals []Goal
	for !stlc.Equal(t, g.Target) {
		if t.Kind != "->" {
			return fmt.Errorf("apply: %s does not end in %s", f, g.Target)
		}
		ng, h := s.newGoal(g.Hyps, t.Left)
		goals = append(goals, ng)
		term = stlc.App(term, h)
		t = t.Right
	}
	s.fill[g.Hole] = term
	s.Goals = append(goals, s.Goals[1:]...)
	return nil
}

// endregion

// Split turns a goal A × B into the two goals A and B. The hole gets the
// pair (?1, ?2).
func (s *State) Split() error {
	g, err := s.first()
	if err != nil {
		return err
	}
	if g.Target.Kind != "×" {
		return fmt.Errorf("split: the target %s is not a conjunction", g.Target)
	}
	g1, h1 := s.newGoal(g.Hyps, g.Target.Left)
	g2, h2 := s.newGoal(g.Hyps, g.Target.Right)
	s.fill[g.Hole] = stlc.Pair(h1, h2)
	s.Goals = append([]Goal{g1, g2}, s.Goals[1:]...)
	return nil
}

// Exact closes the goal with a term whose type is the target.
func (s *State) Exact(t *stlc.Term) error {
	g, err := s.first()
	if err != nil {
		return err
	}
	ctx := stlc.Context{}
	for _, h := range g.Hyps {
		ctx[h.Name] = h.Type
	}
	a, err := stlc.Check(ctx, t)
	if err != nil {
		return fmt.Errorf("exact: %v", err)
	}
	if !stlc.Equal(a, g.Target) {
		return fmt.Errorf("exact: the term has type %s, not %s", a, g.Target)
	}
	s.fill[g.Hole] = t
	s.Goals = s.Goals[1:]
	return nil
}

// Trust closes the goal with a hypothesis and checks nothing. It is a bug
// on purpose: it shows that the check of the final term catches it.
func (s *State) Trust(name string) error {
	g, err := s.first()
	if err != nil {
		return err
	}
	s.fill[g.Hole] = stlc.Var(name)
	s.Goals = s.Goals[1:]
	return nil
}

// region assumption
// Assumption closes the first goal with a hypothesis whose type is the
// target. It searches the context from the last hypothesis to the first.
func (s *State) Assumption() error {
	g, err := s.first()
	if err != nil {
		return err
	}
	for i := len(g.Hyps) - 1; i >= 0; i-- {
		if stlc.Equal(g.Hyps[i].Type, g.Target) {
			s.fill[g.Hole] = stlc.Var(g.Hyps[i].Name)
			s.Goals = s.Goals[1:]
			return nil
		}
	}
	return fmt.Errorf("assumption: no hypothesis has type %s", g.Target)
}

// endregion

// Term returns the proof term, with each hole replaced by its piece.
func (s *State) Term() (*stlc.Term, error) {
	if len(s.Goals) > 0 {
		return nil, fmt.Errorf("%d goals left", len(s.Goals))
	}
	return s.subst(hole(0)), nil
}

func (s *State) subst(t *stlc.Term) *stlc.Term {
	if t == nil {
		return nil
	}
	if t.Kind == "hole" {
		var n int
		fmt.Sscan(t.Name, &n)
		if f, ok := s.fill[n]; ok {
			return s.subst(f)
		}
		return t
	}
	u := *t
	u.A, u.B, u.C = s.subst(t.A), s.subst(t.B), s.subst(t.C)
	return &u
}

// String prints the goals as the infoview of Lean does: the hypotheses,
// then the target after ⊢, and a blank line between goals.
func (s *State) String() string {
	if len(s.Goals) == 0 {
		return "no goals"
	}
	var parts []string
	for _, g := range s.Goals {
		var b strings.Builder
		for _, h := range g.Hyps {
			fmt.Fprintf(&b, "%s : %s\n", h.Name, h.Type)
		}
		fmt.Fprintf(&b, "⊢ %s", g.Target)
		parts = append(parts, b.String())
	}
	return strings.Join(parts, "\n\n")
}

// Show prints a term in the notation of Lean.
func Show(t *stlc.Term) string {
	switch t.Kind {
	case "var":
		return t.Name
	case "hole":
		return "?" + t.Name
	case "fun":
		return "fun " + t.Name + " => " + Show(t.A)
	case "app":
		f, u := Show(t.A), Show(t.B)
		if t.A.Kind == "fun" {
			f = "(" + f + ")"
		}
		if t.B.Kind == "app" || t.B.Kind == "fun" {
			u = "(" + u + ")"
		}
		return f + " " + u
	case "pair":
		return "⟨" + Show(t.A) + ", " + Show(t.B) + "⟩"
	case "fst", "snd":
		a := Show(t.A)
		if t.A.Kind == "app" || t.A.Kind == "fun" {
			a = "(" + a + ")"
		}
		if t.Kind == "fst" {
			return a + ".1"
		}
		return a + ".2"
	}
	return "(" + t.Kind + ")"
}
