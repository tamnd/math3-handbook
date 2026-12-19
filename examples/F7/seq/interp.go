package seq

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F7/cuho"
)

// Top is ⊤, written ⊥ → ⊥.
func Top() *P { return cuho.Im(cuho.Falsum(), cuho.Falsum()) }

func isTop(a *P) bool { return a.Kind == cuho.Imp && a.A.Kind == cuho.Bot && a.B.Kind == cuho.Bot }

// minus removes the formulas of h from g, one occurrence each.
func minus(g, h []*P) []*P {
	for _, a := range h {
		g = without(g, a)
	}
	return g
}

// simp applies the laws of ⊤ and ⊥, such as ⊤ ∧ A = A and ⊥ ∨ A = A, at the top of a formula whose parts are
// already simplified. The result is equivalent and has no new atoms.
func simp(a *P) *P {
	l, r := a.A, a.B
	switch a.Kind {
	case cuho.And:
		switch {
		case isTop(l):
			return r
		case isTop(r):
			return l
		case l.Kind == cuho.Bot || r.Kind == cuho.Bot:
			return cuho.Falsum()
		}
	case cuho.Or:
		switch {
		case isTop(l) || isTop(r):
			return Top()
		case l.Kind == cuho.Bot:
			return r
		case r.Kind == cuho.Bot:
			return l
		}
	case cuho.Imp:
		switch {
		case isTop(l):
			return r
		case isTop(r) || l.Kind == cuho.Bot:
			return Top()
		}
	}
	return a
}

// Interpolate reads an interpolant off a cut-free derivation of Γ1, Γ2 ⇒ C, where g1 lists Γ1 (thm:cutel-
// interpolation): a formula I with Γ1 ⇒ I and Γ2, I ⇒ C, whose atoms occur both in Γ1 and in Γ2, C. It goes up
// the derivation and keeps track of which part each formula of Γ belongs to. At the left premise of L→ the two
// parts change roles, since the formula A on the right of that premise comes from the part that holds A → B.
func Interpolate(d *Deriv, g1 []*P) (*P, error) {
	g2 := minus(d.Seq.Gamma, g1)
	c, m := d.Seq.C, d.Main
	in1 := m != nil && index(g1, m) >= 0
	sub := func(i int, g1 []*P) (*P, error) { return Interpolate(d.Prem[i], g1) }
	two := func(g1a, g1b []*P, join func(a, b *P) *P) (*P, error) {
		a, err := sub(0, g1a)
		if err != nil {
			return nil, err
		}
		b, err := sub(1, g1b)
		if err != nil {
			return nil, err
		}
		return simp(join(a, b)), nil
	}
	// region cutel-interpolate
	switch d.Rule {
	case Ax:
		if index(g1, c) >= 0 {
			return c, nil
		}
		return Top(), nil
	case LBot:
		if index(g1, cuho.Falsum()) >= 0 {
			return cuho.Falsum(), nil
		}
		return Top(), nil
	case RAnd:
		return two(g1, g1, cuho.Cj)
	case ROr1, ROr2, RImp:
		return sub(0, g1)
	case LAnd:
		if in1 {
			return sub(0, with(without(g1, m), m.A, m.B))
		}
		return sub(0, g1)
	case LOr:
		if in1 {
			rest := without(g1, m)
			return two(with(rest, m.A), with(rest, m.B), cuho.Dj)
		}
		return two(g1, g1, cuho.Cj)
	case LImp:
		if in1 { // J with Γ2 ⇒ J and Γ1, J ⇒ A; K from the right premise; I = J → K
			return two(g2, with(without(g1, m), m.B), cuho.Im)
		}
		return two(g1, g1, cuho.Cj)
	}
	// endregion
	return nil, fmt.Errorf("%s at %s: the derivation has a cut", d.Rule, d.Seq)
}
