package fastgrowing

import (
	"github.com/tamnd/math3-handbook/examples/F13/cutelim"
	om "github.com/tamnd/math3-handbook/examples/F13/omegaproofs"
)

// region falsepath

// FalsePath goes up from a name h without cuts whose last sequent has the formula goal = ∃y A(y), where A has only
// bounded quantifiers, and else only false formulas with bounded quantifiers. At each rule it takes a premise with the
// same property. It stops at the first step for ∃ with a number k such that A(k) is true, and returns the names on the
// path and k (lem:ptot-false-path). It gives up with ErrTooLarge after limit steps.
func FalsePath(h *om.Name, goal *om.Formula, limit int) (path []*om.Name, k int, err error) {
	path = append(path, h)
	for range limit {
		r, n := h.Rule(), 0
		switch r.Kind {
		case om.ExR:
			if r.Main.Eq(goal) && om.Test(Instance(goal, r.K)) {
				return path, r.K, nil
			}
		case om.AndR:
			if om.Test(r.Main.A) {
				n = 1 // the first part is true, so the second one is false
			}
		case om.AllR:
			n, _ = om.Witness(cutelim.Not(r.Main)) // the least n with a false instance
		}
		h = h.Part(n)
		path = append(path, h)
	}
	return path, 0, ErrTooLarge
}

// endregion

// Instance is the instance of the quantified formula f for the number n, in value form.
func Instance(f *om.Formula, n int) *om.Formula { return om.Value(f.Inst(om.Num(n)), nil) }

// Half is the example of Section 5.7: a name for the theorem ∀x ∃y (x = 2y ∨ x = 2y + 1), made from its proof by induction
// on x. The second result is the finite derivation of the calculus of Chapter 2 from which it comes.
func Half() (*om.Name, *cutelim.Derivation) {
	x, y, u, z, zero := cutelim.V("x"), cutelim.V("y"), cutelim.V("u"), cutelim.V("z"), om.Num(0)
	succ := func(t om.Term) om.Term { return cutelim.F("S", t) }
	add := func(s, t om.Term) om.Term { return cutelim.F("+", s, t) }
	mul := func(s, t om.Term) om.Term { return cutelim.F("*", s, t) }
	eq := func(s, t om.Term) *om.Formula { return cutelim.P("=", s, t) }
	two := succ(succ(zero))

	goal := cutelim.Forall("x", cutelim.Exists("y", cutelim.Disj(eq(x, mul(two, y)), eq(x, succ(mul(two, y))))))
	j := om.Induction(goal)
	q4 := cutelim.Forall("x", eq(add(x, zero), x))
	q5 := cutelim.Forall("x", cutelim.Forall("y", eq(add(x, succ(y)), succ(add(x, y)))))
	q6 := cutelim.Forall("x", eq(mul(x, zero), zero))
	q7 := cutelim.Forall("x", cutelim.Forall("y", eq(mul(x, succ(y)), add(mul(x, y), x))))
	nj, n4, n5, n6, n7 := cutelim.Not(j), cutelim.Not(q4), cutelim.Not(q5), cutelim.Not(q6), cutelim.Not(q7)
	s := cutelim.Seq(nj, n4, n5, n6, n7, goal)

	// nj is (A(0) ∧ ∀x (¬A(x) ∨ A(S(x)))) ∧ ∃x ¬A(x). First A(0), with the number 0.
	a0 := nj.A.A
	i0 := a0.Inst(zero)
	base := cutelim.ExOf(s.Plus(nj.A, a0), a0, zero, cutelim.OrOf(s.Plus(i0), i0, i0.A,
		cutelim.ExOf(s.Plus(i0.A), n6, two, cutelim.AxOf(cutelim.Seq(i0.A, n6.Inst(two))))))

	// Then ¬A(u), A(S(u)). For u = 2z take z, and for u = 2z + 1 take z + 1.
	next := nj.A.B.Inst(u)
	na, as := next.A, next.B
	w := na.Inst(z) // u ≠ 2z ∧ u ≠ 2z + 1
	even := as.Inst(z)
	left := cutelim.ExOf(cutelim.Seq(as, w.A), as, z, cutelim.OrOf(cutelim.Seq(even, w.A), even, even.B,
		cutelim.AxOf(cutelim.Seq(even.B, w.A))))
	odd := as.Inst(succ(z))
	t := mul(two, z)
	e7, e5 := n7.Inst(two), n5.Inst(t)
	ax := cutelim.AxOf(cutelim.Seq(odd.A, w.B, e7.Inst(z), e5.Inst(succ(zero)), e5.Inst(zero), n4.Inst(t)))
	c := cutelim.Seq(odd.A, w.B, n4, n5, n7)
	right := cutelim.ExOf(c.Plus(e7, e5, e7.Inst(z), e5.Inst(succ(zero)), e5.Inst(zero)), n4, t, ax)
	right = cutelim.ExOf(c.Plus(e7, e5, e7.Inst(z), e5.Inst(succ(zero))), e5, zero, right)
	right = cutelim.ExOf(c.Plus(e7, e5, e7.Inst(z)), e5, succ(zero), right)
	right = cutelim.ExOf(c.Plus(e7, e7.Inst(z)), n5, t, right)
	right = cutelim.ExOf(c.Plus(e7), e7, z, right)
	right = cutelim.ExOf(c, n7, two, right)
	right = cutelim.ExOf(cutelim.Seq(as, w.B, n4, n5, n7), as, succ(z),
		cutelim.OrOf(cutelim.Seq(odd, w.B, n4, n5, n7), odd, odd.A, right))
	both := cutelim.AndOf(cutelim.Seq(as, w, n4, n5, n7), w, left, right)
	up := cutelim.AllOf(cutelim.Seq(as, na, n4, n5, n7), na, "z", both)
	all := cutelim.AllOf(s.Plus(nj.A, nj.A.B), nj.A.B, "u", cutelim.Or2Of(s.Plus(next), next, up))
	d := cutelim.AndOf(s, nj, cutelim.AndOf(s.Plus(nj.A), nj.A, base, all), cutelim.Identity(goal))

	h := om.Theorem(om.Finite(d, nil), om.Closure(om.Value(j, nil), 0), om.Truth(q4), om.Truth(q5), om.Truth(q6),
		om.Truth(q7))
	return h, d
}
