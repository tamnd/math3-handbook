package stlc

import (
	"fmt"
	"strings"
	"unicode"
)

// Kind is the kind of a term in the style of Church.
type Kind int

// The kinds of terms: x, λx:A.M, M N, ⟨M, N⟩, fst M, snd M, inl_B M,
// inr_A M and case M of inl x ⇒ N₁ | inr y ⇒ N₂.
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
)

// Term is a term in the style of Church: each bound variable carries its
// type, and inl and inr carry the other half of their sum.
type Term struct {
	Kind   Kind
	Name   string // of Var; the variable of Lam; the variable of the inl branch of Case
	Name2  string // the variable of the inr branch of Case
	Ann    *Type  // the type of the variable of Lam; the other half of Inl and Inr
	M, N   *Term  // the parts: body of Lam; function and argument; pair; subject of Fst, Snd, Inl, Inr, Case
	N1, N2 *Term  // the branches of Case
}

// Binding is a variable with its type, an entry of a typing context.
type Binding struct {
	Name string
	Type *Type
}

// Context is a typing context x₁:A₁, ..., xₙ:Aₙ. A later entry hides an
// earlier one with the same name.
type Context []Binding

func (g Context) lookup(x string) (*Type, bool) {
	for k := len(g) - 1; k >= 0; k-- {
		if g[k].Name == x {
			return g[k].Type, true
		}
	}
	return nil, false
}

func (g Context) extend(x string, a *Type) Context {
	h := make(Context, len(g), len(g)+1)
	copy(h, g)
	return append(h, Binding{x, a})
}

func (g Context) String() string {
	parts := make([]string, len(g))
	for k, b := range g {
		parts[k] = b.Name + ":" + b.Type.String()
	}
	return strings.Join(parts, ", ")
}

// Deriv is a typing derivation: the rule of its last step, the judgement
// Γ ⊢ M : A that it ends with, and the derivations of its premises.
type Deriv struct {
	Rule     string
	Ctx      Context
	Term     *Term
	Type     *Type
	Premises []*Deriv
}

// region stlc-check
// Check finds the type of m in the context g and returns its derivation, or
// an error that names the first rule that cannot be applied.
func Check(g Context, m *Term) (*Deriv, error) {
	d := &Deriv{Ctx: g, Term: m}
	switch m.Kind {
	case Var:
		a, ok := g.lookup(m.Name)
		if !ok {
			return nil, fmt.Errorf("(var) %s is not in the context", m.Name)
		}
		d.Rule, d.Type = "var", a
	case Lam:
		p, err := Check(g.extend(m.Name, m.Ann), m.M)
		if err != nil {
			return nil, err
		}
		d.Rule, d.Type, d.Premises = "→I", Fn(m.Ann, p.Type), []*Deriv{p}
	case App:
		p, err := Check(g, m.M)
		if err != nil {
			return nil, err
		}
		q, err := Check(g, m.N)
		if err != nil {
			return nil, err
		}
		if p.Type.Kind != Arrow {
			return nil, fmt.Errorf("(→E) %s has type %s, not a function type", m.M, p.Type)
		}
		if !TEqual(p.Type.L, q.Type) {
			return nil, fmt.Errorf("(→E) %s needs an argument of type %s, but %s has type %s",
				m.M, p.Type.L, m.N, q.Type)
		}
		d.Rule, d.Type, d.Premises = "→E", p.Type.R, []*Deriv{p, q}
	// endregion
	case Pair:
		p, err := Check(g, m.M)
		if err != nil {
			return nil, err
		}
		q, err := Check(g, m.N)
		if err != nil {
			return nil, err
		}
		d.Rule, d.Type, d.Premises = "×I", Pr(p.Type, q.Type), []*Deriv{p, q}
	case Fst, Snd:
		p, err := Check(g, m.M)
		if err != nil {
			return nil, err
		}
		rule := map[Kind]string{Fst: "×E₁", Snd: "×E₂"}[m.Kind]
		if p.Type.Kind != Prod {
			return nil, fmt.Errorf("(%s) %s has type %s, not a product", rule, m.M, p.Type)
		}
		d.Rule, d.Premises = rule, []*Deriv{p}
		d.Type = map[Kind]*Type{Fst: p.Type.L, Snd: p.Type.R}[m.Kind]
	case Inl, Inr:
		p, err := Check(g, m.M)
		if err != nil {
			return nil, err
		}
		d.Premises = []*Deriv{p}
		if m.Kind == Inl {
			d.Rule, d.Type = "+I₁", Su(p.Type, m.Ann)
		} else {
			d.Rule, d.Type = "+I₂", Su(m.Ann, p.Type)
		}
	case Case:
		p, err := Check(g, m.M)
		if err != nil {
			return nil, err
		}
		if p.Type.Kind != Sum {
			return nil, fmt.Errorf("(+E) %s has type %s, not a sum", m.M, p.Type)
		}
		q1, err := Check(g.extend(m.Name, p.Type.L), m.N1)
		if err != nil {
			return nil, err
		}
		q2, err := Check(g.extend(m.Name2, p.Type.R), m.N2)
		if err != nil {
			return nil, err
		}
		if !TEqual(q1.Type, q2.Type) {
			return nil, fmt.Errorf("(+E) the branches have the types %s and %s", q1.Type, q2.Type)
		}
		d.Rule, d.Type, d.Premises = "+E", q1.Type, []*Deriv{p, q1, q2}
	}
	return d, nil
}

