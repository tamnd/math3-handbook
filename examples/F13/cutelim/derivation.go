package cutelim

import "fmt"

// region derivation

// A Rule is one of the six rules of the calculus.
type Rule int

// The six rules.
const (
	Ax Rule = iota
	AndR
	OrR
	AllR
	ExR
	Cut
)

// A Derivation is a tree. Seq is its last sequent and Rule its last rule. Main is the main formula of the rule, or
// the cut formula. Side is the part that OrR uses, Term the term of ExR, and Var the eigenvariable of AllR.
type Derivation struct {
	Rule Rule
	Seq  Sequent
	Main *Formula
	Side *Formula
	Term Term
	Var  string
	Prem []*Derivation
}

// endregion

// minors gives the formula that each premise has in addition to the context.
func (d *Derivation) minors() []*Formula {
	switch d.Rule {
	case AndR:
		return []*Formula{d.Main.A, d.Main.B}
	case OrR:
		return []*Formula{d.Side}
	case AllR:
		return []*Formula{d.Main.Inst(V(d.Var))}
	case ExR:
		return []*Formula{d.Main.Inst(d.Term)}
	case Cut:
		return []*Formula{d.Main, Not(d.Main)}
	}
	return nil
}

var ruleOp = map[Rule]Op{AndR: And, OrR: Or, AllR: All, ExR: Ex}

// Check says whether each step of d is an instance of its rule. A premise is Γ, B for a context Γ and the minor
// formula B, and the conclusion is Γ with the main formula, or Γ after a cut.
func Check(d *Derivation) error {
	if d.Rule == Ax {
		if len(d.Prem) > 0 || !Axiom(d.Seq) {
			return fmt.Errorf("no axiom: %s", d.Seq)
		}
		return nil
	}
	if op, ok := ruleOp[d.Rule]; ok && (d.Main.Op != op || !d.Seq.Has(d.Main)) {
		return fmt.Errorf("wrong main formula %s of %s", d.Main, d.Seq)
	}
	if d.Rule == OrR && !d.Side.Eq(d.Main.A) && !d.Side.Eq(d.Main.B) {
		return fmt.Errorf("%s is no part of %s", d.Side, d.Main)
	}
	if d.Rule == AllR && d.Seq.Free()[d.Var] {
		return fmt.Errorf("the eigenvariable %s is free in %s", d.Var, d.Seq)
	}
	ms := d.minors()
	if len(ms) != len(d.Prem) {
		return fmt.Errorf("wrong number of premises above %s", d.Seq)
	}
	for i, p := range d.Prem {
		// The premise is Γ, B with Γ, A = d.Seq. So it lies between d.Seq without A, and d.Seq, both with B.
		low := d.Seq
		if d.Rule != Cut {
			low = low.Minus(d.Main)
		}
		if !low.Plus(ms[i]).Sub(p.Seq) || !p.Seq.Sub(d.Seq.Plus(ms[i])) {
			return fmt.Errorf("the premise %s does not fit %s", p.Seq, d.Seq)
		}
		if err := Check(p); err != nil {
			return err
		}
	}
	return nil
}

// Height is 0 for an axiom, and one more than the largest height of a premise for the other derivations.
func (d *Derivation) Height() int {
	h := -1
	for _, p := range d.Prem {
		h = max(h, p.Height())
	}
	return h + 1
}

// CutRank is the least r such that each cut formula has a rank below r. It is 0 for a derivation without cuts.
func (d *Derivation) CutRank() int {
	r := 0
	if d.Rule == Cut {
		r = d.Main.Rank() + 1
	}
	for _, p := range d.Prem {
		r = max(r, p.CutRank())
	}
	return r
}

// Size is the number of sequents of d.
func (d *Derivation) Size() int {
	n := 1
	for _, p := range d.Prem {
		n += p.Size()
	}
	return n
}

// Walk visits each step of d, premises first.
func (d *Derivation) Walk(visit func(*Derivation)) {
	for _, p := range d.Prem {
		p.Walk(visit)
	}
	visit(d)
}

// Terms is the set of the terms of the steps for ∃ with the main formula f.
func (d *Derivation) Terms(f *Formula) map[string]bool {
	m := map[string]bool{}
	d.Walk(func(e *Derivation) {
		if e.Rule == ExR && e.Main.Eq(f) {
			m[e.Term.String()] = true
		}
	})
	return m
}
