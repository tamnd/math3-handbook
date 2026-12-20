// Package dept holds the programs of F7 Type Theory, Chapter 7: a
// bidirectional checker for Π-types and Σ-types, normalization by evaluation,
// and a checker for pure type systems run on the eight corners of the λ-cube.
package dept

import (
	"fmt"
	"strings"
	"unicode"
)

// Term is a term of the chapter's syntax. One syntax serves all three
// programs: the bidirectional checker reads λ without a domain, the PTS
// checker reads λ with one.
type Term interface{ term() }

// Var is a variable or a constant of the signature.
type Var struct{ Name string }

// Sort is a sort: Type and Kind for the checker, * and □ for the cube.
type Sort struct{ Name string }

// Pi is Π(X : A). B, and Sigma is Σ(X : A). B.
type Pi struct {
	X    string
	A, B Term
}

type Sigma struct {
	X    string
	A, B Term
}

// Lam is λX. Body, or λ(X : A). Body when A is not nil.
type Lam struct {
	X    string
	A    Term
	Body Term
}

type App struct{ F, Arg Term }

type Pair struct{ L, R Term }

type Fst struct{ P Term }

type Snd struct{ P Term }

// Ann is the annotation (T : A).
type Ann struct{ T, A Term }

func (*Var) term()   {}
func (*Sort) term()  {}
func (*Pi) term()    {}
func (*Sigma) term() {}
func (*Lam) term()   {}
func (*App) term()   {}
func (*Pair) term()  {}
func (*Fst) term()   {}
func (*Snd) term()   {}
func (*Ann) term()   {}

var sorts = map[string]bool{"Type": true, "Kind": true, "Prop": true, "*": true, "□": true,
	"Type0": true, "Type1": true, "Type2": true}

// Free tells whether x occurs free in t.
func Free(x string, t Term) bool {
	switch t := t.(type) {
	case *Var:
		return t.Name == x
	case *Sort:
		return false
	case *Pi:
		return Free(x, t.A) || (t.X != x && Free(x, t.B))
	case *Sigma:
		return Free(x, t.A) || (t.X != x && Free(x, t.B))
	case *Lam:
		return (t.A != nil && Free(x, t.A)) || (t.X != x && Free(x, t.Body))
	case *App:
		return Free(x, t.F) || Free(x, t.Arg)
	case *Pair:
		return Free(x, t.L) || Free(x, t.R)
	case *Fst:
		return Free(x, t.P)
	case *Snd:
		return Free(x, t.P)
	case *Ann:
		return Free(x, t.T) || Free(x, t.A)
	}
	panic("dept: unknown term")
}

// Alpha tells whether t and u are equal up to the names of bound variables.
func Alpha(t, u Term) bool { return alpha(t, u, nil, nil) }

func alpha(t, u Term, l, r []string) bool {
	idx := func(xs []string, x string) int {
		for i := len(xs) - 1; i >= 0; i-- {
			if xs[i] == x {
				return i
			}
		}
		return -1
	}
	switch t := t.(type) {
	case *Var:
		u, ok := u.(*Var)
		if !ok {
			return false
		}
		i, j := idx(l, t.Name), idx(r, u.Name)
		return i == j && (i >= 0 || t.Name == u.Name)
	case *Sort:
		u, ok := u.(*Sort)
		return ok && t.Name == u.Name
	case *Pi:
		u, ok := u.(*Pi)
		return ok && alpha(t.A, u.A, l, r) && alpha(t.B, u.B, append(l, t.X), append(r, u.X))
	case *Sigma:
		u, ok := u.(*Sigma)
		return ok && alpha(t.A, u.A, l, r) && alpha(t.B, u.B, append(l, t.X), append(r, u.X))
	case *Lam:
		u, ok := u.(*Lam)
		if !ok || (t.A == nil) != (u.A == nil) || (t.A != nil && !alpha(t.A, u.A, l, r)) {
			return false
		}
		return alpha(t.Body, u.Body, append(l, t.X), append(r, u.X))
	case *App:
		u, ok := u.(*App)
		return ok && alpha(t.F, u.F, l, r) && alpha(t.Arg, u.Arg, l, r)
	case *Pair:
		u, ok := u.(*Pair)
		return ok && alpha(t.L, u.L, l, r) && alpha(t.R, u.R, l, r)
	case *Fst:
		u, ok := u.(*Fst)
		return ok && alpha(t.P, u.P, l, r)
	case *Snd:
		u, ok := u.(*Snd)
		return ok && alpha(t.P, u.P, l, r)
	case *Ann:
		u, ok := u.(*Ann)
		return ok && alpha(t.T, u.T, l, r) && alpha(t.A, u.A, l, r)
	}
	return false
}

