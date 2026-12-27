package extract

import (
	"fmt"
	"maps"
	"slices"
)

// Rule is the last rule of a derivation.
type Rule int

// The rules of natural deduction that the program knows. A Fact is a formula
// without quantifiers and without "or" that the equations of System T prove.
// Cases is "P or not P" for a formula P of this kind.
const (
	Hyp Rule = iota
	Fact
	Cases
	AndI
	AndE1
	AndE2
	OrI1
	OrI2
	OrE
	ImpI
	ImpE
	BotE
	AllI
	AllE
	ExI
	ExE
	Ind
)

// Deriv is a derivation of End. A rule that discharges assumptions has their
// names in L and M. X is the variable of the rule and T its term. F is the
// induction hypothesis f(x) of an induction.
type Deriv struct {
	Rule Rule
	End  *Formula
	P    []*Deriv
	L, M string
	X, T *Term
	F    *Formula
}

func must(ok bool, format string, args ...any) {
	if !ok {
		panic(fmt.Sprintf(format, args...))
	}
}

// closes says if the rule discharges the name l in its premise i.
func (d *Deriv) closes(i int, l string) bool {
	switch d.Rule {
	case ImpI:
		return l == d.L
	case OrE:
		return i == 1 && l == d.L || i == 2 && l == d.M
	case ExE, Ind:
		return i == 1 && l == d.L
	}
	return false
}

// uses says if each open assumption of d with the name l is the formula f.
func (d *Deriv) uses(l string, f *Formula) bool {
	if d.Rule == Hyp && d.L == l {
		return Same(d.End, f)
	}
	for i, p := range d.P {
		if !d.closes(i, l) && !p.uses(l, f) {
			return false
		}
	}
	return true
}

// rename puts the variable y for x in all formulas and terms of d. Gen, Take
// and Induct give their variable a new name in this way, so that it cannot
// meet another variable with the same name.
func (d *Deriv) rename(x string, y *Term) *Deriv {
	e := *d
	e.End, e.P = Subst(d.End, x, y), nil
	if d.F != nil {
		e.F = Subst(d.F, x, y)
	}
	if d.T != nil {
		e.T = Replace(d.T, x, y)
	}
	for _, p := range d.P {
		e.P = append(e.P, p.rename(x, y))
	}
	return &e
}

// Assume uses the assumption f with the name l.
func Assume(l string, f *Formula) *Deriv { return &Deriv{Rule: Hyp, L: l, End: f} }

// ByFact is a leaf with a formula that is true for all values.
func ByFact(f *Formula) *Deriv { return &Deriv{Rule: Fact, End: f} }

// ByCases is the leaf "P or not P".
func ByCases(p *Formula) *Deriv { return &Deriv{Rule: Cases, End: Disj(p, Not(p))} }

// Both derives A and B.
func Both(a, b *Deriv) *Deriv {
	return &Deriv{Rule: AndI, P: []*Deriv{a, b}, End: Conj(a.End, b.End)}
}

// First and Second take a conjunction apart.
func First(d *Deriv) *Deriv {
	must(d.End.Op == And, "First: no conjunction")
	return &Deriv{Rule: AndE1, P: []*Deriv{d}, End: d.End.A}
}

// Second derives the right part of a conjunction.
func Second(d *Deriv) *Deriv {
	must(d.End.Op == And, "Second: no conjunction")
	return &Deriv{Rule: AndE2, P: []*Deriv{d}, End: d.End.B}
}

// Left derives "A or b" from A, and Right derives "a or B" from B.
func Left(d *Deriv, b *Formula) *Deriv {
	return &Deriv{Rule: OrI1, P: []*Deriv{d}, End: Disj(d.End, b)}
}

// Right derives "a or B" from B.
func Right(a *Formula, d *Deriv) *Deriv {
	return &Deriv{Rule: OrI2, P: []*Deriv{d}, End: Disj(a, d.End)}
}

// Either derives C from "A or B", from A with the name l and from B with m.
func Either(d *Deriv, l string, a *Deriv, m string, b *Deriv) *Deriv {
	must(d.End.Op == Or && Same(a.End, b.End), "Either: wrong formulas")
	must(a.uses(l, d.End.A) && b.uses(m, d.End.B), "Either: wrong assumption")
	return &Deriv{Rule: OrE, P: []*Deriv{d, a, b}, L: l, M: m, End: a.End}
}

// Suppose derives f -> B from a derivation of B that uses f with the name l.
func Suppose(l string, f *Formula, d *Deriv) *Deriv {
	must(d.uses(l, f), "Suppose: wrong assumption")
	return &Deriv{Rule: ImpI, P: []*Deriv{d}, L: l, End: Then(f, d.End)}
}

// Use is modus ponens, for one or more premises.
func Use(d *Deriv, as ...*Deriv) *Deriv {
	for _, a := range as {
		must(d.End.Op == Imp && Same(d.End.A, a.End), "Use: wrong premise")
		d = &Deriv{Rule: ImpE, P: []*Deriv{d, a}, End: d.End.B}
	}
	return d
}

// Absurd derives any formula from falsity.
func Absurd(d *Deriv, f *Formula) *Deriv {
	must(d.End.Op == Bot, "Absurd: no falsity")
	return &Deriv{Rule: BotE, P: []*Deriv{d}, End: f}
}

// Gen derives "for all x, A".
func Gen(x *Term, d *Deriv) *Deriv {
	y := newVar(x.Name, x.Type)
	return &Deriv{Rule: AllI, P: []*Deriv{d.rename(x.Name, y)}, X: y, End: Forall(x, d.End)}
}

// At takes the case t of a formula "for all x, A".
func At(d *Deriv, t *Term) *Deriv {
	must(d.End.Op == All, "At: no universal formula")
	return &Deriv{Rule: AllE, P: []*Deriv{d}, T: t, End: Subst(d.End.A, d.End.X.Name, t)}
}

