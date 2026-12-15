// Package fol gives the first-order languages and structures of F2, Chapter 5: terms and formulas, a parser and a
// printer, the free variables of a formula, satisfaction in a finite structure (Algorithm alg:fol-eval) and
// substitution with renaming (Algorithm alg:fol-substitute). Chapters 6, 9 and 11 import it.
package fol

import (
	"slices"
	"strings"
	"unicode"
)

// A Language gives the arity of each symbol. A function symbol of arity 0 is a constant symbol. The equality symbol
// is not in the language: it is a logical symbol, as in Definition def:fol-language.
type Language struct {
	Funcs map[string]int
	Rels  map[string]int
}

// A Term is a variable, when Var is not empty, or a function symbol Fun applied to the terms Args. A constant symbol
// is a function symbol with no arguments.
type Term struct {
	Var  string
	Fun  string
	Args []*Term
}

// V is the variable x, and F applies the function symbol f to the terms args; F(c) is the constant symbol c.
func V(x string) *Term                  { return &Term{Var: x} }
func F(f string, args ...*Term) *Term   { return &Term{Fun: f, Args: args} }
func (t *Term) IsVar() bool             { return t.Var != "" }
func infix(name string, arity int) bool { return arity == 2 && !startsWord(name) }
func startsWord(name string) bool {
	r := []rune(name)[0]
	return unicode.IsLetter(r) || unicode.IsDigit(r)
}
func (t *Term) infix() bool { return !t.IsVar() && infix(t.Fun, len(t.Args)) }
func paren(s string, wrap bool) string {
	if wrap {
		return "(" + s + ")"
	}
	return s
}

// String writes the term with the function symbols before their arguments, as f(x, c), except that a binary symbol
// that is not a word, as + or ·, stands between its arguments, with parentheses around an argument of the same kind.
func (t *Term) String() string {
	switch {
	case t.IsVar():
		return t.Var
	case len(t.Args) == 0:
		return t.Fun
	case t.infix():
		return paren(t.Args[0].String(), t.Args[0].infix()) + " " + t.Fun + " " + paren(t.Args[1].String(), t.Args[1].infix())
	}
	parts := make([]string, len(t.Args))
	for i, a := range t.Args {
		parts[i] = a.String()
	}
	return t.Fun + "(" + strings.Join(parts, ", ") + ")"
}

// Vars lists the variables of the term, each once, in the order of their first occurrence.
func (t *Term) Vars() []string {
	var out []string
	t.addVars(&out)
	return out
}

func (t *Term) addVars(out *[]string) {
	if t.IsVar() {
		if !slices.Contains(*out, t.Var) {
			*out = append(*out, t.Var)
		}
		return
	}
	for _, a := range t.Args {
		a.addVars(out)
	}
}

// Kind says how a formula is built: by the last rule of its construction.
type Kind int

// The kinds of formulas: an atomic formula R(t1, ..., tn), an equation t1 = t2, falsum, the five connectives and the
// two quantifiers.
const (
	Atom Kind = iota
	Eq
	Bot
	Not
	And
	Or
	Imp
	Iff
	All
	Ex
)

// A Formula is a node of the tree of a formula. An atomic formula has the relation symbol Rel and the terms Args, an
// equation has two terms in Args, a negation has the part A, a binary connective has the parts A and B, and a
// quantifier has the variable Var and the part A.
type Formula struct {
	Kind Kind
	Rel  string
	Args []*Term
	Var  string
	A, B *Formula
}

// R is the atomic formula R(args), Equals the equation t = u, Falsum the symbol ⊥, and the other functions build
// ¬φ, (φ ∧ ψ), (φ ∨ ψ), (φ → ψ), (φ ↔ ψ), ∀x φ and ∃x φ.
func R(rel string, args ...*Term) *Formula  { return &Formula{Kind: Atom, Rel: rel, Args: args} }
func Equals(t, u *Term) *Formula            { return &Formula{Kind: Eq, Args: []*Term{t, u}} }
func Falsum() *Formula                      { return &Formula{Kind: Bot} }
func Neg(a *Formula) *Formula               { return &Formula{Kind: Not, A: a} }
func Conj(a, b *Formula) *Formula           { return &Formula{Kind: And, A: a, B: b} }
func Disj(a, b *Formula) *Formula           { return &Formula{Kind: Or, A: a, B: b} }
func Impl(a, b *Formula) *Formula           { return &Formula{Kind: Imp, A: a, B: b} }
func Equiv(a, b *Formula) *Formula          { return &Formula{Kind: Iff, A: a, B: b} }
func Forall(x string, a *Formula) *Formula  { return &Formula{Kind: All, Var: x, A: a} }
func Exists(x string, a *Formula) *Formula  { return &Formula{Kind: Ex, Var: x, A: a} }
func Binary(k Kind, a, b *Formula) *Formula { return &Formula{Kind: k, A: a, B: b} }

