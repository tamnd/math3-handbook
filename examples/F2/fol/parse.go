package fol

import (
	"fmt"
	"strings"
	"unicode"
)

// Tokens cuts a string into symbols. A word is a letter or a digit followed by letters, digits and primes, as x, y1,
// S, 0 or x'; each other symbol that is not a space is one symbol, as ( ) , ¬ ∧ ∨ → ↔ ⊥ ∀ ∃ = + · <. Spaces are
// skipped.
func Tokens(s string) []string {
	var out []string
	rs := []rune(s)
	for i := 0; i < len(rs); {
		r := rs[i]
		switch {
		case unicode.IsSpace(r):
			i++
		case unicode.IsLetter(r) || unicode.IsDigit(r):
			j := i + 1
			for j < len(rs) && (unicode.IsLetter(rs[j]) || unicode.IsDigit(rs[j]) || rs[j] == '\'' || rs[j] == '_') {
				j++
			}
			out = append(out, string(rs[i:j]))
			i = j
		default:
			out = append(out, string(r))
			i++
		}
	}
	return out
}

type parser struct {
	lang *Language
	toks []string
	pos  int
}

func (p *parser) peek() string {
	if p.pos == len(p.toks) {
		return ""
	}
	return p.toks[p.pos]
}

func (p *parser) next() string {
	t := p.peek()
	if t != "" {
		p.pos++
	}
	return t
}

func (p *parser) expect(t string) error {
	if got := p.next(); got != t {
		return fmt.Errorf("fol: %q expected at symbol %d, found %q", t, p.pos, got)
	}
	return nil
}

// isVar reports whether a word names a variable: it starts with a lower-case letter and is no symbol of the language.
func (p *parser) isVar(t string) bool {
	if t == "" || !unicode.IsLower([]rune(t)[0]) {
		return false
	}
	_, f := p.lang.Funcs[t]
	_, r := p.lang.Rels[t]
	return !f && !r
}

// term reads a term: a sum of products of simple terms, where + and · are the binary function symbols of the
// language that stand between their arguments, · binds more tightly than +, and both group to the left.
func (p *parser) term() (*Term, error) { return p.infixTerm(0) }

var levels = [][]string{{"+", "-"}, {"·", "*"}}

func (p *parser) infixTerm(level int) (*Term, error) {
	if level == len(levels) {
		return p.simpleTerm()
	}
	t, err := p.infixTerm(level + 1)
	if err != nil {
		return nil, err
	}
	for {
		op := p.peek()
		if ar, ok := p.lang.Funcs[op]; !ok || ar != 2 || !strings.Contains(strings.Join(levels[level], " "), op) {
			return t, nil
		}
		p.next()
		u, err := p.infixTerm(level + 1)
		if err != nil {
			return nil, err
		}
		t = F(op, t, u)
	}
}

func (p *parser) simpleTerm() (*Term, error) {
	t := p.next()
	switch {
	case t == "(":
		u, err := p.term()
		if err != nil {
			return nil, err
		}
		return u, p.expect(")")
	case p.isVar(t):
		return V(t), nil
	}
	ar, ok := p.lang.Funcs[t]
	if !ok {
		return nil, fmt.Errorf("fol: no term starts with %q", t)
	}
	if ar == 0 {
		return F(t), nil
	}
	args, err := p.args(ar)
	if err != nil {
		return nil, err
	}
	return F(t, args...), nil
}

// args reads (t1, ..., tn) with n terms.
func (p *parser) args(n int) ([]*Term, error) {
	if err := p.expect("("); err != nil {
		return nil, err
	}
	var out []*Term
	for i := 0; i < n; i++ {
		if i > 0 {
			if err := p.expect(","); err != nil {
				return nil, err
			}
		}
		t, err := p.term()
		if err != nil {
			return nil, err
		}
		out = append(out, t)
	}
	return out, p.expect(")")
}

