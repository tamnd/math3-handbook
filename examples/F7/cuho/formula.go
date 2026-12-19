// Package cuho gives the Curry-Howard correspondence of F7, Chapter 3: the formulas of intuitionistic propositional
// logic as types, proof terms and their types, the translation between proof terms and the derivations of
// examples/F2/nd, the removal of detours, the search for inhabitants, the search for Kripke countermodels and the
// double negation translation.
package cuho

import (
	"fmt"
	"sort"
	"strings"
	"unicode"

	"github.com/tamnd/math3-handbook/examples/F2/formula"
	"github.com/tamnd/math3-handbook/examples/F2/nd"
)

// PKind is the kind of a formula.
type PKind int

// The kinds of formulas: a propositional variable, ⊥, A → B, A ∧ B and A ∨ B. The negation ¬A is A → ⊥.
const (
	Atom PKind = iota
	Bot
	Imp
	And
	Or
)

// A Prop is a formula of propositional logic, read as a type.
type Prop struct {
	Kind PKind
	Name string // of Atom
	A, B *Prop  // of Imp, And and Or
}

// V, Falsum, Im, Cj, Dj and Not build p, ⊥, A → B, A ∧ B, A ∨ B and ¬A = A → ⊥.
func V(name string) *Prop  { return &Prop{Kind: Atom, Name: name} }
func Falsum() *Prop        { return &Prop{Kind: Bot} }
func Im(a, b *Prop) *Prop  { return &Prop{Kind: Imp, A: a, B: b} }
func Cj(a, b *Prop) *Prop  { return &Prop{Kind: And, A: a, B: b} }
func Dj(a, b *Prop) *Prop  { return &Prop{Kind: Or, A: a, B: b} }
func Not(a *Prop) *Prop    { return Im(a, Falsum()) }
func (a *Prop) neg() bool  { return a.Kind == Imp && a.B.Kind == Bot }
func (a *Prop) tight() int { return map[PKind]int{Atom: 4, Bot: 4, Imp: 1, Or: 2, And: 3}[a.Kind] }

// Equal reports whether two formulas are the same tree.
func Equal(a, b *Prop) bool {
	if a.Kind != b.Kind || a.Name != b.Name {
		return false
	}
	if a.Kind == Atom || a.Kind == Bot {
		return true
	}
	return Equal(a.A, b.A) && Equal(a.B, b.B)
}

// String writes a formula with the fewest parentheses: ¬ binds most tightly, then ∧, then ∨, then →, and the three
// binary connectives group to the right. A → ⊥ is written ¬A when A is not ⊥.
func (a *Prop) String() string {
	switch {
	case a.Kind == Atom:
		return a.Name
	case a.Kind == Bot:
		return "⊥"
	case a.neg() && a.A.Kind != Bot:
		return "¬" + wrap(a.A, 4)
	}
	op := map[PKind]string{Imp: " → ", And: " ∧ ", Or: " ∨ "}[a.Kind]
	return wrap(a.A, a.tight()+1) + op + wrap(a.B, a.tight())
}

func wrap(a *Prop, need int) string {
	t := a.tight()
	if a.neg() && a.A.Kind != Bot {
		t = 4
	}
	if t < need {
		return "(" + a.String() + ")"
	}
	return a.String()
}

// ParseProp reads a formula: variables are a lower-case letter and digits, ⊥, ¬, ∧, ∨, → and parentheses, with ->
// for →, ~ for ¬, & for ∧ and | for ∨.
func ParseProp(src string) (*Prop, error) {
	r := strings.NewReplacer("->", "→", "~", "¬", "&", "∧", "|", "∨")
	p := &pparser{s: []rune(r.Replace(src))}
	a, err := p.imp()
	if err != nil {
		return nil, err
	}
	p.space()
	if p.i < len(p.s) {
		return nil, fmt.Errorf("unexpected %q in %q", string(p.s[p.i:]), src)
	}
	return a, nil
}

// MustProp is ParseProp for formulas in programs and tests.
func MustProp(src string) *Prop {
	a, err := ParseProp(src)
	if err != nil {
		panic(err)
	}
	return a
}

type pparser struct {
	s []rune
	i int
}

func (p *pparser) space() {
	for p.i < len(p.s) && unicode.IsSpace(p.s[p.i]) {
		p.i++
	}
}