var symbol = map[Kind]string{And: "∧", Or: "∨", Imp: "→", Iff: "↔", All: "∀", Ex: "∃"}
var binary = map[string]Kind{"∧": And, "∨": Or, "→": Imp, "↔": Iff}

// IsBinary reports whether k is one of the four binary connectives, and IsQuantifier whether it is ∀ or ∃.
func (k Kind) IsBinary() bool     { return k >= And && k <= Iff }
func (k Kind) IsQuantifier() bool { return k == All || k == Ex }

// infixAtom reports whether the formula is an equation or an atomic formula written between its two terms, as x < y.
func (f *Formula) infixAtom() bool {
	return f.Kind == Eq || f.Kind == Atom && infix(f.Rel, len(f.Args))
}

// String writes the formula with all parentheses of the binary connectives, as in Definition def:fol-formula. An
// atomic formula in infix form, as x < y, gets parentheses after ¬ and after a quantifier, so that ∀x ∃y (x < y) is
// written as the book writes it.
func (f *Formula) String() string {
	switch f.Kind {
	case Atom:
		if f.infixAtom() {
			return f.Args[0].String() + " " + f.Rel + " " + f.Args[1].String()
		}
		if len(f.Args) == 0 {
			return f.Rel
		}
		parts := make([]string, len(f.Args))
		for i, a := range f.Args {
			parts[i] = a.String()
		}
		return f.Rel + "(" + strings.Join(parts, ", ") + ")"
	case Eq:
		return f.Args[0].String() + " = " + f.Args[1].String()
	case Bot:
		return "⊥"
	case Not:
		return "¬" + paren(f.A.String(), f.A.infixAtom())
	case All, Ex:
		return symbol[f.Kind] + f.Var + " " + paren(f.A.String(), f.A.infixAtom())
	}
	return "(" + f.A.String() + " " + symbol[f.Kind] + " " + f.B.String() + ")"
}

// EqualTerms and Equal report whether two terms, or two formulas, are the same.
func EqualTerms(t, u *Term) bool {
	if t.Var != u.Var || t.Fun != u.Fun || len(t.Args) != len(u.Args) {
		return false
	}
	for i := range t.Args {
		if !EqualTerms(t.Args[i], u.Args[i]) {
			return false
		}
	}
	return true
}

func Equal(f, g *Formula) bool {
	if f.Kind != g.Kind || f.Rel != g.Rel || f.Var != g.Var || len(f.Args) != len(g.Args) {
		return false
	}
	for i := range f.Args {
		if !EqualTerms(f.Args[i], g.Args[i]) {
			return false
		}
	}
	if f.A != nil && !Equal(f.A, g.A) {
		return false
	}
	return f.B == nil || Equal(f.B, g.B)
}

// FreeVars lists the variables that have a free occurrence in the formula (Definition def:fol-free-occurrence), each
// once, in the order of their first free occurrence.
func (f *Formula) FreeVars() []string {
	var out []string
	f.addFree(nil, &out)
	return out
}

func (f *Formula) addFree(bound []string, out *[]string) {
	switch {
	case f.Kind == Atom || f.Kind == Eq:
		for _, t := range f.Args {
			for _, x := range t.Vars() {
				if !slices.Contains(bound, x) && !slices.Contains(*out, x) {
					*out = append(*out, x)
				}
			}
		}
	case f.Kind == Not:
		f.A.addFree(bound, out)
	case f.Kind.IsBinary():
		f.A.addFree(bound, out)
		f.B.addFree(bound, out)
	case f.Kind.IsQuantifier():
		f.A.addFree(append(slices.Clip(bound), f.Var), out)
	}
}

// IsFree reports whether the variable x has a free occurrence in the formula.
func (f *Formula) IsFree(x string) bool { return slices.Contains(f.FreeVars(), x) }

// IsSentence reports whether the formula has no free variables (Definition def:fol-sentence).
func (f *Formula) IsSentence() bool { return len(f.FreeVars()) == 0 }

// Vars lists all variables of the formula, free or bound, with the variables of its quantifiers.
func (f *Formula) Vars() []string {
	var out []string
	var walk func(*Formula)
	walk = func(g *Formula) {
		for _, t := range g.Args {
			t.addVars(&out)
		}
		if g.Kind.IsQuantifier() && !slices.Contains(out, g.Var) {
			out = append(out, g.Var)
		}
		if g.A != nil {
			walk(g.A)
		}
		if g.B != nil {
			walk(g.B)
		}
	}
	walk(f)
	return out
}

// QuantifierDepth is the largest number of quantifiers on a path from the root of the formula to a leaf.
func (f *Formula) QuantifierDepth() int {
	d := 0
	if f.A != nil {
		d = f.A.QuantifierDepth()
	}
	if f.B != nil {
		d = max(d, f.B.QuantifierDepth())
	}
	if f.Kind.IsQuantifier() {
		d++
	}
	return d
}
