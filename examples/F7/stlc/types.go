// Package stlc is the simply typed λ-calculus of F7 Type Theory, Chapter 2.
//
// It has simple types (types.go), terms in the style of Church with a type
// on each bound variable and a checker that prints the typing derivation
// (check.go), type inference for untyped terms in the style of Curry by
// unification (infer.go), and normalization with the degree of each redex
// (normalize.go). Untyped terms come from the package ulc of Chapter 1.
//
// The text prints the regions between a line "// region <name>" and the next
// line "// endregion".
package stlc

import (
	"fmt"
	"strings"
	"unicode"
)

// TKind is the kind of a type.
type TKind int

// The kinds of types: a base type o, a type variable α (used by inference),
// A → B, A × B and A + B.
const (
	Base TKind = iota
	TVar
	Arrow
	Prod
	Sum
)

// Type is a simple type.
type Type struct {
	Kind TKind
	Name string // of Base and TVar
	L, R *Type  // of Arrow, Prod and Sum
}

// O, TV, Fn, Pr and Su build types.
func O(name string) *Type  { return &Type{Kind: Base, Name: name} }
func TV(name string) *Type { return &Type{Kind: TVar, Name: name} }
func Fn(a, b *Type) *Type  { return &Type{Kind: Arrow, L: a, R: b} }
func Pr(a, b *Type) *Type  { return &Type{Kind: Prod, L: a, R: b} }
func Su(a, b *Type) *Type  { return &Type{Kind: Sum, L: a, R: b} }
func atomic(a *Type) bool  { return a.Kind == Base || a.Kind == TVar }
func binds(k TKind) int    { return map[TKind]int{Arrow: 1, Sum: 2, Prod: 3}[k] }

// Nat is the type N = (o → o) → o → o of the Church numerals at o. The
// parser reads the capital letter N as this type.
func Nat() *Type { return Fn(Fn(O("o"), O("o")), Fn(O("o"), O("o"))) }

// TEqual says whether two types are the same.
func TEqual(a, b *Type) bool {
	if a.Kind != b.Kind {
		return false
	}
	if atomic(a) {
		return a.Name == b.Name
	}
	return TEqual(a.L, b.L) && TEqual(a.R, b.R)
}

// region stlc-degree
// Degree is the height of a type: 1 for a base type or a variable, and one
// more than the larger degree of the two parts for A → B, A × B and A + B.
func Degree(a *Type) int {
	if atomic(a) {
		return 1
	}
	return 1 + max(Degree(a.L), Degree(a.R))
}

// endregion

// String prints a type with the fewest brackets: → goes to the right and
// binds less tightly than +, which binds less tightly than ×.
func (a *Type) String() string {
	if atomic(a) {
		return a.Name
	}
	op := map[TKind]string{Arrow: " → ", Prod: " × ", Sum: " + "}[a.Kind]
	l, r := a.L.String(), a.R.String()
	if !atomic(a.L) && binds(a.L.Kind) <= binds(a.Kind) {
		l = "(" + l + ")"
	}
	if !atomic(a.R) && (binds(a.R.Kind) < binds(a.Kind) || a.Kind != Arrow && a.R.Kind == a.Kind) {
		r = "(" + r + ")"
	}
	return l + op + r
}

// ParseType reads a type. A base type is a small Latin letter, a type
// variable a small Greek letter; → (or ->) goes to the right, × (or *) and
// + bind more tightly, in that order.
func ParseType(src string) (*Type, error) {
	p := &tparser{s: []rune(strings.ReplaceAll(src, "->", "→"))}
	a, err := p.arrow()
	if err != nil {
		return nil, err
	}
	p.space()
	if p.i < len(p.s) {
		return nil, fmt.Errorf("unexpected %q at %d in a type", string(p.s[p.i]), p.i)
	}
	return a, nil
}

// MustType is ParseType for types that the program writes itself.
func MustType(src string) *Type {
	a, err := ParseType(src)
	if err != nil {
		panic(err)
	}
	return a
}

type tparser struct {
	s []rune
	i int
}

func (p *tparser) space() {
	for p.i < len(p.s) && unicode.IsSpace(p.s[p.i]) {
		p.i++
	}
}

func (p *tparser) peek(c rune) bool {
	p.space()
	if p.i < len(p.s) && p.s[p.i] == c {
		p.i++
		return true
	}
	return false
}

func (p *tparser) arrow() (*Type, error) {
	a, err := p.sum()
	if err != nil {
		return nil, err
	}
	if p.peek('→') {
		b, err := p.arrow()
		if err != nil {
			return nil, err
		}
		return Fn(a, b), nil
	}
	return a, nil
}

func (p *tparser) sum() (*Type, error) {
	a, err := p.prod()
	for err == nil && p.peek('+') {
		var b *Type
		b, err = p.prod()
		a = Su(a, b)
	}
	return a, err
}

func (p *tparser) prod() (*Type, error) {
	a, err := p.atom()
	for err == nil && (p.peek('×') || p.peek('*')) {
		var b *Type
		b, err = p.atom()
		a = Pr(a, b)
	}
	return a, err
}

func (p *tparser) atom() (*Type, error) {
	p.space()
	if p.i >= len(p.s) {
		return nil, fmt.Errorf("missing type at %d", p.i)
	}
	c := p.s[p.i]
	if c == '(' {
		p.i++
		a, err := p.arrow()
		if err != nil {
			return nil, err
		}
		if !p.peek(')') {
			return nil, fmt.Errorf("missing ) at %d in a type", p.i)
		}
		return a, nil
	}
	if !unicode.IsLetter(c) {
		return nil, fmt.Errorf("unexpected %q at %d in a type", string(c), p.i)
	}
	j := p.i + 1
	for j < len(p.s) && (unicode.IsDigit(p.s[j]) || p.s[j] == '\'') {
		j++
	}
	name := string(p.s[p.i:j])
	p.i = j
	if unicode.In(c, unicode.Greek) {
		return TV(name), nil
	}
	if name == "N" {
		return Nat(), nil
	}
	return O(name), nil
}
