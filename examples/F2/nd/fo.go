package nd

import (
	"fmt"
	"slices"
	"strconv"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F2/fol"
)

// An FODerivation is a derivation of first-order logic (F2, Chapter 6): a node with the rule of its last step, its
// labels, its conclusion, a formula of the package fol, and the derivations of its premises.
type FODerivation struct {
	Rule   string
	Labels []int
	Concl  *fol.Formula
	Sub    []*FODerivation
}

// The rules of first-order derivations: the rules of Chapter 3 and the six rules for ∀, ∃ and =.
var foArity = map[string][2]int{
	"allI": {1, 0}, "allE": {1, 0}, "exI": {1, 0}, "exE": {2, 1}, "eqI": {0, 0}, "eqE": {2, 0},
}

func init() {
	for r, a := range arity {
		foArity[r] = a
	}
}

// ParseFO reads a first-order derivation in the text format of Parse, with formulas of the language lang, as
//
//	(allI {∀x P(x)} (andE1 {P(x)} (allE {P(x) ∧ Q(x)} (hyp 0 {∀x (P(x) ∧ Q(x))}))))
func ParseFO(lang *fol.Language, s string) (*FODerivation, error) {
	r, err := parseRaw(s, foArity)
	if err != nil {
		return nil, err
	}
	var conv func(r *raw) (*FODerivation, error)
	conv = func(r *raw) (*FODerivation, error) {
		f, err := lang.Parse(r.concl)
		if err != nil {
			return nil, err
		}
		d := &FODerivation{Rule: r.rule, Labels: r.labels, Concl: f}
		for _, x := range r.sub {
			s, err := conv(x)
			if err != nil {
				return nil, err
			}
			d.Sub = append(d.Sub, s)
		}
		return d, nil
	}
	return conv(r)
}

// String writes the derivation in the text format that ParseFO reads.
func (d *FODerivation) String() string {
	var b strings.Builder
	b.WriteString("(" + d.Rule)
	for _, l := range d.Labels {
		b.WriteString(" " + strconv.Itoa(l))
	}
	b.WriteString(" {" + d.Concl.String() + "}")
	for _, s := range d.Sub {
		b.WriteString(" " + s.String())
	}
	return b.String() + ")"
}

// Size is the number of nodes of the derivation tree.
func (d *FODerivation) Size() int {
	n := 1
	for _, s := range d.Sub {
		n += s.Size()
	}
	return n
}

// NormFO reads ¬φ as φ → ⊥ and φ ↔ ψ as (φ → ψ) ∧ (ψ → φ) everywhere in a first-order formula, as Norm does.
func NormFO(f *fol.Formula) *fol.Formula {
	switch {
	case f.Kind == fol.Atom || f.Kind == fol.Eq || f.Kind == fol.Bot:
		return f
	case f.Kind == fol.Not:
		return fol.Impl(NormFO(f.A), fol.Falsum())
	case f.Kind == fol.Iff:
		a, b := NormFO(f.A), NormFO(f.B)
		return fol.Conj(fol.Impl(a, b), fol.Impl(b, a))
	case f.Kind.IsQuantifier():
		return &fol.Formula{Kind: f.Kind, Var: f.Var, A: NormFO(f.A)}
	}
	return fol.Binary(f.Kind, NormFO(f.A), NormFO(f.B))
}

// SameFO reports whether two first-order formulas are equal after NormFO.
func SameFO(f, g *fol.Formula) bool { return fol.Equal(NormFO(f), NormFO(g)) }

// matchTerm walks u and v together. Where u has the variable x, v must have the term *t; the first such place sets
// *t.
func matchTerm(u, v *fol.Term, x string, t **fol.Term) bool {
	if u.IsVar() && u.Var == x {
		if *t == nil {
			*t = v
			return true
		}
		return fol.EqualTerms(*t, v)
	}
	if u.Var != v.Var || u.Fun != v.Fun || len(u.Args) != len(v.Args) {
		return false
	}
	for i := range u.Args {
		if !matchTerm(u.Args[i], v.Args[i], x, t) {
			return false
		}
	}
	return true
}