// Show prints t. A Π-type whose variable is not free in its codomain prints
// as A → B, and such a Σ-type prints as A × B.
func Show(t Term) string { return show(t, 0) }

func show(t Term, p int) string {
	wrap := func(lvl int, s string) string {
		if p > lvl {
			return "(" + s + ")"
		}
		return s
	}
	switch t := t.(type) {
	case *Var:
		return t.Name
	case *Sort:
		return t.Name
	case *Pi:
		if !Free(t.X, t.B) {
			return wrap(0, show(t.A, 1)+" → "+show(t.B, 0))
		}
		return wrap(0, "Π("+t.X+" : "+show(t.A, 0)+"). "+show(t.B, 0))
	case *Sigma:
		if !Free(t.X, t.B) {
			return wrap(1, show(t.A, 2)+" × "+show(t.B, 1))
		}
		return wrap(0, "Σ("+t.X+" : "+show(t.A, 0)+"). "+show(t.B, 0))
	case *Lam:
		if t.A == nil {
			return wrap(0, "λ"+t.X+". "+show(t.Body, 0))
		}
		return wrap(0, "λ("+t.X+" : "+show(t.A, 0)+"). "+show(t.Body, 0))
	case *App:
		return wrap(2, show(t.F, 2)+" "+show(t.Arg, 3))
	case *Pair:
		return "(" + show(t.L, 0) + ", " + show(t.R, 0) + ")"
	case *Fst:
		return wrap(2, "fst "+show(t.P, 3))
	case *Snd:
		return wrap(2, "snd "+show(t.P, 3))
	case *Ann:
		return "(" + show(t.T, 0) + " : " + show(t.A, 0) + ")"
	}
	panic("dept: unknown term")
}

// Parse reads a term. The syntax is the one Show prints, with λx y. t for
// λx. λy. t, and -> and \ for → and λ.
func Parse(src string) (Term, error) {
	p := &parser{toks: lex(src)}
	t, err := p.term()
	if err != nil {
		return nil, err
	}
	if p.i < len(p.toks) {
		return nil, fmt.Errorf("dept: unexpected %q in %q", p.toks[p.i], src)
	}
	return t, nil
}

// P is Parse for terms that are known to be well formed.
func P(src string) Term {
	t, err := Parse(src)
	if err != nil {
		panic(err)
	}
	return t
}

