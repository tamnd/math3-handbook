package omegaproofs

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F13/cutelim"
	"github.com/tamnd/math3-handbook/examples/F13/ordinals"
)

// RuleKind is a rule of the infinite calculus.
type RuleKind int

// The rules. Rep is the rule that repeats its premise.
const (
	AxR RuleKind = iota
	AndR
	OrR
	AllR
	ExR
	CutR
	RepR
)

// A Rule is a rule with its main formula or cut formula, and with the number of a step for ∨ or ∃.
type Rule struct {
	Kind RuleKind
	Main *Formula
	K    int
}

// Premises is the number of premises of the rule, or -1 for the ω-rule, which has one for each number.
func (r Rule) Premises() int { return [...]int{0, 2, 1, -1, 1, 2, 1}[r.Kind] }

func (r Rule) String() string {
	s := [...]string{"axiom", "and", "or", "omega", "exists", "cut", "repeat"}[r.Kind]
	if r.Kind == OrR || r.Kind == ExR {
		s += fmt.Sprintf(" %d", r.K)
	}
	if r.Main != nil {
		s += ": " + r.Main.String()
	}
	return s
}

var opRule = map[cutelim.Op]RuleKind{cutelim.And: AndR, cutelim.Or: OrR, cutelim.All: AllR, cutelim.Ex: ExR}

// region rule

// Rule is the last rule of the derivation with the name h.
func (h *Name) Rule() Rule {
	switch h.Kind {
	case Inv:
		r := h.Sub[0].Rule()
		if r.uses(h.F) {
			return Rule{Kind: RepR}
		}
		return r
	case Red:
		if IsAxiom(h.end) {
			return Rule{Kind: AxR}
		}
		switch r := h.Sub[1].Rule(); {
		case r.uses(cutelim.Not(h.F)):
			return Rule{Kind: CutR, Main: minor(h.F, r.K)}
		case r.Kind == AxR:
			return h.Sub[0].Rule()
		default:
			return r
		}
	case Elim:
		r := h.Sub[0].Rule()
		if r.Kind == CutR {
			return Rule{Kind: RepR}
		}
		return r
	}
	return h.ownRule()
}

// Part is the name of the premise number n of h.
func (h *Name) Part(n int) *Name {
	switch h.Kind {
	case Inv:
		if r := h.Sub[0].Rule(); r.uses(h.F) {
			n = h.K
		}
		return Invert(h.F, h.K, h.Sub[0].Part(n))
	case Red:
		c, h0, h1 := h.F, h.Sub[0], h.Sub[1]
		switch r := h1.Rule(); {
		case r.uses(cutelim.Not(c)) && n == 0:
			return Invert(c, r.K, h0)
		case r.uses(cutelim.Not(c)):
			return Reduce(c, h0, h1.Part(0))
		case r.Kind == AxR:
			return h0.Part(n)
		default:
			return Reduce(c, h0, h1.Part(n))
		}
	case Elim:
		g := h.Sub[0]
		if r := g.Rule(); r.Kind == CutR {
			return Reduce(r.Main, Eliminate(g.Part(0)), Eliminate(g.Part(1)))
		}
		return Eliminate(g.Part(n))
	}
	return h.ownPart(n)
}

// uses says whether r is a logical rule with the main formula f.
func (r Rule) uses(f *Formula) bool { return r.Kind != CutR && r.Main != nil && r.Main.Eq(f) }

// endregion

// ownRule is the last rule of a name whose first sign is no operation.
func (h *Name) ownRule() Rule {
	switch h.Kind {
	case Fin:
		return h.finRule()
	case True, Ident:
		if IsAxiom(h.end) {
			return Rule{Kind: AxR}
		}
		r := Rule{Kind: opRule[h.F.Op], Main: h.F}
		if h.F.Op == cutelim.Or && !Test(h.F.A) {
			r.K = 1
		}
		if h.F.Op == cutelim.Ex {
			r.K, _ = Witness(h.F)
		}
		return r
	case CutN:
		return Rule{Kind: CutR, Main: h.F}
	}
	return Rule{Kind: opRule[h.F.Op], Main: h.F, K: h.K}
}

func (h *Name) finRule() Rule {
	d := h.D
	if d.Rule == cutelim.Ax {
		return Rule{Kind: AxR}
	}
	r := Rule{Kind: CutR, Main: Value(d.Main, h.Sigma)}
	if d.Rule != cutelim.Cut {
		r.Kind = opRule[d.Main.Op]
	}
	switch d.Rule {
	case cutelim.OrR:
		if !d.Side.Eq(d.Main.A) {
			r.K = 1
		}
	case cutelim.ExR:
		r.K, _ = Eval(shorten(d.Term, h.Sigma))
	}
	return r
}

// ownPart is the part number n of a name whose first sign is no operation.
func (h *Name) ownPart(n int) *Name {
	switch h.Kind {
	case Fin:
		if h.D.Rule != cutelim.AllR {
			return Finite(h.D.Prem[n], h.Sigma)
		}
		s := map[string]int{h.D.Var: n}
		for x, v := range h.Sigma {
			if x != h.D.Var {
				s[x] = v
			}
		}
		return Finite(h.D.Prem[0], s)
	case True:
		if r := h.ownRule(); r.Kind == OrR || r.Kind == ExR {
			n = r.K
		}
		return Truth(minor(h.F, n))
	case Ident: // the main formula is a conjunction or a formula ∀x B
		g, b := cutelim.Not(h.F), minor(h.F, n)
		if h.F.Op == cutelim.All {
			return Exists(g, n, Identity(b))
		}
		return Or(g, n, Identity(b))
	case Comb:
		return Tooth(h.F, n)
	case Close:
		return Closure(at(h.F, n), h.K-1)
	}
	return h.Sub[n]
}

// Local checks the step from the parts of h to h: the last sequent has what the rule asks for, the premise number n
// has at most one more formula, its ordinal is smaller, and its cut rank is not larger.
func (h *Name) Local(n int) error {
	r, more := h.Rule(), []*Formula(nil)
	switch r.Kind {
	case AxR:
		if !IsAxiom(h.end) {
			return fmt.Errorf("no axiom: %s", h.end)
		}
		return nil
	case CutR:
		if r.Main.Rank() >= h.rank {
			return fmt.Errorf("a cut on %s, but the cut rank is %d", r.Main, h.rank)
		}
		more = append(more, []*Formula{r.Main, cutelim.Not(r.Main)}[n])
	case RepR:
	default:
		if !h.end.Has(r.Main) || r.Kind != opRule[r.Main.Op] {
			return fmt.Errorf("the rule %s does not fit %s", r, h.end)
		}
		if r.Kind == OrR || r.Kind == ExR {
			more = append(more, minor(r.Main, r.K))
		} else {
			more = append(more, minor(r.Main, n))
		}
	}
	p := h.Part(n)
	switch {
	case !p.end.Sub(h.end.Plus(more...)):
		return fmt.Errorf("the premise %s does not fit %s, rule %s", p.end, h.end, r)
	case !ordinals.IsCode(p.ord) || !ordinals.Less(p.ord, h.ord):
		return fmt.Errorf("the ordinal %s of a premise is not below %s", p.ord, h.ord)
	case p.rank > h.rank:
		return fmt.Errorf("the cut rank %d of a premise is above %d", p.rank, h.rank)
	}
	return nil
}
