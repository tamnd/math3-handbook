// Package cutelim holds the one-sided sequent calculus of F13, Chapter 2: formulas in negation normal form, finite
// sets of them, derivations as trees, a checker, the operations of Lemma lem:focl-inversion, and the elimination of
// cuts by Algorithm alg:focl-eliminate.
package cutelim

import (
	"fmt"
	"slices"
	"strings"
)

// A Term is a free variable, a bound variable or a function symbol with its arguments. A constant is a function
// symbol with no arguments. A bound variable is the number of quantifiers between it and its own quantifier, so two
// formulas that differ only in the names of bound variables are the same value.
type Term struct {
	Kind Kind
	Name string // the free variable or the function symbol
	Idx  int    // the bound variable
	Args []Term
}

// Kind says what a term is.
type Kind int

// The three kinds of terms.
const (
	Free Kind = iota
	Bound
	App
)

// V is the free variable x. A variable and a constant must not have the same name.
func V(x string) Term { return Term{Kind: Free, Name: x} }

// F is the term f(args), or the constant f.
func F(f string, args ...Term) Term { return Term{Kind: App, Name: f, Args: args} }

// Op is the outermost sign of a formula.
type Op int

// The signs of a formula in negation normal form.
const (
	Lit Op = iota
	Top
	Bot
	And
	Or
	All
	Ex
)

// A Formula is in negation normal form. A literal is an atom Rel(Args), or its negation when Neg is true; equality is
// the relation "=". And and Or have the parts A and B, All and Ex the body A.
type Formula struct {
	Op   Op
	Neg  bool
	Rel  string
	Args []Term
	A, B *Formula
	key  string
}

// P is the atom r(args) and N is its negation.
func P(r string, args ...Term) *Formula { return mk(Formula{Op: Lit, Rel: r, Args: args}) }

// N is the negated atom.
func N(r string, args ...Term) *Formula { return mk(Formula{Op: Lit, Neg: true, Rel: r, Args: args}) }

// Conj and Disj join two formulas.
func Conj(a, b *Formula) *Formula { return mk(Formula{Op: And, A: a, B: b}) }

// Disj is the disjunction.
func Disj(a, b *Formula) *Formula { return mk(Formula{Op: Or, A: a, B: b}) }

// Forall binds the free variable x of a.
func Forall(x string, a *Formula) *Formula { return mk(Formula{Op: All, A: bind(a, x, 0)}) }

// Exists binds the free variable x of a.
func Exists(x string, a *Formula) *Formula { return mk(Formula{Op: Ex, A: bind(a, x, 0)}) }

// True and False are the signs for truth and falsity.
var True, False = mk(Formula{Op: Top}), mk(Formula{Op: Bot})

func mk(f Formula) *Formula {
	f.key = f.write(0)
	return &f
}

// mapTerms applies g to each term of the formula; g gets the number of quantifiers above the term.
func (f *Formula) mapTerms(depth int, g func(Term, int) Term) *Formula {
	switch f.Op {
	case Lit:
		args := make([]Term, len(f.Args))
		for i, t := range f.Args {
			args[i] = g(t, depth)
		}
		return mk(Formula{Op: Lit, Neg: f.Neg, Rel: f.Rel, Args: args})
	case And, Or:
		return mk(Formula{Op: f.Op, A: f.A.mapTerms(depth, g), B: f.B.mapTerms(depth, g)})
	case All, Ex:
		return mk(Formula{Op: f.Op, A: f.A.mapTerms(depth+1, g)})
	}
	return f
}

func (t Term) replace(g func(Term) (Term, bool)) Term {
	if u, ok := g(t); ok {
		return u
	}
	if len(t.Args) == 0 {
		return t
	}
	args := make([]Term, len(t.Args))
	for i, a := range t.Args {
		args[i] = a.replace(g)
	}
	return Term{Kind: t.Kind, Name: t.Name, Args: args}
}

func bind(f *Formula, x string, depth int) *Formula {
	return f.mapTerms(depth, func(t Term, d int) Term {
		return t.replace(func(s Term) (Term, bool) {
			if s.Kind == Free && s.Name == x {
				return Term{Kind: Bound, Idx: d}, true
			}
			return s, false
		})
	})
}

// Inst is the body of the quantified formula f with t for its variable.
func (f *Formula) Inst(t Term) *Formula {
	return f.A.mapTerms(0, func(u Term, d int) Term {
		return u.replace(func(s Term) (Term, bool) {
			if s.Kind == Bound && s.Idx == d {
				return t, true
			}
			return s, false
		})
	})
}

// A Subst gives terms to some free variables.
type Subst map[string]Term

func (s Subst) term(t Term) Term {
	return t.replace(func(u Term) (Term, bool) {
		if u.Kind == Free {
			if v, ok := s[u.Name]; ok {
				return v, true
			}
		}
		return u, false
	})
}

func (s Subst) formula(f *Formula) *Formula {
	if len(s) == 0 {
		return f
	}
	return f.mapTerms(0, func(t Term, _ int) Term { return s.term(t) })
}

// region neg

