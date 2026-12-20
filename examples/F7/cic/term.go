// Package cic holds the programs of F7 Type Theory, Chapter 9: a small kernel
// for the calculus of inductive constructions. It keeps a global environment
// of axioms, definitions and inductive types, checks each declaration, puts
// a term in weak head normal form with β, δ and ι, decides conversion with η
// and a lazy unfolding of definitions, and prints each judgement it derives.
//
// Terms are those of examples/F7/dept (Var, Sort, Pi, Lam, App), with a
// domain on each λ. Inductive declarations are read and checked for strict
// positivity by examples/F7/indt.
package cic

import (
	"fmt"
	"strconv"
	"strings"
	"unicode"

	"github.com/tamnd/math3-handbook/examples/F7/dept"
)

// Term is a kernel term.
type Term = dept.Term

// Sort builds the sort Sort l: Prop for 0, Type for 1, Type k for k + 1.
func Sort(l int) Term {
	switch l {
	case 0:
		return &dept.Sort{Name: "Prop"}
	case 1:
		return &dept.Sort{Name: "Type"}
	}
	return &dept.Sort{Name: fmt.Sprintf("Type %d", l-1)}
}

// Level gives the level of a sort.
func Level(s *dept.Sort) int {
	switch s.Name {
	case "Prop":
		return 0
	case "Type":
		return 1
	}
	n, _ := strconv.Atoi(strings.TrimPrefix(s.Name, "Type "))
	return n + 1
}

// IMax is the level of a Π-type: imax u v is 0 when v is 0, else max u v.
func IMax(u, v int) int {
	if v == 0 {
		return 0
	}
	return max(u, v)
}

func v(x string) Term { return &dept.Var{Name: x} }
func app(f Term, as ...Term) Term {
	for _, a := range as {
		f = &dept.App{F: f, Arg: a}
	}
	return f
}

// Spine splits t = h a1 ... an into its head and arguments.
func Spine(t Term) (Term, []Term) {
	var as []Term
	for {
		a, ok := t.(*dept.App)
		if !ok {
			break
		}
		as = append(as, a.Arg)
		t = a.F
	}
	for i, j := 0, len(as)-1; i < j; i, j = i+1, j-1 {
		as[i], as[j] = as[j], as[i]
	}
	return t, as
}

// fresh gives a name like x that is not in used.
func fresh(x string, used func(string) bool) string {
	for used(x) {
		x += "'"
	}
	return x
}

// Subst replaces the free x in t by u, renaming bound variables that would
// capture a free variable of u.
func Subst(t Term, x string, u Term) Term {
	switch t := t.(type) {
	case *dept.Var:
		if t.Name == x {
			return u
		}
		return t
	case *dept.Sort:
		return t
	case *dept.App:
		return &dept.App{F: Subst(t.F, x, u), Arg: Subst(t.Arg, x, u)}
	case *dept.Pi:
		y, b := under(t.X, t.B, x, u)
		return &dept.Pi{X: y, A: Subst(t.A, x, u), B: b}
	case *dept.Lam:
		y, b := under(t.X, t.Body, x, u)
		return &dept.Lam{X: y, A: Subst(t.A, x, u), Body: b}
	}
	panic(fmt.Sprintf("cic: no substitution in %T", t))
}

// under substitutes in the body b of a binder y.
func under(y string, b Term, x string, u Term) (string, Term) {
	if y == x || !dept.Free(x, b) {
		return y, b
	}
	if dept.Free(y, u) {
		z := fresh(y, func(s string) bool { return dept.Free(s, u) || dept.Free(s, b) || s == x })
		b = Subst(b, y, v(z))
		y = z
	}
	return y, Subst(b, x, u)
}

// numeral reads Nat.succ (... (Nat.succ Nat.zero)) as a number.
func numeral(t Term) (int, bool) {
	n := 0
	for {
		h, as := Spine(t)
		hv, ok := h.(*dept.Var)
		if !ok {
			return 0, false
		}
		switch {
		case hv.Name == "Nat.zero" && len(as) == 0:
			return n, true
		case hv.Name == "Nat.succ" && len(as) == 1:
			n++
			t = as[0]
		default:
			return 0, false
		}
	}
}

// Show prints t. A closed numeral prints as a number, and a Π-type whose
// variable is not free in its codomain prints as an arrow.
func Show(t Term) string { return show(t, 0) }

func show(t Term, p int) string {
	wrap := func(l int, s string) string {
		if p > l {
			return "(" + s + ")"
		}
		return s
	}
	if n, ok := numeral(t); ok {
		return strconv.Itoa(n)
	}
	switch t := t.(type) {
	case *dept.Var:
		return t.Name
	case *dept.Sort:
		if strings.Contains(t.Name, " ") {
			return wrap(2, t.Name)
		}
		return t.Name
	case *dept.Pi:
		if !dept.Free(t.X, t.B) {
			return wrap(0, show(t.A, 1)+" → "+show(t.B, 0))
		}
		return wrap(0, "Π("+t.X+" : "+show(t.A, 0)+"). "+show(t.B, 0))
	case *dept.Lam:
		return wrap(0, "λ("+t.X+" : "+show(t.A, 0)+"). "+show(t.Body, 0))
	case *dept.App:
		return wrap(2, show(t.F, 2)+" "+show(t.Arg, 3))
	}
	panic(fmt.Sprintf("cic: cannot show %T", t))
}

