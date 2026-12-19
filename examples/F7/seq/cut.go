package seq

import (
	"fmt"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/cuho"
)

// region cutel-elim
// elim takes cut-free derivations d1 of Γ ⇒ D and d2 of Γ, D ⇒ C and gives a cut-free derivation of Γ ⇒ C, by the
// cases of the proof of thm:cutel-hauptsatz: d1 does not end with a rule for D (the cut moves up into d1); d2 does
// not end with a rule for D (the cut moves up into d2); or both do, and the cut is replaced by cuts on the parts
// of D. Each call is one step; steps counts them.
func elim(d1, d2 *Deriv, steps *int) *Deriv {
	*steps++
	g, dd, c := d1.Seq.Gamma, d1.Seq.C, d2.Seq.C
	switch d1.Rule {
	case Ax: // D is an atom of Γ: contract the two copies in d2
		return Contract(d2, dd)
	case LBot:
		return mk(g, c, LBot, nil)
	case LAnd:
		return mk(g, c, LAnd, d1.Main, elim(d1.Prem[0], InvAnd(d2, d1.Main), steps))
	case LOr:
		r0 := elim(d1.Prem[0], InvOr(d2, d1.Main, 0), steps)
		r1 := elim(d1.Prem[1], InvOr(d2, d1.Main, 1), steps)
		return mk(g, c, LOr, d1.Main, r0, r1)
	case LImp:
		return mk(g, c, LImp, d1.Main, d1.Prem[0], elim(d1.Prem[1], InvImpL(d2, d1.Main), steps))
	}
	// d1 ends with the right rule for D
	if !acts(d2, dd) {
		switch d2.Rule {
		case Ax:
			return mk(g, c, Ax, c)
		case LBot:
			return mk(g, c, LBot, nil)
		case RAnd, ROr1, ROr2:
			prem := make([]*Deriv, len(d2.Prem))
			for i, p := range d2.Prem {
				prem[i] = elim(d1, p, steps)
			}
			return mk(g, c, d2.Rule, nil, prem...)
		case RImp:
			return mk(g, c, RImp, nil, elim(Weaken(d1, c.A), d2.Prem[0], steps))
		case LAnd:
			return mk(g, c, LAnd, d2.Main, elim(InvAnd(d1, d2.Main), d2.Prem[0], steps))
		case LOr:
			r0 := elim(InvOr(d1, d2.Main, 0), d2.Prem[0], steps)
			r1 := elim(InvOr(d1, d2.Main, 1), d2.Prem[1], steps)
			return mk(g, c, LOr, d2.Main, r0, r1)
		}
		// L→ on a formula M of Γ: the left premise keeps Γ, the right one has B for M
		r0 := elim(d1, d2.Prem[0], steps)
		r1 := elim(InvImpL(d1, d2.Main), d2.Prem[1], steps)
		return mk(g, c, LImp, d2.Main, r0, r1)
	}
	// both premises end with a rule for D: cut on the parts of D
	switch dd.Kind {
	case cuho.And: // Γ ⇒ A and Γ ⇒ B against Γ, A, B ⇒ C
		r := elim(Weaken(d1.Prem[0], dd.B), d2.Prem[0], steps) // Γ, B ⇒ C
		return elim(d1.Prem[1], r, steps)
	case cuho.Or: // Γ ⇒ A against Γ, A ⇒ C, or Γ ⇒ B against Γ, B ⇒ C
		side := 0
		if d1.Rule == ROr2 {
			side = 1
		}
		return elim(d1.Prem[0], d2.Prem[side], steps)
	}
	// Γ, A ⇒ B against Γ, A → B ⇒ A and Γ, B ⇒ C
	a := elim(d1, d2.Prem[0], steps)  // Γ ⇒ A, a cut on D with a lower d2
	b := elim(a, d1.Prem[0], steps)   // Γ ⇒ B, a cut on A
	return elim(b, d2.Prem[1], steps) // Γ ⇒ C, a cut on B
}

// endregion

// A CutStep records one cut of a derivation as Eliminate removes it: the cut formula, the sizes of the cut-free
// derivations of the two premises, the size of the result and the number of steps of elim.
type CutStep struct {
	D                  *P
	Left, Right, After int
	Steps              int
}

func (s CutStep) String() string {
	return fmt.Sprintf("cut on %s: premises of %d and %d rules, %d steps, %d rules after", s.D, s.Left, s.Right,
		s.Steps, s.After)
}

// region cutel-eliminate
// Eliminate removes every cut of d, the upper cuts first, and records each one.
func Eliminate(d *Deriv) (*Deriv, []CutStep) {
	var log []CutStep
	var walk func(d *Deriv) *Deriv
	walk = func(d *Deriv) *Deriv {
		prem := make([]*Deriv, len(d.Prem))
		for i, p := range d.Prem {
			prem[i] = walk(p)
		}
		if d.Rule != Cut {
			return mk(d.Seq.Gamma, d.Seq.C, d.Rule, d.Main, prem...)
		}
		steps := 0
		r := elim(prem[0], prem[1], &steps)
		r = mk(d.Seq.Gamma, d.Seq.C, r.Rule, r.Main, r.Prem...)
		log = append(log, CutStep{d.Main, prem[0].Size(), prem[1].Size(), r.Size(), steps})
		return r
	}
	return walk(d), log
}

// endregion

// Log writes the records of Eliminate, one a line.
func Log(log []CutStep) string {
	var b strings.Builder
	for _, s := range log {
		b.WriteString(s.String() + "\n")
	}
	return b.String()
}