// Witness derives the formula f = "there is an x with A" from A(t).
func Witness(f *Formula, t *Term, d *Deriv) *Deriv {
	must(f.Op == Ex && Same(Subst(f.A, f.X.Name, t), d.End), "Witness: wrong case")
	return &Deriv{Rule: ExI, P: []*Deriv{d}, T: t, End: f}
}

// Take derives C from "there is an x with A" and from a derivation of C that
// uses A(x) with the name l.
func Take(d *Deriv, x *Term, l string, c *Deriv) *Deriv {
	must(d.End.Op == Ex, "Take: no existence formula")
	must(c.uses(l, Subst(d.End.A, d.End.X.Name, x)), "Take: wrong assumption")
	y := newVar(x.Name, x.Type)
	r := c.rename(x.Name, y)
	must(Same(r.End, c.End), "Take: the variable is free in the conclusion")
	must(r.uses(l, Subst(d.End.A, d.End.X.Name, y)), "Take: the variable is free in the premise")
	return &Deriv{Rule: ExE, P: []*Deriv{d, r}, X: y, L: l, End: c.End}
}

// Induct derives f(t) from f(0) and from a derivation of f(x + 1) that uses
// f(x) with the name l. The induction variable is x.
func Induct(f *Formula, x *Term, zero *Deriv, l string, step *Deriv, t *Term) *Deriv {
	must(Same(Subst(f, x.Name, O), zero.End), "Induct: wrong start")
	must(Same(Subst(f, x.Name, S(x)), step.End), "Induct: wrong step")
	must(step.uses(l, f), "Induct: wrong assumption")
	y := newVar(x.Name, x.Type)
	return &Deriv{Rule: Ind, P: []*Deriv{zero, step.rename(x.Name, y)}, X: y, L: l, T: t,
		F: Subst(f, x.Name, y), End: Subst(f, x.Name, t)}
}

// Leaves collects the facts and the formulas of Cases in a derivation.
func Leaves(d *Deriv) []*Formula {
	if d.Rule == Fact || d.Rule == Cases {
		return []*Formula{d.End}
	}
	var out []*Formula
	for _, p := range d.P {
		out = append(out, Leaves(p)...)
	}
	return out
}

// Context has for each open assumption its formula and its witnesses.
type Context map[string]Assumption

// Assumption is a formula with terms for its witnesses.
type Assumption struct {
	F *Formula
	W []*Term
}

func (c Context) with(l string, f *Formula, w []*Term) Context {
	d := maps.Clone(c)
	if d == nil {
		d = Context{}
	}
	d[l] = Assumption{f, w}
	return d
}

func vars(base string, ts []*Type) []*Term {
	var out []*Term
	for _, t := range ts {
		out = append(out, newVar(base, t))
	}
	return out
}

func lams(xs, bodies []*Term) []*Term {
	var out []*Term
	for _, b := range bodies {
		for _, x := range slices.Backward(xs) {
			b = Lam(x, b)
		}
		out = append(out, b)
	}
	return out
}

func zeros(ts []*Type) []*Term {
	var out []*Term
	for _, t := range ts {
		out = append(out, Zeros(t))
	}
	return out
}

func ifs(ts []*Type, z *Term, a, b []*Term) []*Term {
	var out []*Term
	for i, t := range ts {
		out = append(out, If(t, z, a[i], b[i]))
	}
	return out
}

func replaceAll(ts []*Term, x string, u *Term) []*Term {
	var out []*Term
	for _, t := range ts {
		out = append(out, Replace(t, x, u))
	}
	return out
}

// recursion gives r(t) with r(0) = a and r(x + 1) = g, where g contains x and
// the variables v for r(x). A list with more than one entry is packed first.
func recursion(ts []*Type, a []*Term, x *Term, v, g []*Term, t *Term) []*Term {
	switch len(ts) {
	case 0:
		return nil
	case 1:
		return []*Term{R(ts[0], a[0], Lam(x, Lam(v[0], g[0])), t)}
	}
	return tupled(ts, a, x, v, g, t)
}

// tupled packs a list into one function, as in the lemma on lists.
func tupled(ts []*Type, a []*Term, x *Term, v, g []*Term, t *Term) []*Term {
	var args [][]*Type
	flat := []*Type{Nat}
	for _, ti := range ts {
		var as []*Type
		for ; ti.Arg != nil; ti = ti.Res {
			as = append(as, ti.Arg)
		}
		args = append(args, as)
		flat = append(flat, as...)
	}
	packed := under(flat, []*Type{Nat})[0]
	pack := func(b []*Term) *Term {
		ws := vars("w", flat)
		body, at := O, len(ws)
		for i := len(b) - 1; i >= 0; i-- {
			at -= len(args[i])
			body = If(Nat, Monus(ws[0], Num(i)), Ap(b[i], ws[at:at+len(args[i])]...), body)
		}
		return lams(ws, []*Term{body})[0]
	}
	entry := func(h *Term, i int) *Term {
		var xs, all []*Term
		all = append(all, Num(i))
		for j, as := range args {
			if j == i {
				xs = vars("w", as)
				all = append(all, xs...)
			} else {
				all = append(all, zeros(as)...)
			}
		}
		return lams(xs, []*Term{Ap(h, all...)})[0]
	}
	h := newVar("h", packed)
	step := slices.Clone(g)
	for i := range v {
		step = replaceAll(step, v[i].Name, entry(h, i))
	}
	r := R(packed, pack(a), Lam(x, Lam(h, pack(step))), t)
	var out []*Term
	for i := range ts {
		out = append(out, entry(r, i))
	}
	return out
}
