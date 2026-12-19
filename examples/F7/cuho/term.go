package cuho

import (
	"fmt"
	"strings"
	"unicode"
)

// Kind is the kind of a proof term.
type Kind int

// The kinds of proof terms: x, λx:A.M, M N, ⟨M, N⟩, fst M, snd M, inl[B] M, inr[A] M,
// case M of inl x ⇒ N | inr y ⇒ P and abort[A] M.
const (
	Var Kind = iota
	Lam
	App
	Pair
	Fst
	Snd
	Inl
	Inr
	Case
	Abort
)

// A Term is a proof term in the style of Church. X is the name of a Var, the variable of a Lam, or the variable of
// the inl branch of a Case, and Y the variable of its inr branch. T is the type of the variable of a Lam, the other
// half of the sum of an Inl or Inr, and the type of an Abort. M, N and P are the parts.
type Term struct {
	Kind    Kind
	X, Y    string
	T       *Prop
	M, N, P *Term
}

func Va(x string) *Term                   { return &Term{Kind: Var, X: x} }
func La(x string, a *Prop, m *Term) *Term { return &Term{Kind: Lam, X: x, T: a, M: m} }
func Ap(m, n *Term) *Term                 { return &Term{Kind: App, M: m, N: n} }

// String writes a term: application groups to the left; fst, snd, inl, inr and abort take an atomic argument, so
// that fst x y is (fst x) y; and the body of λ and the branches of case go as far to the right as they can.
func (m *Term) String() string {
	switch m.Kind {
	case Var:
		return m.X
	case Lam:
		return "λ" + m.X + ":" + m.T.String() + "." + m.M.String()
	case App:
		f := m.M.String()
		if m.M.Kind == Lam || m.M.Kind == Case {
			f = "(" + f + ")"
		}
		return f + " " + arg(m.N)
	case Pair:
		return "⟨" + m.M.String() + ", " + m.N.String() + "⟩"
	case Fst:
		return "fst " + arg(m.M)
	case Snd:
		return "snd " + arg(m.M)
	case Inl:
		return "inl[" + m.T.String() + "] " + arg(m.M)
	case Inr:
		return "inr[" + m.T.String() + "] " + arg(m.M)
	case Abort:
		return "abort[" + m.T.String() + "] " + arg(m.M)
	}
	c := m.M.String()
	if m.M.Kind == Lam || m.M.Kind == Case {
		c = "(" + c + ")"
	}
	n := m.N.String()
	if endsInCase(m.N) {
		n = "(" + n + ")"
	}
	return "case " + c + " of inl " + m.X + " ⇒ " + n + " | inr " + m.Y + " ⇒ " + m.P.String()
}

// endsInCase reports whether a case reaches the right end of m when String writes it; such an m needs parentheses
// as the first branch of a case, or its | would end the inner case.
func endsInCase(m *Term) bool {
	switch m.Kind {
	case Case:
		return true
	case Lam:
		return endsInCase(m.M)
	}
	return false
}

func arg(m *Term) string {
	if m.Kind == Var || m.Kind == Pair {
		return m.String()
	}
	return "(" + m.String() + ")"
}

// Parse reads a term in the form that String writes, with \ for λ, -> for → and => for ⇒.
func Parse(src string) (*Term, error) {
	r := strings.NewReplacer("\\", "λ", "->", "→", "=>", "⇒", "<", "⟨", ">", "⟩")
	p := &tparser{s: []rune(r.Replace(src))}
	m, err := p.term()
	if err != nil {
		return nil, err
	}
	p.space()
	if p.i < len(p.s) {
		return nil, fmt.Errorf("unexpected %q", string(p.s[p.i:]))
	}
	return m, nil
}

