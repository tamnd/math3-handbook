// Package formula gives the propositional formulas of F2, Chapter 1: the type of formulas, a parser and printers in
// infix and Polish notation, the value of a formula under a truth assignment, and its truth table. Chapters 2, 3, 4
// and 11 import it.
package formula

import (
	"fmt"
	"strings"
	"unicode"
)

// Kind says how a formula is built: by the last rule of its construction.
type Kind int

// The kinds of formulas: a variable, falsum, a negation and the four binary connectives.
const (
	Var Kind = iota
	Bot
	Not
	And
	Or
	Imp
	Iff
)

// A Formula is a node of a formation tree. A variable has a Name; a negation has the part A; a formula with a binary
// connective has the parts A and B.
type Formula struct {
	Kind Kind
	Name string
	A, B *Formula
}

// V is the variable with the given name, Falsum is the symbol ⊥, and Neg, Conj, Disj, Impl and Equiv build ¬φ, (φ ∧ ψ),
// (φ ∨ ψ), (φ → ψ) and (φ ↔ ψ).
func V(name string) *Formula                { return &Formula{Kind: Var, Name: name} }
func Falsum() *Formula                      { return &Formula{Kind: Bot} }
func Neg(a *Formula) *Formula               { return &Formula{Kind: Not, A: a} }
func Conj(a, b *Formula) *Formula           { return &Formula{Kind: And, A: a, B: b} }
func Disj(a, b *Formula) *Formula           { return &Formula{Kind: Or, A: a, B: b} }
func Impl(a, b *Formula) *Formula           { return &Formula{Kind: Imp, A: a, B: b} }
func Equiv(a, b *Formula) *Formula          { return &Formula{Kind: Iff, A: a, B: b} }
func Binary(k Kind, a, b *Formula) *Formula { return &Formula{Kind: k, A: a, B: b} }

var symbol = map[Kind]string{Bot: "⊥", Not: "¬", And: "∧", Or: "∨", Imp: "→", Iff: "↔"}
var binary = map[string]Kind{"∧": And, "∨": Or, "→": Imp, "↔": Iff}

// IsBinary reports whether k is one of the four binary connectives.
func (k Kind) IsBinary() bool { return k >= And }

// String writes the formula in the official form of Definition def:plf-formula, with all parentheses and a space on
// each side of a binary connective.
func (f *Formula) String() string {
	switch f.Kind {
	case Var:
		return f.Name
	case Bot:
		return "⊥"
	case Not:
		return "¬" + f.A.String()
	}
	return "(" + f.A.String() + " " + symbol[f.Kind] + " " + f.B.String() + ")"
}

// Polish writes the formula in Polish notation: each connective before its parts, and no parentheses.
func (f *Formula) Polish() string {
	switch f.Kind {
	case Var:
		return f.Name
	case Bot:
		return "⊥"
	case Not:
		return "¬" + f.A.Polish()
	}
	return symbol[f.Kind] + f.A.Polish() + f.B.Polish()
}

// Equal reports whether two formulas are the same formula.
func Equal(f, g *Formula) bool {
	if f.Kind != g.Kind || f.Name != g.Name {
		return false
	}
	switch f.Kind {
	case Var, Bot:
		return true
	case Not:
		return Equal(f.A, g.A)
	}
	return Equal(f.A, g.A) && Equal(f.B, g.B)
}

// Tokens cuts a string into symbols: a variable is a lower-case letter followed by digits, as p, q or p12, and each
// other symbol is one of ⊥ ¬ ∧ ∨ → ↔ ( ). Spaces are skipped.
func Tokens(s string) ([]string, error) {
	var out []string
	rs := []rune(s)
	for i := 0; i < len(rs); {
		r := rs[i]
		switch {
		case unicode.IsSpace(r):
			i++
		case r >= 'a' && r <= 'z':
			j := i + 1
			for j < len(rs) && unicode.IsDigit(rs[j]) {
				j++
			}
			out = append(out, string(rs[i:j]))
			i = j
		case strings.ContainsRune("⊥¬∧∨→↔()", r):
			out = append(out, string(r))
			i++
		default:
			return nil, fmt.Errorf("formula: the symbol %q is not in the alphabet", r)
		}
	}
	return out, nil
}

