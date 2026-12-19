package seq

import (
	"fmt"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/cuho"
)

// The four rules of G4ip for a formula A → B on the left, by the form of A. G4ip keeps the other rules of LJ and
// has no rule L→.
const (
	L0Imp   = "L0→"
	LAndImp = "L∧→"
	LOrImp  = "L∨→"
	LImpImp = "L→→"
)

// CheckG4 tests that every step of d is an instance of a rule of G4ip.
func CheckG4(d *Deriv) error {
	for _, p := range d.Prem {
		if err := CheckG4(p); err != nil {
			return err
		}
	}
	g, c, m := d.Seq.Gamma, d.Seq.C, d.Main
	bad := func(why string) error { return fmt.Errorf("%s at %s: %s", d.Rule, d.Seq, why) }
	prem := func(i int, gamma []*P, cc *P) bool {
		s := d.Prem[i].Seq
		return same(s.Gamma, gamma) && cuho.Equal(s.C, cc)
	}
	switch d.Rule {
	case LImp, Cut:
		return bad("not a rule of G4ip")
	case L0Imp, LAndImp, LOrImp, LImpImp:
	default:
		return checkStep(d)
	}
	if m == nil || m.Kind != cuho.Imp || index(g, m) < 0 {
		return bad("no implication to act on")
	}
	rest, a, b := without(g, m), m.A, m.B
	n := map[string]int{L0Imp: 1, LAndImp: 1, LOrImp: 1, LImpImp: 2}[d.Rule]
	if len(d.Prem) != n {
		return bad(fmt.Sprintf("%d premises, not %d", len(d.Prem), n))
	}
	ok := false
	switch d.Rule {
	case L0Imp:
		ok = a.Kind == cuho.Atom && index(rest, a) >= 0 && prem(0, with(rest, b), c)
	case LAndImp:
		ok = a.Kind == cuho.And && prem(0, with(rest, cuho.Im(a.A, cuho.Im(a.B, b))), c)
	case LOrImp:
		ok = a.Kind == cuho.Or && prem(0, with(rest, cuho.Im(a.A, b), cuho.Im(a.B, b)), c)
	case LImpImp:
		ok = a.Kind == cuho.Imp && prem(0, with(rest, cuho.Im(a.B, b)), a) && prem(1, with(rest, b), c)
	}
	if !ok {
		return bad("the premises do not match")
	}
	return nil
}

// Prove searches for a derivation of Γ ⇒ C in G4ip. It first applies the rules that lose nothing (the axiom, L⊥,
// L∧, L∨, R∧, R→, L0→, L∧→ and L∨→), then tries R∨1, R∨2 and L→→ in turn. Every premise is smaller than its
// conclusion in the order of thm:cutel-g4ip-terminates, so the search stops. On failure it gives a failed branch:
// the sequents from Γ ⇒ C up to one at which no rule succeeds. Calls counts the sequents tried.
func Prove(g []*P, c *P) (d *Deriv, failed []Sequent, calls int) {
	var prove func(g []*P, c *P) (*Deriv, []Sequent)
	prove = func(g []*P, c *P) (*Deriv, []Sequent) {
		calls++
		s := Sequent{g, c}
		step := func(rule string, m *P, prem ...Sequent) (*Deriv, []Sequent) {
			ds := make([]*Deriv, len(prem))
			for i, p := range prem {
				d, f := prove(p.Gamma, p.C)
				if d == nil {
					return nil, append([]Sequent{s}, f...)
				}
				ds[i] = d
			}
			return mk(g, c, rule, m, ds...), nil
		}
		if c.Kind == cuho.Atom && index(g, c) >= 0 {
			return mk(g, c, Ax, c), nil
		}
		if index(g, cuho.Falsum()) >= 0 {
			return mk(g, c, LBot, nil), nil
		}
		// region cutel-g4ip
		for _, m := range g {
			rest := without(g, m)
			switch {
			case m.Kind == cuho.And:
				return step(LAnd, m, Sequent{with(rest, m.A, m.B), c})
			case m.Kind == cuho.Or:
				return step(LOr, m, Sequent{with(rest, m.A), c}, Sequent{with(rest, m.B), c})
			case m.Kind != cuho.Imp:
			case m.A.Kind == cuho.Atom && index(rest, m.A) >= 0:
				return step(L0Imp, m, Sequent{with(rest, m.B), c})
			case m.A.Kind == cuho.And:
				return step(LAndImp, m, Sequent{with(rest, cuho.Im(m.A.A, cuho.Im(m.A.B, m.B))), c})
			case m.A.Kind == cuho.Or:
				return step(LOrImp, m, Sequent{with(rest, cuho.Im(m.A.A, m.B), cuho.Im(m.A.B, m.B)), c})
			}
		}
		switch c.Kind {
		case cuho.And:
			return step(RAnd, nil, Sequent{g, c.A}, Sequent{g, c.B})
		case cuho.Imp:
			return step(RImp, nil, Sequent{with(g, c.A), c.B})
		}
		var first []Sequent
		try := func(d *Deriv, f []Sequent) *Deriv {
			if d == nil && first == nil {
				first = f
			}
			return d
		}
		if c.Kind == cuho.Or {
			if d := try(step(ROr1, nil, Sequent{g, c.A})); d != nil {
				return d, nil
			}
			if d := try(step(ROr2, nil, Sequent{g, c.B})); d != nil {
				return d, nil
			}
		}
		for _, m := range g {
			if m.Kind == cuho.Imp && m.A.Kind == cuho.Imp {
				rest := without(g, m)
				p0 := Sequent{with(rest, cuho.Im(m.A.B, m.B)), m.A}
				if d := try(step(LImpImp, m, p0, Sequent{with(rest, m.B), c})); d != nil {
					return d, nil
				}
			}
		}
		// endregion
		if first == nil {
			first = []Sequent{s}
		}
		return nil, first
	}
	d, failed = prove(g, c)
	return d, failed, calls
}

