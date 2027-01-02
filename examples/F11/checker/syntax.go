package checker

import (
	"fmt"
	"slices"
	"strings"
	"unicode"
)

func fresh(used []string, x string) string {
	for x != "_" && slices.Contains(used, x) {
		x += "'"
	}
	return x
}

var words = map[string]Kind{"U": U, "Bool": Bool, "false": False, "true": True, "Nat": Nat, "zero": Zero}

var heads = map[string]Kind{"succ": Succ, "refl": Refl, "Id": Id}

// binders gives the number of variables that each argument of an
// eliminator binds.
var binders = map[string][]int{"split": {1, 2, 0}, "if": {1, 0, 0, 0}, "ind": {1, 0, 2, 0}, "J": {2, 0, 0}}

var kinds = map[string]Kind{"split": Split, "if": If, "ind": Ind, "J": J}

// Show writes a value as a term, with the given names for its variables.
func (g *Globals) Show(names []string, v *Value) string { return g.show(names, v, 0) }

func (g *Globals) arg(names []string, a Clo, p int) string {
	n := len(names)
	in := slices.Clone(names)
	for _, x := range a.Names {
		in = append(in, fresh(in, x))
	}
	s := g.show(in, a.At(g, variables(n, len(in))...), p)
	if len(a.Names) > 0 {
		s = strings.Join(in[n:], " ") + ". " + s
	}
	return s
}

func (g *Globals) show(names []string, v *Value, p int) string {
	paren := func(s string, at int) string {
		if p > at {
			return "(" + s + ")"
		}
		return s
	}
	for w, k := range words {
		if k == v.K {
			return w
		}
	}
	for w, k := range heads {
		if k == v.K {
			for _, a := range v.A {
				w += " " + g.arg(names, a, 3)
			}
			return paren(w, 2)
		}
	}
	for w, k := range kinds {
		if k == v.K {
			var s []string
			for _, a := range v.A {
				s = append(s, g.arg(names, a, 0))
			}
			return w + "(" + strings.Join(s, ", ") + ")"
		}
	}
	switch v.K {
	case Var:
		return names[v.I]
	case Lam:
		return paren("λ"+g.arg(names, v.A[0], 0), 0)
	case App:
		return paren(g.arg(names, v.A[0], 2)+" "+g.arg(names, v.A[1], 3), 2)
	case Pair:
		return "(" + g.arg(names, v.A[0], 0) + ", " + g.arg(names, v.A[1], 0) + ")"
	}
	sign, op := "Π", " → "
	if v.K == Sigma {
		sign, op = "Σ", " × "
	}
	x := v.A[1].Names[0]
	if x == "_" {
		in := append(slices.Clone(names), "_")
		return paren(g.arg(names, v.A[0], 1)+op+g.show(in, v.A[1].At(g, variable(len(names))), 0), 0)
	}
	x = fresh(names, x)
	in := append(slices.Clone(names), x)
	return paren(sign+"("+x+" : "+g.arg(names, v.A[0], 0)+"). "+g.show(in, v.A[1].At(g, variable(len(names))), 0), 0)
}

type parser struct {
	toks  []string
	scope []string
	defs  map[string]*def
}

func tokens(s string) []string {
	var out []string
	var w strings.Builder
	flush := func() {
		if w.Len() > 0 {
			out = append(out, w.String())
			w.Reset()
		}
	}
	for _, r := range s {
		switch {
		case unicode.IsSpace(r):
			flush()
		case strings.ContainsRune("(),.:λΠΣ→×", r):
			flush()
			out = append(out, string(r))
		default:
			w.WriteRune(r)
		}
	}
	flush()
	return append(out, "end")
}

func (c *Checker) parse(s string) (t *Term, err error) {
	defer func() {
		switch e := recover().(type) {
		case nil:
		case syntax:
			t, err = nil, fmt.Errorf("syntax: %s", string(e))
		default:
			panic(e)
		}
	}()
	p := &parser{toks: tokens(s), scope: slices.Clone(c.names), defs: c.g.defs}
	t = p.expr()
	p.want("end")
	return t, nil
}

