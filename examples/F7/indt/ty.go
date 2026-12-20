// Package indt holds the programs of F7 Type Theory, Chapter 8: a parser for
// inductive declarations, the check of strict positivity, the type of the
// recursor with its ι-rules, and an evaluator for Gödel's System T.
package indt

import (
	"fmt"
	"strings"
	"unicode"
)

// Ty is a type expression of a declaration. It is an application of a head
// to arguments (a name when there are no arguments), or a Π-type
// (x : Dom) → Cod. An arrow A → B is a Π-type whose binder is "".
type Ty struct {
	Head     string // the head of an application; "" for a Π-type
	Args     []*Ty  // the arguments of an application
	Name     string // the binder of a Π-type
	Implicit bool   // a binder {x : A}
	Dom, Cod *Ty
}

// Binder is a named argument (x : A) or {x : A}.
type Binder struct {
	Name     string
	Ty       *Ty
	Implicit bool
}

// Name builds the type with head h and no arguments; App builds h a1 ... an.
func Name(h string) *Ty                 { return &Ty{Head: h} }
func App(h string, args ...*Ty) *Ty     { return &Ty{Head: h, Args: args} }
func Pi(x string, a, b *Ty) *Ty         { return &Ty{Name: x, Dom: a, Cod: b} }
func ImplicitPi(x string, a, b *Ty) *Ty { return &Ty{Name: x, Dom: a, Cod: b, Implicit: true} }

// IsPi tells whether t is a Π-type.
func (t *Ty) IsPi() bool { return t.Dom != nil }

// Spine splits t = (x1 : A1) → ... → (xk : Ak) → R into its binders and R.
func Spine(t *Ty) ([]Binder, *Ty) {
	var bs []Binder
	for t.IsPi() {
		bs = append(bs, Binder{t.Name, t.Dom, t.Implicit})
		t = t.Cod
	}
	return bs, t
}

// Close builds (x1 : A1) → ... → (xk : Ak) → r.
func Close(bs []Binder, r *Ty) *Ty {
	for i := len(bs) - 1; i >= 0; i-- {
		r = &Ty{Name: bs[i].Name, Dom: bs[i].Ty, Cod: r, Implicit: bs[i].Implicit}
	}
	return r
}

// Occurs tells whether the name x occurs in t, free or as a head.
func Occurs(x string, t *Ty) bool {
	if t.IsPi() {
		return Occurs(x, t.Dom) || (t.Name != x && Occurs(x, t.Cod))
	}
	if t.Head == x {
		return true
	}
	for _, a := range t.Args {
		if Occurs(x, a) {
			return true
		}
	}
	return false
}

// String prints t in the notation of Lean. A Π-type whose binder does not
// occur in its codomain prints as an arrow, and an implicit one with braces.
func (t *Ty) String() string { return show(t, 0) }

// show prints t at a precedence: 0 for a whole type, 1 for the left of an
// arrow, 2 for an argument of an application.
func show(t *Ty, prec int) string {
	var s string
	switch {
	case t.IsPi():
		cod := show(t.Cod, 0)
		switch {
		case t.Implicit:
			s = fmt.Sprintf("{%s : %s} → %s", t.Name, show(t.Dom, 0), cod)
		case t.Name != "" && Occurs(t.Name, t.Cod):
			s = fmt.Sprintf("(%s : %s) → %s", t.Name, show(t.Dom, 0), cod)
		default:
			s = show(t.Dom, 1) + " → " + cod
		}
		if prec > 0 {
			s = "(" + s + ")"
		}
		return s
	case t.Head == "+" && len(t.Args) == 2:
		s = show(t.Args[0], 1) + " + " + show(t.Args[1], 2)
		if prec > 1 {
			s = "(" + s + ")"
		}
		return s
	case len(t.Args) == 0:
		return t.Head
	}
	parts := []string{t.Head}
	for _, a := range t.Args {
		parts = append(parts, show(a, 2))
	}
	s = strings.Join(parts, " ")
	if prec > 1 {
		s = "(" + s + ")"
	}
	return s
}

