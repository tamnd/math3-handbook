package lambda

import (
	"fmt"
	"strings"
	"unicode"
)

// region parse
// Parse reads a named term: a variable is a name of letters, digits, _
// and ', application is written by juxtaposition and associates to the
// left, and an abstraction λx y. M (or \x y. M) reaches as far right as
// possible. A name that no λ binds is looked up in env, which holds
// closed terms, and is a free variable when env does not have it.
func Parse(src string, env map[string]*Term) (*Term, error) {
	p := &parser{toks: tokens(src), env: env}
	t, err := p.term()
	if err == nil && p.i < len(p.toks) {
		err = fmt.Errorf("unexpected %q", p.toks[p.i])
	}
	return t, err
}

type parser struct {
	toks  []string
	i     int
	bound []string // the names of the enclosing λs, the nearest last
	env   map[string]*Term
}

func (p *parser) peek() string {
	if p.i < len(p.toks) {
		return p.toks[p.i]
	}
	return ""
}

// term reads an application of atoms, which may end with an abstraction.
func (p *parser) term() (*Term, error) {
	var t *Term
	for {
		var u *Term
		var err error
		switch tok := p.peek(); {
		case tok == "λ" || tok == `\`:
			u, err = p.lambda()
		case tok == "(":
			p.i++
			if u, err = p.term(); err == nil && p.peek() != ")" {
				err = fmt.Errorf("missing )")
			}
			p.i++
		case isName(tok):
			p.i++
			u = p.name(tok)
		default:
			if t == nil {
				return nil, fmt.Errorf("expected a term at %q", tok)
			}
			return t, nil
		}
		if err != nil {
			return nil, err
		}
		if t == nil {
			t = u
		} else {
			t = App(t, u)
		}
	}
}

// lambda reads λx1 ... xn. M as λx1. ... λxn. M.
func (p *parser) lambda() (*Term, error) {
	p.i++
	var xs []string
	for isName(p.peek()) {
		xs = append(xs, p.peek())
		p.i++
	}
	if len(xs) == 0 || p.peek() != "." {
		return nil, fmt.Errorf("bad abstraction")
	}
	p.i++
	p.bound = append(p.bound, xs...)
	body, err := p.term()
	p.bound = p.bound[:len(p.bound)-len(xs)]
	if err != nil {
		return nil, err
	}
	for j := len(xs) - 1; j >= 0; j-- {
		body = Lam(xs[j], body)
	}
	return body, nil
}

// name is the variable x: the index of the nearest λx, a term of env, or
// a free variable.
func (p *parser) name(x string) *Term {
	for j := len(p.bound) - 1; j >= 0; j-- {
		if p.bound[j] == x {
			return Var(len(p.bound) - 1 - j)
		}
	}
	if t, ok := p.env[x]; ok {
		return t
	}
	return Free(x)
}

// endregion parse

func isName(tok string) bool {
	return tok != "" && tok != "λ" && (unicode.IsLetter([]rune(tok)[0]) || tok[0] == '_')
}

func tokens(src string) []string {
	var out []string
	rs := []rune(src)
	for i := 0; i < len(rs); {
		r := rs[i]
		switch {
		case unicode.IsSpace(r):
			i++
		case r == 'λ' || r == '\\' || r == '.' || r == '(' || r == ')':
			out = append(out, string(r))
			i++
		default:
			j := i
			for j < len(rs) && (unicode.IsLetter(rs[j]) || unicode.IsDigit(rs[j]) || rs[j] == '_' || rs[j] == '\'') && rs[j] != 'λ' {
				j++
			}
			if j == i {
				j++ // an unknown character, which the parser rejects
			}
			out = append(out, string(rs[i:j]))
			i = j
		}
	}
	return out
}

// region print
// String prints t with names. Each λ keeps the name it was parsed with,
// with primes added when the name is already bound further out or free in
// t, so that no variable is captured. Abstractions are merged, as in
// λf x. f (f x).
func (t *Term) String() string {
	var b strings.Builder
	used := map[string]bool{}
	for _, x := range t.FreeNames() {
		used[x] = true
	}
	t.print(&b, nil, used, 0)
	return b.String()
}

// print writes t in the position pos: 0 for a whole term or a body, 1 for
// the function of an application, 2 for an argument.
func (t *Term) print(b *strings.Builder, names []string, used map[string]bool, pos int) {
	switch t.Kind {
	case KVar:
		b.WriteString(names[len(names)-1-t.I])
	case KFree:
		b.WriteString(t.Name)
	case KLam:
		if pos > 0 {
			b.WriteString("(")
		}
		b.WriteString("λ")
		var fresh []string
		u := t
		for ; u.Kind == KLam; u = u.F {
			x := u.Name
			if x == "" {
				x = "x"
			}
			for used[x] {
				x += "'"
			}
			used[x] = true
			fresh = append(fresh, x)
			names = append(names, x)
		}
		b.WriteString(strings.Join(fresh, " ") + ". ")
		u.print(b, names, used, 0)
		for _, x := range fresh {
			delete(used, x)
		}
		if pos > 0 {
			b.WriteString(")")
		}
	case KApp:
		if pos == 2 {
			b.WriteString("(")
		}
		t.F.print(b, names, used, 1)
		b.WriteString(" ")
		t.A.print(b, names, used, 2)
		if pos == 2 {
			b.WriteString(")")
		}
	}
}

// endregion print
