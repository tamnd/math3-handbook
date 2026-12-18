// Package ulc is the untyped λ-calculus of F7 Type Theory, Chapter 1.
//
// A term has two forms. A Named term writes each variable with a name, as the
// text does: λx.xx. A Term writes each bound variable as a de Bruijn index,
// the number of λs between the variable and the λ that binds it, so that
// λx.xx is λ.0 0. Free variables keep their names in both forms. Parse reads
// the named form, ToIndex and ToNamed translate between the forms, and the
// other files of the package substitute, reduce and develop terms with
// indices. The later packages of F7 import this one.
//
// The text prints the regions between a line "// region <name>" and the next
// line "// endregion".
package ulc

import (
	"fmt"
	"strings"
	"unicode"
)

// Kind is the kind of a node of a term.
type Kind int

// The kinds of nodes. Free occurs only in a Term, for a free variable.
const (
	Var Kind = iota
	Lam
	App
	Free
)

// Named is a term with names: a variable x, an abstraction λx.M or an
// application M N.
type Named struct {
	Kind     Kind // Var, Lam or App
	Name     string
	Body     *Named // of Lam
	Fun, Arg *Named // of App
}

// NVar, NLam and NApp make named terms.
func NVar(x string) *Named           { return &Named{Kind: Var, Name: x} }
func NLam(x string, m *Named) *Named { return &Named{Kind: Lam, Name: x, Body: m} }
func NApp(m, n *Named) *Named        { return &Named{Kind: App, Fun: m, Arg: n} }

// Term is a term with de Bruijn indices: a bound variable with its index, a
// free variable with its name, an abstraction λ.M or an application M N. The
// name of a bound variable or of an abstraction is only a hint for printing.
type Term struct {
	Kind     Kind
	Index    int    // of Var
	Name     string // of Free; the hint of Var and Lam
	Body     *Term  // of Lam
	Fun, Arg *Term  // of App
}

// V, F, L and A make terms with indices: the bound variable with index i, the
// free variable x, the abstraction λ.M and the application M N.
func V(i int) *Term              { return &Term{Kind: Var, Index: i} }
func F(x string) *Term           { return &Term{Kind: Free, Name: x} }
func L(m *Term) *Term            { return &Term{Kind: Lam, Body: m} }
func A(m, n *Term) *Term         { return &Term{Kind: App, Fun: m, Arg: n} }
func LN(x string, m *Term) *Term { return &Term{Kind: Lam, Name: x, Body: m} }

// Equal says whether two terms with indices are equal. Names are hints and do
// not count, so Equal is α-equivalence of the named terms.
func Equal(m, n *Term) bool {
	if m.Kind != n.Kind {
		return false
	}
	switch m.Kind {
	case Var:
		return m.Index == n.Index
	case Free:
		return m.Name == n.Name
	case Lam:
		return Equal(m.Body, n.Body)
	}
	return Equal(m.Fun, n.Fun) && Equal(m.Arg, n.Arg)
}

// Size is the number of nodes of a term: 1 for a variable, 1 more than the
// body for an abstraction, and 1 more than the two parts for an application.
func Size(m *Term) int {
	switch m.Kind {
	case Lam:
		return 1 + Size(m.Body)
	case App:
		return 1 + Size(m.Fun) + Size(m.Arg)
	}
	return 1
}

// Key is a string that is the same for two terms exactly when they are Equal.
func Key(m *Term) string {
	switch m.Kind {
	case Var:
		return fmt.Sprint(m.Index)
	case Free:
		return m.Name
	case Lam:
		return "λ" + Key(m.Body)
	}
	return "(" + Key(m.Fun) + " " + Key(m.Arg) + ")"
}

// Combinators are the names that Parse expands. A name of a combinator starts
// with a capital letter or is ω or Ω.
var Combinators = map[string]string{
	"I": "λx.x",
	"K": "λx.λy.x",
	"S": "λx.λy.λz.xz(yz)",
	"B": "λx.λy.λz.x(yz)",
	"ω": "λx.xx",
	"Ω": "(λx.xx)(λx.xx)",
	"Y": "λf.(λx.f(xx))(λx.f(xx))",
}