func lex(src string) []string {
	var toks []string
	rs := []rune(strings.ReplaceAll(strings.ReplaceAll(src, "->", "→"), `\`, "λ"))
	for i := 0; i < len(rs); {
		r := rs[i]
		switch {
		case unicode.IsSpace(r):
			i++
		case unicode.IsLetter(r) && !strings.ContainsRune("λΠΣ", r), unicode.IsDigit(r), r == '_':
			j := i
			for j < len(rs) && (unicode.IsLetter(rs[j]) || unicode.IsDigit(rs[j]) || rs[j] == '_' || rs[j] == '\'') && !strings.ContainsRune("λΠΣ", rs[j]) {
				j++
			}
			toks = append(toks, string(rs[i:j]))
			i = j
		default:
			toks = append(toks, string(r))
			i++
		}
	}
	return toks
}

type parser struct {
	toks []string
	i    int
}

func (p *parser) peek() string {
	if p.i < len(p.toks) {
		return p.toks[p.i]
	}
	return ""
}

func (p *parser) eat(s string) error {
	if p.peek() != s {
		return fmt.Errorf("dept: want %q, found %q", s, p.peek())
	}
	p.i++
	return nil
}

func (p *parser) ident() (string, error) {
	s := p.peek()
	if s == "" || !(unicode.IsLetter([]rune(s)[0]) || s[0] == '_') || sorts[s] || s == "fst" || s == "snd" {
		return "", fmt.Errorf("dept: want a variable, found %q", s)
	}
	p.i++
	return s, nil
}

// binder reads (x : A) after Π or Σ.
func (p *parser) binder() (string, Term, error) {
	if err := p.eat("("); err != nil {
		return "", nil, err
	}
	x, err := p.ident()
	if err != nil {
		return "", nil, err
	}
	if err := p.eat(":"); err != nil {
		return "", nil, err
	}
	a, err := p.term()
	if err != nil {
		return "", nil, err
	}
	if err := p.eat(")"); err != nil {
		return "", nil, err
	}
	if err := p.eat("."); err != nil {
		return "", nil, err
	}
	return x, a, nil
}

func (p *parser) term() (Term, error) {
	switch p.peek() {
	case "λ":
		p.i++
		type bind struct {
			x string
			a Term
		}
		var bs []bind
		for p.peek() != "." {
			if p.peek() == "(" {
				p.i++
				x, err := p.ident()
				if err != nil {
					return nil, err
				}
				if err := p.eat(":"); err != nil {
					return nil, err
				}
				a, err := p.term()
				if err != nil {
					return nil, err
				}
				if err := p.eat(")"); err != nil {
					return nil, err
				}
				bs = append(bs, bind{x, a})
				continue
			}
			x, err := p.ident()
			if err != nil {
				return nil, err
			}
			bs = append(bs, bind{x, nil})
		}
		p.i++
		if len(bs) == 0 {
			return nil, fmt.Errorf("dept: λ with no variable")
		}
		body, err := p.term()
		if err != nil {
			return nil, err
		}
		for k := len(bs) - 1; k >= 0; k-- {
			body = &Lam{bs[k].x, bs[k].a, body}
		}
		return body, nil
	case "Π", "Σ":
		q := p.peek()
		p.i++
		x, a, err := p.binder()
		if err != nil {
			return nil, err
		}
		b, err := p.term()
		if err != nil {
			return nil, err
		}
		if q == "Π" {
			return &Pi{x, a, b}, nil
		}
		return &Sigma{x, a, b}, nil
	}
	a, err := p.prod()
	if err != nil {
		return nil, err
	}
	if p.peek() == "→" {
		p.i++
		b, err := p.term()
		if err != nil {
			return nil, err
		}
		return &Pi{"_", a, b}, nil
	}
	return a, nil
}

func (p *parser) prod() (Term, error) {
	a, err := p.app()
	if err != nil {
		return nil, err
	}
	if p.peek() == "×" {
		p.i++
		b, err := p.prod()
		if err != nil {
			return nil, err
		}
		return &Sigma{"_", a, b}, nil
	}
	return a, nil
}

func (p *parser) starts() bool {
	s := p.peek()
	return s == "(" || s == "fst" || s == "snd" || sorts[s] ||
		(s != "" && (unicode.IsLetter([]rune(s)[0]) || s[0] == '_') && !strings.ContainsAny(s, "λΠΣ×→"))
}

func (p *parser) app() (Term, error) {
	if !p.starts() {
		return nil, fmt.Errorf("dept: want a term, found %q", p.peek())
	}
	t, err := p.unit()
	if err != nil {
		return nil, err
	}
	for p.starts() {
		u, err := p.unit()
		if err != nil {
			return nil, err
		}
		t = &App{t, u}
	}
	return t, nil
}

func (p *parser) unit() (Term, error) {
	if s := p.peek(); s == "fst" || s == "snd" {
		p.i++
		a, err := p.atom()
		if err != nil {
			return nil, err
		}
		if s == "fst" {
			return &Fst{a}, nil
		}
		return &Snd{a}, nil
	}
	return p.atom()
}

func (p *parser) atom() (Term, error) {
	s := p.peek()
	if sorts[s] {
		p.i++
		return &Sort{s}, nil
	}
	if s != "(" {
		x, err := p.ident()
		if err != nil {
			return nil, err
		}
		return &Var{x}, nil
	}
	p.i++
	t, err := p.term()
	if err != nil {
		return nil, err
	}
	switch p.peek() {
	case ",":
		p.i++
		u, err := p.term()
		if err != nil {
			return nil, err
		}
		t = &Pair{t, u}
	case ":":
		p.i++
		u, err := p.term()
		if err != nil {
			return nil, err
		}
		t = &Ann{t, u}
	}
	return t, p.eat(")")
}