// Not is the negation of f as an operation: it changes the literals and exchanges the dual signs.
func Not(f *Formula) *Formula {
	switch f.Op {
	case Lit:
		return mk(Formula{Op: Lit, Neg: !f.Neg, Rel: f.Rel, Args: f.Args})
	case Top:
		return False
	case Bot:
		return True
	case And:
		return Disj(Not(f.A), Not(f.B))
	case Or:
		return Conj(Not(f.A), Not(f.B))
	case All:
		return mk(Formula{Op: Ex, A: Not(f.A)})
	default:
		return mk(Formula{Op: All, A: Not(f.A)})
	}
}

// Rank is 0 for a literal, and one more than the largest rank of a part for the other formulas.
func (f *Formula) Rank() int {
	switch f.Op {
	case And, Or:
		return max(f.A.Rank(), f.B.Rank()) + 1
	case All, Ex:
		return f.A.Rank() + 1
	}
	return 0
}

// endregion

// QF says whether f has no quantifier.
func (f *Formula) QF() bool {
	switch f.Op {
	case And, Or:
		return f.A.QF() && f.B.QF()
	case All, Ex:
		return false
	}
	return true
}

func (t Term) write(depth int) string {
	s := t.Name
	if t.Kind == Bound {
		s = bvar(depth - 1 - t.Idx)
	}
	if len(t.Args) == 0 {
		return s
	}
	args := make([]string, len(t.Args))
	for i, a := range t.Args {
		args[i] = a.write(depth)
	}
	return s + "(" + strings.Join(args, ",") + ")"
}

func (t Term) String() string { return t.write(0) }

// bvar is the name of the bound variable of the quantifier that has d quantifiers above it. A name with a dot is
// never the name of a free variable.
func bvar(d int) string { return fmt.Sprintf("x.%d", d) }

func (f *Formula) write(depth int) string {
	switch f.Op {
	case Lit:
		args := make([]string, len(f.Args))
		for i, a := range f.Args {
			args[i] = a.write(depth)
		}
		if f.Rel == "=" {
			return args[0] + map[bool]string{false: "=", true: "≠"}[f.Neg] + args[1]
		}
		s := f.Rel
		if len(args) > 0 {
			s += "(" + strings.Join(args, ",") + ")"
		}
		if f.Neg {
			s = "¬" + s
		}
		return s
	case Top:
		return "⊤"
	case Bot:
		return "⊥"
	case And:
		return "(" + f.A.write(depth) + " ∧ " + f.B.write(depth) + ")"
	case Or:
		return "(" + f.A.write(depth) + " ∨ " + f.B.write(depth) + ")"
	case All:
		return "∀" + bvar(depth) + " " + f.A.write(depth+1)
	default:
		return "∃" + bvar(depth) + " " + f.A.write(depth+1)
	}
}

func (f *Formula) String() string { return f.key }

// Eq says whether f and g are the same formula up to the names of bound variables.
func (f *Formula) Eq(g *Formula) bool { return f.key == g.key }

func (t Term) free(add func(string)) {
	if t.Kind == Free {
		add(t.Name)
	}
	for _, a := range t.Args {
		a.free(add)
	}
}

func (f *Formula) free(add func(string)) {
	for _, t := range f.Args {
		t.free(add)
	}
	if f.A != nil {
		f.A.free(add)
	}
	if f.B != nil {
		f.B.free(add)
	}
}

// A Sequent is a finite set of formulas, kept without copies and in the order of the written forms.
type Sequent []*Formula

// Seq is the set of the given formulas.
func Seq(fs ...*Formula) Sequent {
	s := slices.Clone(fs)
	slices.SortFunc(s, func(a, b *Formula) int { return strings.Compare(a.key, b.key) })
	return slices.CompactFunc(s, func(a, b *Formula) bool { return a.key == b.key })
}

// Has says whether f is in s.
func (s Sequent) Has(f *Formula) bool {
	_, ok := slices.BinarySearchFunc(s, f, func(a, b *Formula) int { return strings.Compare(a.key, b.key) })
	return ok
}

// Plus is s with the formulas fs added; Minus is s without f.
func (s Sequent) Plus(fs ...*Formula) Sequent { return Seq(append(slices.Clone(s), fs...)...) }

// Minus is s without f.
func (s Sequent) Minus(f *Formula) Sequent {
	return slices.DeleteFunc(slices.Clone(s), func(g *Formula) bool { return g.key == f.key })
}

// Sub says whether each formula of s is in u.
func (s Sequent) Sub(u Sequent) bool {
	return !slices.ContainsFunc(s, func(f *Formula) bool { return !u.Has(f) })
}

// Same says whether s and u are the same set.
func (s Sequent) Same(u Sequent) bool { return len(s) == len(u) && s.Sub(u) }

// Free is the set of the free variables of s.
func (s Sequent) Free() map[string]bool {
	m := map[string]bool{}
	for _, f := range s {
		f.free(func(x string) { m[x] = true })
	}
	return m
}

func (s Sequent) String() string {
	parts := make([]string, len(s))
	for i, f := range s {
		parts[i] = f.key
	}
	return strings.Join(parts, ", ")
}
