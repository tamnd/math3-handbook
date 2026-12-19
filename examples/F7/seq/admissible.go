package seq

import "github.com/tamnd/math3-handbook/examples/F7/cuho"

// mk builds a derivation step.
func mk(g []*P, c *P, rule string, main *P, prem ...*Deriv) *Deriv {
	return &Deriv{Seq: Sequent{g, c}, Rule: rule, Main: main, Prem: prem}
}

// down applies f to each premise and rebuilds the step with the left side edit(Γ): the case of a step whose rule
// does not act on the formula that f changes, so that each premise still has that formula.
func down(d *Deriv, edit func([]*P) []*P, f func(*Deriv) *Deriv) *Deriv {
	prem := make([]*Deriv, len(d.Prem))
	for i, p := range d.Prem {
		prem[i] = f(p)
	}
	return mk(edit(d.Seq.Gamma), d.Seq.C, d.Rule, d.Main, prem...)
}

// acts reports whether the step d is a left rule that acts on a formula equal to a.
func acts(d *Deriv, a *P) bool {
	switch d.Rule {
	case LAnd, LOr, LImp:
		return cuho.Equal(d.Main, a)
	}
	return false
}

// region cutel-weaken
// Weaken adds a to the left side of every sequent of d: a derivation of Γ ⇒ C becomes one of Γ, a ⇒ C with the
// same height (lem:cutel-weaken).
func Weaken(d *Deriv, a *P) *Deriv {
	return down(d, func(g []*P) []*P { return with(g, a) }, func(p *Deriv) *Deriv { return Weaken(p, a) })
}

// endregion

// region cutel-invert
// InvAnd turns a derivation of Γ, A ∧ B ⇒ C into one of Γ, A, B ⇒ C, no higher (prop:cutel-inversion).
func InvAnd(d *Deriv, ab *P) *Deriv {
	if acts(d, ab) {
		return d.Prem[0]
	}
	edit := func(g []*P) []*P { return with(without(g, ab), ab.A, ab.B) }
	return down(d, edit, func(p *Deriv) *Deriv { return InvAnd(p, ab) })
}

// InvOr turns a derivation of Γ, A ∨ B ⇒ C into one of Γ, A ⇒ C (side 0) or of Γ, B ⇒ C (side 1).
func InvOr(d *Deriv, ab *P, side int) *Deriv {
	if acts(d, ab) {
		return d.Prem[side]
	}
	x := ab.A
	if side == 1 {
		x = ab.B
	}
	edit := func(g []*P) []*P { return with(without(g, ab), x) }
	return down(d, edit, func(p *Deriv) *Deriv { return InvOr(p, ab, side) })
}

// InvImpL turns a derivation of Γ, A → B ⇒ C into one of Γ, B ⇒ C.
func InvImpL(d *Deriv, ab *P) *Deriv {
	if acts(d, ab) {
		return d.Prem[1]
	}
	edit := func(g []*P) []*P { return with(without(g, ab), ab.B) }
	return down(d, edit, func(p *Deriv) *Deriv { return InvImpL(p, ab) })
}

// InvImpR turns a derivation of Γ ⇒ A → B into one of Γ, A ⇒ B. Every premise of a left rule has A → B on the
// right, except the left premise of L→, which gets A by weakening.
func InvImpR(d *Deriv) *Deriv {
	ab := d.Seq.C
	if d.Rule == RImp {
		return d.Prem[0]
	}
	prem := make([]*Deriv, len(d.Prem))
	for i, p := range d.Prem {
		if d.Rule == LImp && i == 0 {
			prem[i] = Weaken(p, ab.A)
		} else {
			prem[i] = InvImpR(p)
		}
	}
	return mk(with(d.Seq.Gamma, ab.A), ab.B, d.Rule, d.Main, prem...)
}

// endregion

// region cutel-contract
// Contract turns a derivation of Γ, A, A ⇒ C into one of Γ, A ⇒ C, no higher (thm:cutel-admissible). If the last
// rule acts on one copy of A, the other copy is taken apart by an inversion, and the parts are contracted.
func Contract(d *Deriv, a *P) *Deriv {
	g, c := without(d.Seq.Gamma, a), d.Seq.C
	if !acts(d, a) {
		return down(d, func(h []*P) []*P { return without(h, a) }, func(p *Deriv) *Deriv { return Contract(p, a) })
	}
	switch a.Kind {
	case cuho.And:
		p := InvAnd(d.Prem[0], a) // Γ', A, B, A, B ⇒ C
		return mk(g, c, LAnd, a, Contract(Contract(p, a.A), a.B))
	case cuho.Or:
		p0 := Contract(InvOr(d.Prem[0], a, 0), a.A)
		p1 := Contract(InvOr(d.Prem[1], a, 1), a.B)
		return mk(g, c, LOr, a, p0, p1)
	}
	p0 := Contract(d.Prem[0], a)               // Γ', A → B ⇒ A
	p1 := Contract(InvImpL(d.Prem[1], a), a.B) // Γ', B ⇒ C
	return mk(g, c, LImp, a, p0, p1)
}

// endregion