// MustParse is Parse for terms in programs and tests.
func MustParse(src string) *Term {
	m, err := Parse(src)
	if err != nil {
		panic(err)
	}
	return m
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

func (p *tparser) word(w string) bool {
	p.space()
	r := []rune(w)
	if p.i+len(r) > len(p.s) || string(p.s[p.i:p.i+len(r)]) != w {
		return false
	}
	if r[len(r)-1] < 128 && unicode.IsLetter(r[len(r)-1]) && p.i+len(r) < len(p.s) && isName(p.s[p.i+len(r)]) {
		return false
	}
	p.i += len(r)
	return true
}

func isName(c rune) bool { return unicode.IsLetter(c) || unicode.IsDigit(c) || c == '\'' }

func (p *tparser) expect(w string) error {
	if !p.word(w) {
		return fmt.Errorf("expected %q at %d", w, p.i)
	}
	return nil
}

// propUntil reads a formula up to the first rune stop outside parentheses.
func (p *tparser) propUntil(stop rune) (*Prop, error) {
	p.space()
	j, depth := p.i, 0
	for j < len(p.s) && (p.s[j] != stop || depth > 0) {
		if p.s[j] == '(' {
			depth++
		} else if p.s[j] == ')' {
			depth--
		}
		j++
	}
	a, err := ParseProp(string(p.s[p.i:j]))
	p.i = j
	return a, err
}

func (p *tparser) name() (string, error) {
	p.space()
	j := p.i
	for j < len(p.s) && isName(p.s[j]) {
		j++
	}
	if j == p.i {
		return "", fmt.Errorf("expected a variable at %d", p.i)
	}
	x := string(p.s[p.i:j])
	p.i = j
	return x, nil
}

func (p *tparser) stop() bool {
	p.space()
	if p.i >= len(p.s) {
		return true
	}
	c := p.s[p.i]
	return c == ')' || c == ',' || c == '⟩' || c == '|' || p.word("of") && p.back(2)
}

func (p *tparser) back(n int) bool { p.i -= n; return true }

func (p *tparser) term() (*Term, error) {
	var m *Term
	for !p.stop() {
		var a *Term
		var err error
		last := true
		switch {
		case p.word("λ"):
			a, err = p.lambda()
		case p.word("case"):
			a, err = p.caseOf()
		default:
			a, err = p.prefix()
			last = false
		}
		if err != nil {
			return nil, err
		}
		if m == nil {
			m = a
		} else {
			m = Ap(m, a)
		}
		if last {
			break
		}
	}
	if m == nil {
		return nil, fmt.Errorf("expected a term at %d", p.i)
	}
	return m, nil
}

func (p *tparser) lambda() (*Term, error) {
	x, err := p.name()
	if err != nil {
		return nil, err
	}
	if err := p.expect(":"); err != nil {
		return nil, err
	}
	a, err := p.propUntil('.')
	if err != nil {
		return nil, err
	}
	if err := p.expect("."); err != nil {
		return nil, err
	}
	m, err := p.term()
	if err != nil {
		return nil, err
	}
	return La(x, a, m), nil
}

func (p *tparser) caseOf() (*Term, error) {
	m, err := p.term()
	if err != nil {
		return nil, err
	}
	out := &Term{Kind: Case, M: m}
	if err := p.expect("of"); err != nil {
		return nil, err
	}
	for k, side := range []string{"inl", "inr"} {
		if k == 1 {
			if err := p.expect("|"); err != nil {
				return nil, err
			}
		}
		if err := p.expect(side); err != nil {
			return nil, err
		}
		x, err := p.name()
		if err != nil {
			return nil, err
		}
		if err := p.expect("⇒"); err != nil {
			return nil, err
		}
		n, err := p.term()
		if err != nil {
			return nil, err
		}
		if k == 0 {
			out.X, out.N = x, n
		} else {
			out.Y, out.P = x, n
		}
	}
	return out, nil
}

// prefix reads an atom, or fst, snd, inl, inr or abort with its atomic argument.
func (p *tparser) prefix() (*Term, error) {
	for _, w := range []string{"fst", "snd"} {
		if p.word(w) {
			a, err := p.atom()
			if err != nil {
				return nil, err
			}
			return &Term{Kind: map[string]Kind{"fst": Fst, "snd": Snd}[w], M: a}, nil
		}
	}
	for _, w := range []string{"inl", "inr", "abort"} {
		if p.word(w) {
			if err := p.expect("["); err != nil {
				return nil, err
			}
			t, err := p.propUntil(']')
			if err != nil {
				return nil, err
			}
			if err := p.expect("]"); err != nil {
				return nil, err
			}
			a, err := p.atom()
			if err != nil {
				return nil, err
			}
			return &Term{Kind: map[string]Kind{"inl": Inl, "inr": Inr, "abort": Abort}[w], T: t, M: a}, nil
		}
	}
	return p.atom()
}

func (p *tparser) atom() (*Term, error) {
	switch {
	case p.word("("):
		m, err := p.term()
		if err != nil {
			return nil, err
		}
		return m, p.expect(")")
	case p.word("⟨"):
		m, err := p.term()
		if err != nil {
			return nil, err
		}
		if err := p.expect(","); err != nil {
			return nil, err
		}
		n, err := p.term()
		if err != nil {
			return nil, err
		}
		return &Term{Kind: Pair, M: m, N: n}, p.expect("⟩")
	}
	x, err := p.name()
	if err != nil {
		return nil, err
	}
	return Va(x), nil
}