// Branch writes a failed branch, one sequent a line.
func Branch(f []Sequent) string {
	var b strings.Builder
	for i, s := range f {
		fmt.Fprintf(&b, "%-2d %s\n", i, s)
	}
	return b.String()
}

// region cutel-g4-to-lj
// ToLJ turns a derivation in G4ip into one in LJ with cuts, for prop:cutel-g4ip-equivalent: L0→ is an instance of
// L→, and each of the other three rules is a cut with a formula that LJ derives from A → B.
func ToLJ(d *Deriv) *Deriv {
	prem := make([]*Deriv, len(d.Prem))
	for i, p := range d.Prem {
		prem[i] = ToLJ(p)
	}
	g, c, m := d.Seq.Gamma, d.Seq.C, d.Main
	switch d.Rule {
	case L0Imp: // L→ with the axiom on the left
		return mk(g, c, LImp, m, mk(g, m.A, Ax, m.A), prem[0])
	case LAndImp, LOrImp, LImpImp:
	default:
		return mk(g, c, d.Rule, m, prem...)
	}
	rest, a, b := without(g, m), m.A, m.B
	// from gives Γ ⇒ X → B from a derivation of Γ, X ⇒ A, by L→ on A → B
	from := func(x *P, toA *Deriv) *Deriv {
		gx := with(g, x)
		return mk(g, cuho.Im(x, b), RImp, nil, mk(gx, b, LImp, m, toA, Id(with(rest, x), b)))
	}
	switch d.Rule {
	case LAndImp: // Γ ⇒ C → (D → B) by R→ twice, then L→ with Γ, C, D ⇒ C ∧ D
		cd := with(g, a.A, a.B)
		toA := mk(cd, a, RAnd, nil, Weaken(Id(g, a.A), a.B), Id(with(g, a.A), a.B))
		inner := mk(with(g, a.A), cuho.Im(a.B, b), RImp, nil,
			mk(cd, b, LImp, m, toA, Id(with(rest, a.A, a.B), b)))
		n := cuho.Im(a.A, cuho.Im(a.B, b))
		return mk(g, c, Cut, n, mk(g, n, RImp, nil, inner), Weaken(prem[0], m))
	case LOrImp: // Γ ⇒ C → B and Γ ⇒ D → B, by R∨1 and R∨2
		cb := from(a.A, mk(with(g, a.A), a, ROr1, nil, Id(g, a.A)))
		db := from(a.B, mk(with(g, a.B), a, ROr2, nil, Id(g, a.B)))
		inner := mk(with(g, cb.Seq.C), c, Cut, db.Seq.C, Weaken(db, cb.Seq.C), Weaken(prem[0], m))
		return mk(g, c, Cut, cb.Seq.C, cb, inner)
	}
	// L→→: Γ ⇒ D → B, by R→ on C → D from Γ, D, C ⇒ D, cut into the left premise; the right premise is L→'s
	gd := with(g, a.B)
	db := from(a.B, mk(gd, a, RImp, nil, Id(with(g, a.A), a.B)))
	left := mk(g, a, Cut, db.Seq.C, db, Weaken(prem[0], m))
	return mk(g, c, LImp, m, left, prem[1])
}

// endregion