// String prints a derivation with one judgement on each line, the rule in
// brackets in front, and the premises below their conclusion, indented.
func (d *Deriv) String() string {
	var b strings.Builder
	d.write(&b, 0)
	return b.String()
}

func (d *Deriv) write(b *strings.Builder, depth int) {
	ctx := d.Ctx.String()
	if ctx != "" {
		ctx += " "
	}
	fmt.Fprintf(b, "%s(%s) %s⊢ %s : %s\n", strings.Repeat("  ", depth), d.Rule, ctx, d.Term, d.Type)
	for _, p := range d.Premises {
		p.write(b, depth+1)
	}
}

// Height is the number of judgements on the longest branch of d.
func (d *Deriv) Height() int {
	h := 0
	for _, p := range d.Premises {
		h = max(h, p.Height())
	}
	return h + 1
}

// String prints a term with the fewest brackets, with the type of each bound
// variable after a colon.
func (m *Term) String() string {
	var b strings.Builder
	write(&b, m)
	return b.String()
}

func write(b *strings.Builder, m *Term) {
	arg := func(n *Term) {
		if n.Kind == Var || n.Kind == Pair {
			write(b, n)
		} else {
			b.WriteString("(")
			write(b, n)
			b.WriteString(")")
		}
	}
	switch m.Kind {
	case Var:
		b.WriteString(m.Name)
	case Lam:
		b.WriteString("λ" + m.Name + ":" + m.Ann.String() + ".")
		write(b, m.M)
	case App:
		if m.M.Kind == Lam || m.M.Kind == Case {
			arg(m.M)
		} else {
			write(b, m.M)
		}
		if m.N.Kind == Var {
			b.WriteString(m.N.Name)
		} else {
			arg(m.N)
		}
	case Pair:
		b.WriteString("⟨")
		write(b, m.M)
		b.WriteString(", ")
		write(b, m.N)
		b.WriteString("⟩")
	case Fst, Snd:
		b.WriteString(map[Kind]string{Fst: "fst ", Snd: "snd "}[m.Kind])
		arg(m.M)
	case Inl, Inr:
		b.WriteString(map[Kind]string{Inl: "inl", Inr: "inr"}[m.Kind] + "[" + m.Ann.String() + "] ")
		arg(m.M)
	case Case:
		b.WriteString("case ")
		write(b, m.M)
		fmt.Fprintf(b, " of inl %s ⇒ ", m.Name)
		write(b, m.N1)
		fmt.Fprintf(b, " | inr %s ⇒ ", m.Name2)
		write(b, m.N2)
	}
}