func (p *pparser) eat(c rune) bool {
	p.space()
	if p.i < len(p.s) && p.s[p.i] == c {
		p.i++
		return true
	}
	return false
}

func (p *pparser) imp() (*Prop, error) {
	a, err := p.or()
	if err != nil || !p.eat('→') {
		return a, err
	}
	b, err := p.imp()
	return Im(a, b), err
}

func (p *pparser) or() (*Prop, error) {
	a, err := p.and()
	if err != nil || !p.eat('∨') {
		return a, err
	}
	b, err := p.or()
	return Dj(a, b), err
}

func (p *pparser) and() (*Prop, error) {
	a, err := p.unary()
	if err != nil || !p.eat('∧') {
		return a, err
	}
	b, err := p.and()
	return Cj(a, b), err
}

func (p *pparser) unary() (*Prop, error) {
	switch {
	case p.eat('¬'):
		a, err := p.unary()
		if err != nil {
			return nil, err
		}
		return Not(a), nil
	case p.eat('⊥'):
		return Falsum(), nil
	case p.eat('('):
		a, err := p.imp()
		if err != nil {
			return nil, err
		}
		if !p.eat(')') {
			return nil, fmt.Errorf("missing ) at %d", p.i)
		}
		return a, nil
	}
	p.space()
	j := p.i
	if j < len(p.s) && p.s[j] >= 'a' && p.s[j] <= 'z' {
		j++
		for j < len(p.s) && unicode.IsDigit(p.s[j]) {
			j++
		}
		name := string(p.s[p.i:j])
		p.i = j
		return V(name), nil
	}
	return nil, fmt.Errorf("expected a formula at %d", p.i)
}

// Subformulas lists the subformulas of a, each once, the formula itself first.
func Subformulas(a *Prop) []*Prop {
	var out []*Prop
	seen := map[string]bool{}
	var walk func(b *Prop)
	walk = func(b *Prop) {
		if !seen[b.String()] {
			seen[b.String()] = true
			out = append(out, b)
		}
		if b.Kind != Atom && b.Kind != Bot {
			walk(b.A)
			walk(b.B)
		}
	}
	walk(a)
	return out
}

// Atoms lists the variables of a in alphabetical order.
func Atoms(a *Prop) []string {
	var out []string
	for _, b := range Subformulas(a) {
		if b.Kind == Atom {
			out = append(out, b.Name)
		}
	}
	sort.Strings(out)
	return out
}

// Tautology reports whether a is true under every assignment of truth values, as in F2, Chapter 1.
func Tautology(a *Prop) bool {
	vs := Atoms(a)
	for m := 0; m < 1<<len(vs); m++ {
		v := map[string]bool{}
		for i, x := range vs {
			v[x] = m>>i&1 == 1
		}
		if !truth(a, v) {
			return false
		}
	}
	return true
}

func truth(a *Prop, v map[string]bool) bool {
	switch a.Kind {
	case Atom:
		return v[a.Name]
	case Bot:
		return false
	case Imp:
		return !truth(a.A, v) || truth(a.B, v)
	case And:
		return truth(a.A, v) && truth(a.B, v)
	}
	return truth(a.A, v) || truth(a.B, v)
}

// ToF2 and FromF2 move a formula to and from the formulas of examples/F2/formula; FromF2 reads ¬φ as φ → ⊥.
func ToF2(a *Prop) *formula.Formula {
	switch a.Kind {
	case Atom:
		return formula.V(a.Name)
	case Bot:
		return formula.Falsum()
	case Imp:
		return formula.Impl(ToF2(a.A), ToF2(a.B))
	case And:
		return formula.Conj(ToF2(a.A), ToF2(a.B))
	}
	return formula.Disj(ToF2(a.A), ToF2(a.B))
}

func FromF2(f *formula.Formula) *Prop {
	f = nd.Norm(f)
	switch f.Kind {
	case formula.Var:
		return V(f.Name)
	case formula.Bot:
		return Falsum()
	case formula.Imp:
		return Im(FromF2(f.A), FromF2(f.B))
	case formula.And:
		return Cj(FromF2(f.A), FromF2(f.B))
	}
	return Dj(FromF2(f.A), FromF2(f.B))
}

// Join writes a list of formulas separated by commas.
func Join(as []*Prop) string {
	var s []string
	for _, a := range as {
		s = append(s, a.String())
	}
	return strings.Join(s, ", ")
}