// atom reads an atomic formula: ⊥, R(t1, ..., tn), t1 = t2, or t1 R t2 for a binary relation symbol R that is not a
// word, as x < y.
func (p *parser) atom() (*Formula, error) {
	t := p.peek()
	if t == "⊥" {
		p.next()
		return Falsum(), nil
	}
	if ar, ok := p.lang.Rels[t]; ok && startsWord(t) {
		p.next()
		if ar == 0 {
			return R(t), nil
		}
		args, err := p.args(ar)
		if err != nil {
			return nil, err
		}
		return R(t, args...), nil
	}
	a, err := p.term()
	if err != nil {
		return nil, err
	}
	rel := p.next()
	if rel != "=" {
		if ar, ok := p.lang.Rels[rel]; !ok || ar != 2 {
			return nil, fmt.Errorf("fol: = or a binary relation symbol expected at symbol %d, found %q", p.pos, rel)
		}
	}
	b, err := p.term()
	if err != nil {
		return nil, err
	}
	if rel == "=" {
		return Equals(a, b), nil
	}
	return R(rel, a, b), nil
}

// formula reads a formula. ¬ and the quantifiers apply to the shortest formula after them, a binary connective needs
// its pair of parentheses, and extra parentheses around a formula are allowed, as in ∀x ∃y (x < y).
func (p *parser) formula() (*Formula, error) {
	switch t := p.peek(); t {
	case "¬":
		p.next()
		a, err := p.formula()
		if err != nil {
			return nil, err
		}
		return Neg(a), nil
	case "∀", "∃":
		p.next()
		x := p.next()
		if !p.isVar(x) {
			return nil, fmt.Errorf("fol: a variable expected after %s, found %q", t, x)
		}
		a, err := p.formula()
		if err != nil {
			return nil, err
		}
		if t == "∀" {
			return Forall(x, a), nil
		}
		return Exists(x, a), nil
	case "(":
		start := p.pos
		if f, err := p.atom(); err == nil { // a term in parentheses, as in (x + y) = z
			return f, nil
		}
		p.pos = start + 1
		a, err := p.formula()
		if err != nil {
			return nil, err
		}
		if p.peek() == ")" { // extra parentheses
			p.next()
			return a, nil
		}
		k, ok := binary[p.next()]
		if !ok {
			return nil, fmt.Errorf("fol: a binary connective expected at symbol %d", p.pos)
		}
		b, err := p.formula()
		if err != nil {
			return nil, err
		}
		return Binary(k, a, b), p.expect(")")
	}
	return p.atom()
}

// Parse reads a formula of the language. The outer parentheses of a binary connective may be left out, as in
// x < y → ∃z (x < z).
func (l *Language) Parse(s string) (*Formula, error) {
	for _, text := range []string{s, "(" + s + ")"} {
		p := &parser{lang: l, toks: Tokens(text)}
		f, err := p.formula()
		if err == nil && p.pos == len(p.toks) {
			return f, nil
		}
		if err == nil {
			err = fmt.Errorf("fol: symbols are left after the formula, from symbol %d", p.pos+1)
		}
		if text != s {
			return nil, err
		}
	}
	return nil, nil
}

// ParseTerm reads a term of the language.
func (l *Language) ParseTerm(s string) (*Term, error) {
	p := &parser{lang: l, toks: Tokens(s)}
	t, err := p.term()
	if err == nil && p.pos != len(p.toks) {
		err = fmt.Errorf("fol: symbols are left after the term, from symbol %d", p.pos+1)
	}
	return t, err
}

// MustParse is Parse for formulas in programs and tests; it panics on a string that is not a formula.
func (l *Language) MustParse(s string) *Formula {
	f, err := l.Parse(s)
	if err != nil {
		panic(err)
	}
	return f
}

// MustParseTerm is ParseTerm that panics on a string that is not a term.
func (l *Language) MustParseTerm(s string) *Term {
	t, err := l.ParseTerm(s)
	if err != nil {
		panic(err)
	}
	return t
}