// Parse reads a named term. A variable is one small Latin letter, with digits
// or primes after it, so that xy is the application of x to y. λ (or \) starts
// an abstraction whose body goes as far to the right as it can, λxy.M is
// λx.λy.M, application goes to the left, and the names of Combinators stand
// for their terms.
func Parse(src string) (*Named, error) {
	p := &parser{s: []rune(src)}
	m, err := p.term()
	if err != nil {
		return nil, err
	}
	p.space()
	if p.i < len(p.s) {
		return nil, fmt.Errorf("unexpected %q at %d", string(p.s[p.i]), p.i)
	}
	return m, nil
}

// MustParse is Parse for terms that the program writes itself.
func MustParse(src string) *Named {
	m, err := Parse(src)
	if err != nil {
		panic(err)
	}
	return m
}

// P parses a named term and translates it to indices.
func P(src string) *Term { return ToIndex(MustParse(src)) }

type parser struct {
	s []rune
	i int
}

func (p *parser) space() {
	for p.i < len(p.s) && unicode.IsSpace(p.s[p.i]) {
		p.i++
	}
}

func (p *parser) term() (*Named, error) {
	var m *Named
	for {
		p.space()
		if p.i >= len(p.s) || p.s[p.i] == ')' {
			break
		}
		var a *Named
		var err error
		c := p.s[p.i]
		lam := c == 'λ' || c == '\\'
		if lam {
			a, err = p.lambda()
		} else {
			a, err = p.atom()
		}
		if err != nil {
			return nil, err
		}
		if m == nil {
			m = a
		} else {
			m = NApp(m, a)
		}
		if lam { // the body of λ took the rest
			break
		}
	}
	if m == nil {
		return nil, fmt.Errorf("missing term at %d", p.i)
	}
	return m, nil
}

func (p *parser) lambda() (*Named, error) {
	p.i++
	var xs []string
	for {
		p.space()
		if p.i < len(p.s) && p.s[p.i] == '.' {
			p.i++
			break
		}
		x, ok := p.name()
		if !ok {
			return nil, fmt.Errorf("expected a variable or a dot at %d", p.i)
		}
		xs = append(xs, x)
	}
	if len(xs) == 0 {
		return nil, fmt.Errorf("λ without a variable at %d", p.i)
	}
	m, err := p.term()
	if err != nil {
		return nil, err
	}
	for k := len(xs) - 1; k >= 0; k-- {
		m = NLam(xs[k], m)
	}
	return m, nil
}

func (p *parser) name() (string, bool) {
	if p.i >= len(p.s) || p.s[p.i] < 'a' || p.s[p.i] > 'z' {
		return "", false
	}
	j := p.i + 1
	for j < len(p.s) && (unicode.IsDigit(p.s[j]) || p.s[j] == '\'') {
		j++
	}
	x := string(p.s[p.i:j])
	p.i = j
	return x, true
}

func (p *parser) atom() (*Named, error) {
	c := p.s[p.i]
	switch {
	case c == '(':
		p.i++
		m, err := p.term()
		if err != nil {
			return nil, err
		}
		if p.i >= len(p.s) || p.s[p.i] != ')' {
			return nil, fmt.Errorf("missing ) at %d", p.i)
		}
		p.i++
		return m, nil
	case unicode.IsUpper(c) || c == 'ω' || c == 'Ω':
		j := p.i + 1
		for j < len(p.s) && (unicode.IsDigit(p.s[j]) || p.s[j] == '\'') {
			j++
		}
		name := string(p.s[p.i:j])
		src, ok := Combinators[name]
		if !ok {
			return nil, fmt.Errorf("unknown combinator %s", name)
		}
		p.i = j
		return Parse(src)
	}
	x, ok := p.name()
	if !ok {
		return nil, fmt.Errorf("unexpected %q at %d", string(c), p.i)
	}
	return NVar(x), nil
}

// String prints a named term with the fewest brackets: the body of λ goes to
// the right, application goes to the left.
func (m *Named) String() string {
	var b strings.Builder
	writeNamed(&b, m)
	return b.String()
}