// ParseTy reads a type expression: names, applications, a + b, arrows
// written → or ->, and binders (x y : A) → B or {n : Nat} → B.
func ParseTy(src string) (*Ty, error) {
	p := &parser{toks: lex(src)}
	t, err := p.ty()
	if err != nil {
		return nil, err
	}
	if p.i < len(p.toks) {
		return nil, fmt.Errorf("unexpected %q", p.toks[p.i])
	}
	return t, nil
}

type parser struct {
	toks []string
	i    int
}

func lex(src string) []string {
	var toks []string
	rs := []rune(src)
	for i := 0; i < len(rs); {
		r := rs[i]
		switch {
		case unicode.IsSpace(r):
			i++
		case r == '-' && i+1 < len(rs) && rs[i+1] == '>':
			toks = append(toks, "→")
			i += 2
		case strings.ContainsRune("(){}:|+→", r):
			toks = append(toks, string(r))
			i++
		default:
			j := i
			for j < len(rs) && !unicode.IsSpace(rs[j]) && !strings.ContainsRune("(){}:|+→", rs[j]) &&
				!(rs[j] == '-' && j+1 < len(rs) && rs[j+1] == '>') {
				j++
			}
			toks = append(toks, string(rs[i:j]))
			i = j
		}
	}
	return toks
}

func (p *parser) peek(k int) string {
	if p.i+k < len(p.toks) {
		return p.toks[p.i+k]
	}
	return ""
}

func (p *parser) expect(s string) error {
	if p.peek(0) != s {
		return fmt.Errorf("want %q, got %q", s, p.peek(0))
	}
	p.i++
	return nil
}

func ident(s string) bool { return s != "" && !strings.ContainsAny(s, "(){}:|+→") }

// binder tells whether a binder (x y : A) or {x : A} starts here.
func (p *parser) binder() bool {
	if p.peek(0) != "(" && p.peek(0) != "{" {
		return false
	}
	k := 1
	for ident(p.peek(k)) {
		k++
	}
	return k > 1 && p.peek(k) == ":"
}

// group reads one binder group and gives its binders.
func (p *parser) group() ([]Binder, error) {
	open := p.peek(0)
	shut := map[string]string{"(": ")", "{": "}"}[open]
	p.i++
	var names []string
	for ident(p.peek(0)) {
		names = append(names, p.peek(0))
		p.i++
	}
	if err := p.expect(":"); err != nil {
		return nil, err
	}
	a, err := p.ty()
	if err != nil {
		return nil, err
	}
	if err := p.expect(shut); err != nil {
		return nil, err
	}
	var bs []Binder
	for _, x := range names {
		bs = append(bs, Binder{x, a, open == "{"})
	}
	return bs, nil
}

func (p *parser) ty() (*Ty, error) {
	if p.binder() {
		bs, err := p.group()
		if err != nil {
			return nil, err
		}
		if err := p.expect("→"); err != nil {
			return nil, err
		}
		b, err := p.ty()
		if err != nil {
			return nil, err
		}
		return Close(bs, b), nil
	}
	a, err := p.sum()
	if err != nil {
		return nil, err
	}
	if p.peek(0) == "→" {
		p.i++
		b, err := p.ty()
		if err != nil {
			return nil, err
		}
		return Pi("", a, b), nil
	}
	return a, nil
}

func (p *parser) sum() (*Ty, error) {
	a, err := p.app()
	if err != nil {
		return nil, err
	}
	for p.peek(0) == "+" {
		p.i++
		b, err := p.app()
		if err != nil {
			return nil, err
		}
		a = App("+", a, b)
	}
	return a, nil
}

func (p *parser) app() (*Ty, error) {
	h, err := p.atom()
	if err != nil {
		return nil, err
	}
	for ident(p.peek(0)) || (p.peek(0) == "(" && !p.binder()) {
		a, err := p.atom()
		if err != nil {
			return nil, err
		}
		if h.IsPi() || h.Head == "+" {
			return nil, fmt.Errorf("cannot apply %s", h)
		}
		h = App(h.Head, append(append([]*Ty{}, h.Args...), a)...)
	}
	return h, nil
}

func (p *parser) atom() (*Ty, error) {
	s := p.peek(0)
	switch {
	case s == "(":
		p.i++
		t, err := p.ty()
		if err != nil {
			return nil, err
		}
		return t, p.expect(")")
	case ident(s):
		p.i++
		return Name(s), nil
	}
	return nil, fmt.Errorf("unexpected %q", s)
}
