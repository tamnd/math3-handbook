package seq

import (
	"fmt"
	"sort"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/cuho"
)

// An LK is a derivation in the classical calculus of Section 4.7, whose sequents Γ ⇒ Δ have a list Δ of formulas on
// the right. Its rules are those of G3cp: Ax (an atom on both sides), L⊥ and a left and a right rule for each
// connective, with Main the formula that the rule acts on.
type LK struct {
	Gamma, Delta []*P
	Rule         string
	Main         *P
	Prem         []*LK
}

// ProveLK searches for a derivation of Γ ⇒ Δ in G3cp. Each rule of G3cp loses nothing, so the search takes the
// first formula that is not an atom and never goes back. If it gets stuck at a sequent of atoms, it gives the
// assignment that makes the atoms of the left side true and the others false, which refutes Γ ⇒ Δ.
func ProveLK(g, delta []*P) (*LK, map[string]bool) {
	for _, c := range delta {
		if c.Kind == cuho.Atom && index(g, c) >= 0 {
			return &LK{g, delta, Ax, c, nil}, nil
		}
	}
	if index(g, cuho.Falsum()) >= 0 {
		return &LK{g, delta, LBot, nil, nil}, nil
	}
	step := func(rule string, m *P, prem ...[2][]*P) (*LK, map[string]bool) {
		var ds []*LK
		for _, p := range prem {
			d, refute := ProveLK(p[0], p[1])
			if d == nil {
				return nil, refute
			}
			ds = append(ds, d)
		}
		return &LK{g, delta, rule, m, ds}, nil
	}
	// region cutel-lk
	for _, m := range g {
		rest := without(g, m)
		switch m.Kind {
		case cuho.And:
			return step(LAnd, m, [2][]*P{with(rest, m.A, m.B), delta})
		case cuho.Or:
			return step(LOr, m, [2][]*P{with(rest, m.A), delta}, [2][]*P{with(rest, m.B), delta})
		case cuho.Imp:
			return step(LImp, m, [2][]*P{rest, with(delta, m.A)}, [2][]*P{with(rest, m.B), delta})
		}
	}
	for _, m := range delta {
		rest := without(delta, m)
		switch m.Kind {
		case cuho.And:
			return step(RAnd, m, [2][]*P{g, with(rest, m.A)}, [2][]*P{g, with(rest, m.B)})
		case cuho.Or:
			return step("R∨", m, [2][]*P{g, with(rest, m.A, m.B)})
		case cuho.Imp:
			return step(RImp, m, [2][]*P{with(g, m.A), with(rest, m.B)})
		}
	}
	// endregion
	refute := map[string]bool{}
	for _, a := range g {
		if a.Kind == cuho.Atom {
			refute[a.Name] = true
		}
	}
	for _, a := range delta {
		if a.Kind == cuho.Atom {
			refute[a.Name] = false
		}
	}
	return nil, refute
}

// String writes Γ ⇒ Δ.
func (d *LK) String() string {
	s := "⇒ " + cuho.Join(d.Delta)
	if len(d.Gamma) > 0 {
		s = cuho.Join(d.Gamma) + " " + s
	}
	return s
}

// ShowLK writes an LK derivation as Show writes one of LJ.
func ShowLK(d *LK) string {
	var b strings.Builder
	var walk func(d *LK, depth int)
	walk = func(d *LK, depth int) {
		fmt.Fprintf(&b, "%s%-4s %s\n", strings.Repeat("  ", depth), d.Rule, d)
		for _, p := range d.Prem {
			walk(p, depth+1)
		}
	}
	walk(d, 0)
	return b.String()
}

// Assignment writes a refuting assignment as p = 1, q = 0 in the order of the names.
func Assignment(v map[string]bool) string {
	var names []string
	for x := range v {
		names = append(names, x)
	}
	sort.Strings(names)
	var s []string
	for _, x := range names {
		b := "0"
		if v[x] {
			b = "1"
		}
		s = append(s, x+" = "+b)
	}
	return strings.Join(s, ", ")
}