func writeNamed(b *strings.Builder, m *Named) {
	switch m.Kind {
	case Var:
		b.WriteString(m.Name)
	case Lam:
		b.WriteString("λ" + m.Name + ".")
		writeNamed(b, m.Body)
	case App:
		if m.Fun.Kind == Lam {
			b.WriteString("(")
			writeNamed(b, m.Fun)
			b.WriteString(")")
		} else {
			writeNamed(b, m.Fun)
		}
		if m.Arg.Kind != Var {
			b.WriteString("(")
			writeNamed(b, m.Arg)
			b.WriteString(")")
		} else {
			writeNamed(b, m.Arg)
		}
	}
}

// String prints a term with indices, as λ.0 0 for λx.xx.
func (m *Term) String() string {
	switch m.Kind {
	case Var:
		return fmt.Sprint(m.Index)
	case Free:
		return m.Name
	case Lam:
		return "λ." + m.Body.String()
	}
	f, a := m.Fun.String(), m.Arg.String()
	if m.Fun.Kind == Lam {
		f = "(" + f + ")"
	}
	if m.Arg.Kind == Lam || m.Arg.Kind == App {
		a = "(" + a + ")"
	}
	return f + " " + a
}

// FreeNames lists the free variables of a named term, in the order of their
// first occurrence.
func FreeNames(m *Named) []string {
	var out []string
	seen := map[string]bool{}
	var walk func(m *Named, bound []string)
	walk = func(m *Named, bound []string) {
		switch m.Kind {
		case Var:
			for _, y := range bound {
				if y == m.Name {
					return
				}
			}
			if !seen[m.Name] {
				seen[m.Name] = true
				out = append(out, m.Name)
			}
		case Lam:
			walk(m.Body, append(bound[:len(bound):len(bound)], m.Name))
		case App:
			walk(m.Fun, bound)
			walk(m.Arg, bound)
		}
	}
	walk(m, nil)
	return out
}

// region toindex
// ToIndex translates a named term to indices. A variable bound by the k-th
// enclosing λ, counted from 0 at the nearest, gets the index k; a free
// variable keeps its name.
func ToIndex(m *Named) *Term { return toIndex(m, nil) }

func toIndex(m *Named, env []string) *Term {
	switch m.Kind {
	case Var:
		for k := len(env) - 1; k >= 0; k-- {
			if env[k] == m.Name {
				return &Term{Kind: Var, Index: len(env) - 1 - k, Name: m.Name}
			}
		}
		return F(m.Name)
	case Lam:
		return LN(m.Name, toIndex(m.Body, append(env[:len(env):len(env)], m.Name)))
	}
	return A(toIndex(m.Fun, env), toIndex(m.Arg, env))
}

// endregion

// region tonamed
// ToNamed translates a term with indices back to names. Each λ takes its hint
// (or x when it has none), with primes added until the name differs from
// every name that the body uses for another variable, free or bound
// outside. So no variable is captured, and ToIndex(ToNamed(m)) equals m.
func ToNamed(m *Term) *Named { return toNamed(m, nil) }

func toNamed(m *Term, env []string) *Named {
	switch m.Kind {
	case Var:
		if m.Index >= len(env) {
			panic(fmt.Sprintf("loose index %d", m.Index))
		}
		return NVar(env[len(env)-1-m.Index])
	case Free:
		return NVar(m.Name)
	case Lam:
		x := m.Name
		if x == "" {
			x = "x"
		}
		used := outside(m.Body, 0, env)
		for used[x] {
			x += "'"
		}
		return NLam(x, toNamed(m.Body, append(env[:len(env):len(env)], x)))
	}
	return NApp(toNamed(m.Fun, env), toNamed(m.Arg, env))
}

// outside gives the names that the body of a λ at depth d prints for the
// variables it does not bind itself.
func outside(m *Term, d int, env []string) map[string]bool {
	out := map[string]bool{}
	var walk func(m *Term, d int)
	walk = func(m *Term, d int) {
		switch m.Kind {
		case Var:
			if k := m.Index - d - 1; k >= 0 && k < len(env) {
				out[env[len(env)-1-k]] = true
			}
		case Free:
			out[m.Name] = true
		case Lam:
			walk(m.Body, d+1)
		case App:
			walk(m.Fun, d)
			walk(m.Arg, d)
		}
	}
	walk(m, d)
	return out
}

// endregion

// Show prints a term with indices in named form.
func Show(m *Term) string { return ToNamed(m).String() }