// Parse reads a term: λ(x : A) (y : B). t, Π(x : A). B, A → B, application,
// Prop, Type, Type k, Sort k, names such as Nat.rec.{0}, and numerals, which
// stand for Nat.succ (... Nat.zero). -> and \ may stand for → and λ.
func Parse(src string) (Term, error) {
	p := &parser{toks: lex(src)}
	t, err := p.term()
	if err != nil {
		return nil, err
	}
	if p.i < len(p.toks) {
		return nil, fmt.Errorf("cic: unexpected %q in %q", p.toks[p.i], src)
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

func isName(r rune) bool {
	return (unicode.IsLetter(r) && !strings.ContainsRune("λΠ", r)) || unicode.IsDigit(r) || r == '_' || r == '\''
}

func lex(src string) []string {
	var toks []string
	rs := []rune(strings.ReplaceAll(strings.ReplaceAll(src, "->", "→"), `\`, "λ"))
	for i := 0; i < len(rs); {
		r := rs[i]
		switch {
		case unicode.IsSpace(r):
			i++
		case isName(r):
			j := i
		scan:
			for j < len(rs) {
				switch {
				case isName(rs[j]):
					j++
					continue
				case rs[j] == '.' && j+1 < len(rs) && isName(rs[j+1]) && !unicode.IsDigit(rs[j+1]):
					j++
					continue
				case rs[j] == '.' && j+1 < len(rs) && rs[j+1] == '{':
					k := strings.IndexRune(string(rs[j:]), '}')
					if k > 0 {
						j += len([]rune(string(rs[j:])[:k])) + 1
						continue
					}
				}
				break scan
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
		return fmt.Errorf("cic: want %q, found %q", s, p.peek())
	}
	p.i++
	return nil
}

func (p *parser) ident() (string, error) {
	s := p.peek()
	if s == "" || !isName([]rune(s)[0]) || unicode.IsDigit([]rune(s)[0]) || s == "Prop" || s == "Type" || s == "Sort" {
		return "", fmt.Errorf("cic: want a name, found %q", s)
	}
	p.i++
	return s, nil
}

// group reads (x y : A) and gives the names and the type.
func (p *parser) group() ([]string, Term, error) {
	if err := p.eat("("); err != nil {
		return nil, nil, err
	}
	var xs []string
	for p.peek() != ":" {
		x, err := p.ident()
		if err != nil {
			return nil, nil, err
		}
		xs = append(xs, x)
	}
	p.i++
	a, err := p.term()
	if err != nil {
		return nil, nil, err
	}
	return xs, a, p.eat(")")
}

func (p *parser) term() (Term, error) {
	switch p.peek() {
	case "λ", "Π":
		q := p.peek()
		p.i++
		type bind struct {
			x string
			a Term
		}
		var bs []bind
		for p.peek() == "(" {
			xs, a, err := p.group()
			if err != nil {
				return nil, err
			}
			for _, x := range xs {
				bs = append(bs, bind{x, a})
			}
		}
		if len(bs) == 0 {
			return nil, fmt.Errorf("cic: %s needs (x : A)", q)
		}
		if err := p.eat("."); err != nil {
			return nil, err
		}
		body, err := p.term()
		if err != nil {
			return nil, err
		}
		for k := len(bs) - 1; k >= 0; k-- {
			if q == "λ" {
				body = &dept.Lam{X: bs[k].x, A: bs[k].a, Body: body}
			} else {
				body = &dept.Pi{X: bs[k].x, A: bs[k].a, B: body}
			}
		}
		return body, nil
	}
	a, err := p.app()
	if err != nil {
		return nil, err
	}
	if p.peek() == "→" {
		p.i++
		b, err := p.term()
		if err != nil {
			return nil, err
		}
		return &dept.Pi{X: "_", A: a, B: b}, nil
	}
	return a, nil
}

func (p *parser) starts() bool {
	s := p.peek()
	return s == "(" || (s != "" && isName([]rune(s)[0]))
}

func (p *parser) app() (Term, error) {
	if !p.starts() {
		return nil, fmt.Errorf("cic: want a term, found %q", p.peek())
	}
	t, err := p.atom()
	if err != nil {
		return nil, err
	}
	for p.starts() {
		u, err := p.atom()
		if err != nil {
			return nil, err
		}
		t = &dept.App{F: t, Arg: u}
	}
	return t, nil
}

func (p *parser) atom() (Term, error) {
	s := p.peek()
	switch {
	case s == "(":
		p.i++
		t, err := p.term()
		if err != nil {
			return nil, err
		}
		return t, p.eat(")")
	case s == "Prop":
		p.i++
		return Sort(0), nil
	case s == "Type" || s == "Sort":
		p.i++
		k := 0
		if n, err := strconv.Atoi(p.peek()); err == nil {
			p.i++
			k = n
		}
		if s == "Type" {
			return Sort(k + 1), nil
		}
		return Sort(k), nil
	case s != "" && unicode.IsDigit([]rune(s)[0]):
		n, err := strconv.Atoi(s)
		if err != nil {
			return nil, fmt.Errorf("cic: bad numeral %q", s)
		}
		p.i++
		t := v("Nat.zero")
		for range n {
			t = app(v("Nat.succ"), t)
		}
		return t, nil
	}
	x, err := p.ident()
	if err != nil {
		return nil, err
	}
	return v(x), nil
}
