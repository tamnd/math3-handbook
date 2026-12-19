package sysf

import (
	"fmt"
	"strings"
	"unicode"
)

// Kind is the kind of a node of a term.
type Kind int

// The kinds of terms: x, λx:A.M, M N, ΛX.M, M [A], and a name of the library
// of encodings (Defs), which stands for its body.
const (
	Var Kind = iota
	Lam
	App
	TLam
	TApp
	Const
)

// Term is a term of System F in the style of Church.
type Term struct {
	Kind Kind
	Name string // of Var, Lam, TLam and Const
	Ann  *Type  // the type of the variable of Lam; the argument of TApp
	M, N *Term  // the body of Lam, TLam and Const; M N of App; M of TApp
}

// Va, La, Ap, TL and TA build terms.
func Va(x string) *Term                   { return &Term{Kind: Var, Name: x} }
func La(x string, a *Type, m *Term) *Term { return &Term{Kind: Lam, Name: x, Ann: a, M: m} }
func Ap(m, n *Term) *Term                 { return &Term{Kind: App, M: m, N: n} }
func TL(x string, m *Term) *Term          { return &Term{Kind: TLam, Name: x, M: m} }
func TA(m *Term, a *Type) *Term           { return &Term{Kind: TApp, M: m, Ann: a} }

// String prints a term with the fewest brackets: the body of λ and Λ goes as
// far to the right as it can, and application goes to the left.
func (m *Term) String() string {
	switch m.Kind {
	case Var, Const:
		return m.Name
	case Lam:
		return "λ" + m.Name + ":" + part(m.Ann, 1) + "." + m.M.String()
	case TLam:
		return "Λ" + m.Name + "." + m.M.String()
	case TApp:
		return head(m.M) + " [" + m.Ann.String() + "]"
	}
	n := m.N.String()
	if m.N.Kind == App || m.N.Kind == TApp || m.N.Kind == Lam || m.N.Kind == TLam {
		n = "(" + n + ")"
	}
	return head(m.M) + " " + n
}

func head(m *Term) string {
	if m.Kind == Lam || m.Kind == TLam {
		return "(" + m.String() + ")"
	}
	return m.String()
}

// Parse reads a term. Type variables begin with a capital letter, term
// variables with a small letter; λ, Λ and ∀ may be written \, /\ and forall.
// A type application is written M [A]. The names Bool, Nat, A × B, A + B and
// List A stand for their encodings, and the names of Defs and the numerals
// 0, 1, 2, ... for their terms, unless a binder of the term uses the name.
func Parse(src string) (*Term, error) {
	p := &parser{src: []rune(src)}
	m, err := p.term(nil)
	if err != nil {
		return nil, err
	}
	if p.space(); p.i < len(p.src) {
		return nil, fmt.Errorf("unexpected %q at %d", string(p.src[p.i]), p.i)
	}
	return m, nil
}

// MustParse is Parse for sources that are known to be good.
func MustParse(src string) *Term {
	m, err := Parse(src)
	if err != nil {
		panic(fmt.Sprintf("%s: %v", src, err))
	}
	return m
}

// ParseType reads a type.
func ParseType(src string) (*Type, error) {
	p := &parser{src: []rune(src)}
	a, err := p.typ(nil)
	if err != nil {
		return nil, err
	}
	if p.space(); p.i < len(p.src) {
		return nil, fmt.Errorf("unexpected %q at %d", string(p.src[p.i]), p.i)
	}
	return a, nil
}

type parser struct {
	src []rune
	i   int
}

func (p *parser) space() {
	for p.i < len(p.src) && unicode.IsSpace(p.src[p.i]) {
		p.i++
	}
}

func (p *parser) word(ws ...string) bool {
	p.space()
	for _, w := range ws {
		r := []rune(w)
		if p.i+len(r) <= len(p.src) && string(p.src[p.i:p.i+len(r)]) == w {
			p.i += len(r)
			return true
		}
	}
	return false
}

func (p *parser) expect(w string) error {
	if !p.word(w) {
		return fmt.Errorf("expected %q at %d", w, p.i)
	}
	return nil
}

func (p *parser) name() (string, bool) {
	p.space()
	j := p.i
	for p.i < len(p.src) && (unicode.IsLetter(p.src[p.i]) || unicode.IsDigit(p.src[p.i]) ||
		p.src[p.i] == '_' || p.src[p.i] == '′') && !strings.ContainsRune("λΛ∀", p.src[p.i]) {
		p.i++
	}
	return string(p.src[j:p.i]), p.i > j
}

func (p *parser) peekName() string {
	j := p.i
	x, _ := p.name()
	p.i = j
	return x
}