func isVar(t string) bool { return t[0] >= 'a' && t[0] <= 'z' }

type parser struct {
	toks []string
	pos  int
}

func (p *parser) next() (string, bool) {
	if p.pos == len(p.toks) {
		return "", false
	}
	p.pos++
	return p.toks[p.pos-1], true
}

// formula reads one formula from the tokens. The first symbol decides the rule, as in the proof of unique
// readability: a variable or ⊥ is a whole formula, ¬ is followed by one formula, and ( by a formula, a binary
// connective, a formula and ).
func (p *parser) formula() (*Formula, error) {
	// region parse
	t, ok := p.next()
	if !ok {
		return nil, fmt.Errorf("formula: the string ends inside a formula")
	}
	switch {
	case isVar(t):
		return V(t), nil
	case t == "⊥":
		return Falsum(), nil
	case t == "¬":
		a, err := p.formula()
		if err != nil {
			return nil, err
		}
		return Neg(a), nil
	case t == "(":
		a, err := p.formula()
		if err != nil {
			return nil, err
		}
		c, _ := p.next()
		k, ok := binary[c]
		if !ok {
			return nil, fmt.Errorf("formula: a binary connective is missing at symbol %d", p.pos)
		}
		b, err := p.formula()
		if err != nil {
			return nil, err
		}
		if r, _ := p.next(); r != ")" {
			return nil, fmt.Errorf("formula: ) is missing at symbol %d", p.pos)
		}
		return Binary(k, a, b), nil
	}
	return nil, fmt.Errorf("formula: no formula starts with %q", t)
	// endregion
}

// polish reads one formula in Polish notation.
func (p *parser) polish() (*Formula, error) {
	t, ok := p.next()
	if !ok {
		return nil, fmt.Errorf("formula: the string ends inside a formula")
	}
	switch {
	case isVar(t):
		return V(t), nil
	case t == "⊥":
		return Falsum(), nil
	case t == "¬":
		a, err := p.polish()
		if err != nil {
			return nil, err
		}
		return Neg(a), nil
	}
	k, ok := binary[t]
	if !ok {
		return nil, fmt.Errorf("formula: no formula in Polish notation starts with %q", t)
	}
	a, err := p.polish()
	if err != nil {
		return nil, err
	}
	b, err := p.polish()
	if err != nil {
		return nil, err
	}
	return Binary(k, a, b), nil
}

func parseWith(s string, read func(*parser) (*Formula, error)) (*Formula, error) {
	toks, err := Tokens(s)
	if err != nil {
		return nil, err
	}
	p := &parser{toks: toks}
	f, err := read(p)
	if err != nil {
		return nil, err
	}
	if p.pos != len(toks) {
		return nil, fmt.Errorf("formula: symbols are left after the formula, from symbol %d", p.pos+1)
	}
	return f, nil
}

// ParseStrict reads a formula in the official form, with all parentheses.
func ParseStrict(s string) (*Formula, error) { return parseWith(s, (*parser).formula) }

// Parse reads a formula in the official form, and also accepts it with the outer parentheses left out, as the book
// writes p ∧ q for (p ∧ q).
func Parse(s string) (*Formula, error) {
	f, err := ParseStrict(s)
	if err == nil {
		return f, nil
	}
	if g, err2 := ParseStrict("(" + s + ")"); err2 == nil {
		return g, nil
	}
	return nil, err
}

// ParsePolish reads a formula in Polish notation.
func ParsePolish(s string) (*Formula, error) { return parseWith(s, (*parser).polish) }

// MustParse is Parse for formulas in programs and tests; it panics on a string that is not a formula.
func MustParse(s string) *Formula {
	f, err := Parse(s)
	if err != nil {
		panic(err)
	}
	return f
}
