package omegaproofs

import "github.com/tamnd/math3-handbook/examples/F13/cutelim"

// region path

// Path goes up from h for at most limit steps. The function choose picks a premise of each rule that is no axiom.
func Path(h *Name, limit int, choose func(Rule) int) []*Name {
	p := []*Name{h}
	for range limit {
		r := h.Rule()
		if r.Kind == AxR {
			break
		}
		h = h.Part(choose(r))
		p = append(p, h)
	}
	return p
}

// endregion

// LeftIdentity is a derivation in the calculus of Chapter 2 of ¬J, ¬Q4, ¬Q5, ∀x (0 + x = x), where J is the axiom of
// induction for the formula 0 + x = x and Q4 and Q5 are the axioms of addition.
func LeftIdentity() (d *cutelim.Derivation, j, q4, q5 *Formula) {
	x, y, zero := cutelim.V("x"), cutelim.V("y"), Num(0)
	add := func(s, t Term) Term { return cutelim.F("+", s, t) }
	succ := func(t Term) Term { return cutelim.F("S", t) }
	eq := func(s, t Term) *Formula { return cutelim.P("=", s, t) }

	goal := cutelim.Forall("x", eq(add(zero, x), x))
	j = Induction(goal)
	q4 = cutelim.Forall("x", eq(add(x, zero), x))
	q5 = cutelim.Forall("x", cutelim.Forall("y", eq(add(x, succ(y)), succ(add(x, y)))))
	nj, n4, n5 := cutelim.Not(j), cutelim.Not(q4), cutelim.Not(q5)
	s := cutelim.Seq(nj, n4, n5, goal)

	// nj is (0 + 0 = 0 ∧ ∀x (0 + x ≠ x ∨ 0 + S(x) = S(x))) ∧ ∃x 0 + x ≠ x
	base := cutelim.ExOf(s.Plus(nj.A, nj.A.A), n4, zero, cutelim.AxOf(cutelim.Seq(nj.A.A, n4.Inst(zero))))
	next := nj.A.B.Inst(y)
	inner := n5.Inst(zero)
	ax := cutelim.AxOf(cutelim.Seq(next.A, next.B, inner.Inst(y)))
	t := s.Plus(nj.A, nj.A.B, next)
	up := cutelim.ExOf(t.Plus(next.A, next.B), n5, zero, cutelim.ExOf(t.Plus(next.A, next.B, inner), inner, y, ax))
	all := cutelim.AllOf(s.Plus(nj.A, nj.A.B), nj.A.B, "y", cutelim.Or2Of(t, next, up))
	left := cutelim.AndOf(s.Plus(nj.A), nj.A, base, all)
	return cutelim.AndOf(s, nj, left, cutelim.Identity(goal)), j, q4, q5
}

// Theorem is the name for a theorem of PA(X): h is a name for the theorem together with the negations of some axioms,
// and axioms has names for these axioms. Each axiom gives a cut.
func Theorem(h *Name, axioms ...*Name) *Name {
	for _, a := range axioms {
		h = Cut(a.end[0], a, h)
	}
	return h
}

// Small is the name that Section 4.8 follows, with n = 3: a cut on ∀x X(x) that is used once, for x = n. It derives
// ¬X(0), ∃x (X(x) ∧ ¬X(S(x))), X(n).
func Small(n int) *Name {
	all := cutelim.Forall("x", cutelim.P("X", cutelim.V("x")))
	return Cut(all, Induct(all), Exists(cutelim.Not(all), n, Identity(at(all, n))))
}