// typ reads A → B, with → to the right; tvs are the bound type variables.
func (p *parser) typ(tvs []string) (*Type, error) {
	if p.word("∀", "forall") {
		x, ok := p.name()
		if !ok {
			return nil, fmt.Errorf("expected a type variable at %d", p.i)
		}
		if err := p.expect("."); err != nil {
			return nil, err
		}
		a, err := p.typ(append(tvs, x))
		if err != nil {
			return nil, err
		}
		return All(x, a), nil
	}
	a, err := p.sum(tvs)
	if err != nil {
		return nil, err
	}
	if p.word("→", "->") {
		b, err := p.typ(tvs)
		if err != nil {
			return nil, err
		}
		return Fn(a, b), nil
	}
	return a, nil
}

func (p *parser) sum(tvs []string) (*Type, error) {
	a, err := p.prod(tvs)
	for err == nil && p.word("+") {
		var b *Type
		if b, err = p.prod(tvs); err == nil {
			a = SumT(a, b)
		}
	}
	return a, err
}

func (p *parser) prod(tvs []string) (*Type, error) {
	a, err := p.atomType(tvs)
	for err == nil && p.word("×", "*") {
		var b *Type
		if b, err = p.atomType(tvs); err == nil {
			a = ProdT(a, b)
		}
	}
	return a, err
}

func (p *parser) atomType(tvs []string) (*Type, error) {
	if p.word("(") {
		a, err := p.typ(tvs)
		if err != nil {
			return nil, err
		}
		return a, p.expect(")")
	}
	x, ok := p.name()
	if !ok || !unicode.IsUpper([]rune(x)[0]) {
		return nil, fmt.Errorf("expected a type at %d", p.i)
	}
	if lastIndex(tvs, x) < 0 {
		switch x {
		case "Bool":
			return BoolT(), nil
		case "Nat":
			return NatT(), nil
		case "List":
			a, err := p.atomType(tvs)
			if err != nil {
				return nil, err
			}
			return ListT(a), nil
		}
	}
	return TV(x), nil
}

// term reads an application or a binder; vs are the bound names, of terms and
// of types.
func (p *parser) term(vs []string) (*Term, error) {
	if p.word("λ", `\`) {
		x, ok := p.name()
		if !ok {
			return nil, fmt.Errorf("expected a variable at %d", p.i)
		}
		if err := p.expect(":"); err != nil {
			return nil, err
		}
		a, err := p.typeBefore('.', vs)
		if err != nil {
			return nil, err
		}
		m, err := p.term(append(vs, x))
		if err != nil {
			return nil, err
		}
		return La(x, a, m), nil
	}
	if p.word("Λ", "/\\") {
		x, ok := p.name()
		if !ok {
			return nil, fmt.Errorf("expected a type variable at %d", p.i)
		}
		if err := p.expect("."); err != nil {
			return nil, err
		}
		m, err := p.term(append(vs, x))
		if err != nil {
			return nil, err
		}
		return TL(x, m), nil
	}
	m, err := p.atom(vs)
	if err != nil {
		return nil, err
	}
	for {
		p.space()
		switch {
		case p.i >= len(p.src) || strings.ContainsRune(")].", p.src[p.i]):
			return m, nil
		case p.word("["):
			a, err := p.typ(vs)
			if err != nil {
				return nil, err
			}
			if err := p.expect("]"); err != nil {
				return nil, err
			}
			m = TA(m, a)
		case p.src[p.i] == 'λ' || p.src[p.i] == '\\' || p.src[p.i] == 'Λ':
			n, err := p.term(vs)
			if err != nil {
				return nil, err
			}
			return Ap(m, n), nil
		default:
			n, err := p.atom(vs)
			if err != nil {
				return nil, err
			}
			m = Ap(m, n)
		}
	}
}

// typeBefore reads the type of a λ up to the dot that ends it.
func (p *parser) typeBefore(end rune, vs []string) (*Type, error) {
	a, err := p.typ(vs)
	if err != nil {
		return nil, err
	}
	return a, p.expect(string(end))
}

func (p *parser) atom(vs []string) (*Term, error) {
	if p.word("(") {
		m, err := p.term(vs)
		if err != nil {
			return nil, err
		}
		return m, p.expect(")")
	}
	x, ok := p.name()
	if !ok {
		if p.i < len(p.src) {
			return nil, fmt.Errorf("unexpected %q at %d", string(p.src[p.i]), p.i)
		}
		return nil, fmt.Errorf("unexpected end")
	}
	if lastIndex(vs, x) >= 0 {
		return Va(x), nil
	}
	if d, ok := Lookup(x); ok {
		return d, nil
	}
	return Va(x), nil
}