type syntax string

func (p *parser) next() string { t := p.toks[0]; p.toks = p.toks[1:]; return t }

func (p *parser) want(t string) {
	if p.toks[0] != t {
		panic(syntax("found " + p.toks[0] + ", expected " + t))
	}
	if t != "end" {
		p.next()
	}
}

func (p *parser) until(t string) []string {
	var xs []string
	for p.toks[0] != t && p.toks[0] != "end" {
		xs = append(xs, p.next())
	}
	p.want(t)
	return xs
}

func (p *parser) body(xs []string, f func() *Term) Arg {
	n := len(p.scope)
	p.scope = append(p.scope, xs...)
	t := f()
	p.scope = p.scope[:n]
	return Arg{xs, t}
}

func (p *parser) expr() *Term {
	switch p.toks[0] {
	case "λ":
		p.next()
		return p.lambda(p.until("."))
	case "Π", "Σ":
		k := Pi
		if p.next() == "Σ" {
			k = Sigma
		}
		p.want("(")
		xs := p.until(":")
		start := p.toks
		p.expr()
		p.want(")")
		p.want(".")
		return p.quantify(k, xs, start, p.toks)
	}
	t := p.app()
	if op := p.toks[0]; op == "→" || op == "×" {
		p.next()
		k := Pi
		if op == "×" {
			k = Sigma
		}
		return &Term{K: k, A: []Arg{{T: t}, p.body([]string{"_"}, p.expr)}}
	}
	return t
}

func (p *parser) lambda(xs []string) *Term {
	if len(xs) == 0 {
		return p.expr()
	}
	return &Term{K: Lam, A: []Arg{p.body(xs[:1], func() *Term { return p.lambda(xs[1:]) })}}
}

// quantify reads Π(x y : A). B as Π(x : A). Π(y : A). B. The type A is
// read again for each variable, since its indices move.
func (p *parser) quantify(k Kind, xs, ty, rest []string) *Term {
	if len(xs) == 0 {
		p.toks = rest
		return p.expr()
	}
	p.toks = ty
	a := p.expr()
	return &Term{K: k, A: []Arg{{T: a}, p.body(xs[:1], func() *Term { return p.quantify(k, xs[1:], ty, rest) })}}
}

func (p *parser) app() *Term {
	var t *Term
	if k, ok := heads[p.toks[0]]; ok {
		n := 1
		if p.next() == "Id" {
			n = 3
		}
		t = &Term{K: k}
		for range n {
			t.A = append(t.A, Arg{T: p.atom()})
		}
	} else {
		t = p.atom()
	}
	for !strings.Contains("),.:→× end", p.toks[0]) {
		t = &Term{K: App, A: []Arg{{T: t}, {T: p.atom()}}}
	}
	return t
}

func (p *parser) atom() *Term {
	w := p.next()
	if k, ok := kinds[w]; ok {
		p.want("(")
		t := &Term{K: k}
		for i, n := range binders[w] {
			if i > 0 {
				p.want(",")
			}
			var xs []string
			if n > 0 {
				xs = p.until(".")
			}
			if len(xs) != n {
				panic(syntax(fmt.Sprintf("%s binds %d variables in argument %d", w, n, i+1)))
			}
			t.A = append(t.A, p.body(xs, p.expr))
		}
		p.want(")")
		return t
	}
	if w == "(" {
		t := p.expr()
		switch p.toks[0] {
		case ",":
			p.next()
			t = &Term{K: Pair, A: []Arg{{T: t}, {T: p.expr()}}}
		case ":":
			p.next()
			t = &Term{K: Ann, A: []Arg{{T: t}, {T: p.expr()}}}
		}
		p.want(")")
		return t
	}
	for i := len(p.scope) - 1; i >= 0; i-- {
		if p.scope[i] == w {
			return &Term{K: Var, I: len(p.scope) - 1 - i}
		}
	}
	if _, ok := p.defs[w]; ok {
		return &Term{K: Ref, N: w}
	}
	if k, ok := words[w]; ok {
		return &Term{K: k}
	}
	panic(syntax("unknown name " + w))
}