// Parse reads a term in the style of Church. A variable is a small Latin
// letter with digits or primes after it; λx:A.M has the type A of x between
// the colon and the dot; application goes to the left; ⟨M, N⟩ is a pair;
// fst, snd, inl[B], inr[A] and case M of inl x ⇒ N | inr y ⇒ P are the other
// forms, where inl[B] M has type A + B when M has type A.
func Parse(src string) (*Term, error) {
	p := &parser{s: []rune(strings.NewReplacer("->", "→", "=>", "⇒", "\\", "λ", "<", "⟨", ">", "⟩").Replace(src))}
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
func MustParse(src string) *Term {
	m, err := Parse(src)
	if err != nil {
		panic(err)
	}
	return m
}

type parser struct {
	s []rune
	i int
}

func (p *parser) space() {
	for p.i < len(p.s) && unicode.IsSpace(p.s[p.i]) {
		p.i++
	}
}

func (p *parser) word(w string) bool {
	p.space()
	r := []rune(w)
	if p.i+len(r) > len(p.s) || string(p.s[p.i:p.i+len(r)]) != w {
		return false
	}
	if j := p.i + len(r); j < len(p.s) && unicode.IsLetter(p.s[j]) && r[len(r)-1] < 128 && unicode.IsLetter(r[len(r)-1]) {
		return false
	}
	p.i += len(r)
	return true
}

func (p *parser) expect(w string) error {
	if !p.word(w) {
		return fmt.Errorf("expected %s at %d", w, p.i)
	}
	return nil
}

// stop says whether the next word ends the term being read.
func (p *parser) stop() bool {
	p.space()
	if p.i >= len(p.s) {
		return true
	}
	switch p.s[p.i] {
	case ')', ',', '⟩', '|', ']':
		return true
	}
	save := p.i
	defer func() { p.i = save }()
	return p.word("of")
}

func (p *parser) term() (*Term, error) {
	var m *Term
	for !p.stop() {
		var a *Term
		var err error
		last := false
		switch {
		case p.word("λ"):
			a, err = p.lambda()
			last = true
		case p.word("case"):
			a, err = p.caseOf()
			last = true
		case p.word("fst"), p.word("snd"):
			k := map[rune]Kind{'f': Fst, 's': Snd}[p.s[p.i-3]]
			var n *Term
			n, err = p.atom()
			a = &Term{Kind: k, M: n}
		case p.word("inl"), p.word("inr"):
			k := map[rune]Kind{'l': Inl, 'r': Inr}[p.s[p.i-1]]
			var t *Type
			if t, err = p.bracketType(); err == nil {
				var n *Term
				n, err = p.atom()
				a = &Term{Kind: k, Ann: t, M: n}
			}
		default:
			a, err = p.atom()
		}
		if err != nil {
			return nil, err
		}
		if m == nil {
			m = a
		} else {
			m = &Term{Kind: App, M: m, N: a}
		}
		if last {
			break
		}
	}
	if m == nil {
		return nil, fmt.Errorf("missing term at %d", p.i)
	}
	return m, nil
}

func (p *parser) typeUntil(end rune) (*Type, error) {
	j := p.i
	for j < len(p.s) && p.s[j] != end {
		j++
	}
	if j == len(p.s) {
		return nil, fmt.Errorf("missing %q after a type at %d", string(end), p.i)
	}
	a, err := ParseType(string(p.s[p.i:j]))
	p.i = j + 1
	return a, err
}

func (p *parser) bracketType() (*Type, error) {
	if err := p.expect("["); err != nil {
		return nil, err
	}
	return p.typeUntil(']')
}

func (p *parser) lambda() (*Term, error) {
	x, ok := p.name()
	if !ok {
		return nil, fmt.Errorf("expected a variable after λ at %d", p.i)
	}
	if err := p.expect(":"); err != nil {
		return nil, err
	}
	a, err := p.typeUntil('.')
	if err != nil {
		return nil, err
	}
	m, err := p.term()
	if err != nil {
		return nil, err
	}
	return &Term{Kind: Lam, Name: x, Ann: a, M: m}, nil
}

func (p *parser) caseOf() (*Term, error) {
	m, err := p.term()
	if err != nil {
		return nil, err
	}
	c := &Term{Kind: Case, M: m}
	for k, w := range []string{"inl", "inr"} {
		if k == 1 {
			if err := p.expect("|"); err != nil {
				return nil, err
			}
		} else if err := p.expect("of"); err != nil {
			return nil, err
		}
		if err := p.expect(w); err != nil {
			return nil, err
		}
		x, ok := p.name()
		if !ok {
			return nil, fmt.Errorf("expected a variable after %s at %d", w, p.i)
		}
		if err := p.expect("⇒"); err != nil {
			return nil, err
		}
		n, err := p.term()
		if err != nil {
			return nil, err
		}
		if k == 0 {
			c.Name, c.N1 = x, n
		} else {
			c.Name2, c.N2 = x, n
		}
	}
	return c, nil
}

func (p *parser) name() (string, bool) {
	p.space()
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

func (p *parser) atom() (*Term, error) {
	p.space()
	if p.i >= len(p.s) {
		return nil, fmt.Errorf("missing term at %d", p.i)
	}
	switch p.s[p.i] {
	case '(':
		p.i++
		m, err := p.term()
		if err != nil {
			return nil, err
		}
		return m, p.expect(")")
	case '⟨':
		p.i++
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
	x, ok := p.name()
	if !ok {
		return nil, fmt.Errorf("unexpected %q at %d", string(p.s[p.i]), p.i)
	}
	return &Term{Kind: Var, Name: x}, nil
}