// match walks the formulas f and g together, as matchTerm does for terms. Below a quantifier on x the occurrences
// of x are bound, and there the two formulas must be equal.
func match(f, g *fol.Formula, x string, t **fol.Term) bool {
	if f.Kind != g.Kind || f.Rel != g.Rel || f.Var != g.Var || len(f.Args) != len(g.Args) {
		return false
	}
	if f.Kind.IsQuantifier() && f.Var == x {
		return fol.Equal(f, g)
	}
	for i := range f.Args {
		if !matchTerm(f.Args[i], g.Args[i], x, t) {
			return false
		}
	}
	if f.A != nil && !match(f.A, g.A, x, t) {
		return false
	}
	return f.B == nil || match(f.B, g.B, x, t)
}

// Instance finds a term t that is substitutable for x in phi and has phi[t/x] = psi. When x is not free in phi, the
// term is x itself. The rules allE and exI use it to find the term of their step.
func Instance(phi *fol.Formula, x string, psi *fol.Formula) (*fol.Term, bool) {
	var t *fol.Term
	if !match(phi, psi, x, &t) {
		return nil, false
	}
	if t == nil {
		t = fol.V(x)
	}
	return t, fol.Substitutable(phi, x, t)
}

// rewTerm reports whether the term b comes from a when some occurrences of t are replaced by u. When free is false,
// no occurrence may be replaced, since a quantifier above binds a variable of t or u.
func rewTerm(a, b, t, u *fol.Term, free bool) bool {
	if fol.EqualTerms(a, b) || free && fol.EqualTerms(a, t) && fol.EqualTerms(b, u) {
		return true
	}
	if a.IsVar() || b.IsVar() || a.Fun != b.Fun || len(a.Args) != len(b.Args) {
		return false
	}
	for i := range a.Args {
		if !rewTerm(a.Args[i], b.Args[i], t, u, free) {
			return false
		}
	}
	return true
}

// Rewrites reports whether g is φ[u/x] for a formula φ with f = φ[t/x], where t and u are substitutable for x in φ:
// g comes from f when some occurrences of t, none in the scope of a quantifier on a variable of t or u, are
// replaced by u. The rule eqE uses it.
func Rewrites(f, g *fol.Formula, t, u *fol.Term) bool {
	vars := append(t.Vars(), u.Vars()...)
	var walk func(f, g *fol.Formula, free bool) bool
	walk = func(f, g *fol.Formula, free bool) bool {
		if f.Kind != g.Kind || f.Rel != g.Rel || f.Var != g.Var || len(f.Args) != len(g.Args) {
			return false
		}
		for i := range f.Args {
			if !rewTerm(f.Args[i], g.Args[i], t, u, free) {
				return false
			}
		}
		if f.Kind.IsQuantifier() && slices.Contains(vars, f.Var) {
			free = false
		}
		if f.A != nil && !walk(f.A, g.A, free) {
			return false
		}
		return f.B == nil || walk(f.B, g.B, free)
	}
	return walk(f, g, true)
}

// DerivesFO checks that d is a first-order derivation of phi whose open assumptions all lie in gamma, that is, that
// d shows gamma ⊢ phi (Definition def:fnd-derivable).
func DerivesFO(d *FODerivation, gamma []*fol.Formula, phi *fol.Formula) error {
	open, err := CheckFO(d)
	if err != nil {
		return err
	}
	if !SameFO(d.Concl, phi) {
		return fmt.Errorf("nd: the derivation ends with %s, not %s", d.Concl, phi)
	}
	for _, a := range open {
		if !slices.ContainsFunc(gamma, func(g *fol.Formula) bool { return SameFO(a, g) }) {
			return fmt.Errorf("nd: the open assumption %s is not in the list", a)
		}
	}
	return nil
}
