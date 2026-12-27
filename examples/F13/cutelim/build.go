package cutelim

import "fmt"

// The functions of this file build derivations. Each gives its premises the sequent that the rule needs, by Weaken.

// AxOf is the axiom s.
func AxOf(s Sequent) *Derivation { return &Derivation{Rule: Ax, Seq: s} }

// AndOf derives s, which has the main formula f, from derivations of parts of s, f.A and s, f.B.
func AndOf(s Sequent, f *Formula, d, e *Derivation) *Derivation {
	return &Derivation{Rule: AndR, Seq: s, Main: f, Prem: []*Derivation{Weaken(d, s.Plus(f.A)), Weaken(e, s.Plus(f.B))}}
}

// OrOf derives s from a derivation of a part of s, side.
func OrOf(s Sequent, f, side *Formula, d *Derivation) *Derivation {
	return &Derivation{Rule: OrR, Seq: s, Main: f, Side: side, Prem: []*Derivation{Weaken(d, s.Plus(side))}}
}

// Or2Of derives s from a derivation of a part of s, f.A, f.B, by two steps.
func Or2Of(s Sequent, f *Formula, d *Derivation) *Derivation {
	return OrOf(s, f, f.A, OrOf(s.Plus(f.A), f, f.B, d))
}

// AllOf derives s from a derivation of a part of s, f.Inst(y).
func AllOf(s Sequent, f *Formula, y string, d *Derivation) *Derivation {
	return &Derivation{Rule: AllR, Seq: s, Main: f, Var: y, Prem: []*Derivation{Weaken(d, s.Plus(f.Inst(V(y))))}}
}

// ExOf derives s from a derivation of a part of s, f.Inst(t).
func ExOf(s Sequent, f *Formula, t Term, d *Derivation) *Derivation {
	return &Derivation{Rule: ExR, Seq: s, Main: f, Term: t, Prem: []*Derivation{Weaken(d, s.Plus(f.Inst(t)))}}
}

// CutOf derives s from derivations of parts of s, c and s, Not(c).
func CutOf(s Sequent, c *Formula, d, e *Derivation) *Derivation {
	return &Derivation{Rule: Cut, Seq: s, Main: c, Prem: []*Derivation{Weaken(d, s.Plus(c)), Weaken(e, s.Plus(Not(c)))}}
}

// Identity derives f, Not(f) with the height 2·Rank(f).
func Identity(f *Formula) *Derivation {
	g := Not(f)
	s := Seq(f, g)
	switch f.Op {
	case And:
		return AndOf(s, f, OrOf(s.Plus(f.A), g, g.A, Identity(f.A)), OrOf(s.Plus(f.B), g, g.B, Identity(f.B)))
	case All:
		y := fresh("a", s.Free())
		i := f.Inst(V(y))
		return AllOf(s, f, y, ExOf(s.Plus(i), g, V(y), Identity(i)))
	case Or, Ex:
		return Identity(g)
	}
	return AxOf(s)
}

// fresh gives a name that is not in used.
func fresh(base string, used map[string]bool) string {
	for i := 0; ; i++ {
		if x := fmt.Sprintf("%s%d", base, i); !used[x] {
			return x
		}
	}
}
