package indt

import (
	"fmt"
	"strconv"
	"strings"
	"unicode"
)

// SType is a type of System T: N when Dom is nil, else Dom → Cod.
type SType struct{ Dom, Cod *SType }

// N is the type of the natural numbers.
var N = &SType{}

// Arrow builds A → B.
func Arrow(a, b *SType) *SType { return &SType{a, b} }

func (a *SType) String() string {
	if a.Dom == nil {
		return "N"
	}
	l := a.Dom.String()
	if a.Dom.Dom != nil {
		l = "(" + l + ")"
	}
	return l + " → " + a.Cod.String()
}

func (a *SType) equal(b *SType) bool {
	if a.Dom == nil || b.Dom == nil {
		return a.Dom == nil && b.Dom == nil
	}
	return a.Dom.equal(b.Dom) && a.Cod.equal(b.Cod)
}

// TKind is the kind of a term of System T.
type TKind int

const (
	TVar  TKind = iota // x
	TLam               // λx:A.M, with the body in M
	TApp               // M N
	TZero              // 0
	TSucc              // S M
	TRec               // R a g n, always with its three arguments
)

// Term is a term of System T. A Lam has Name, Ty and the body M. An App has
// M and N. A Succ has M. A Rec has the base M, the step N and the number K.
type Term struct {
	Kind    TKind
	Name    string
	Ty      *SType
	M, N, K *Term
}

// TypeOf gives the type of m in the context g, or an error.
func TypeOf(g map[string]*SType, m *Term) (*SType, error) {
	switch m.Kind {
	case TVar:
		if a, ok := g[m.Name]; ok {
			return a, nil
		}
		return nil, fmt.Errorf("free variable %s", m.Name)
	case TZero:
		return N, nil
	case TSucc:
		if err := want(g, m.M, N); err != nil {
			return nil, err
		}
		return N, nil
	case TLam:
		h := map[string]*SType{}
		for x, a := range g {
			h[x] = a
		}
		h[m.Name] = m.Ty
		b, err := TypeOf(h, m.M)
		if err != nil {
			return nil, err
		}
		return Arrow(m.Ty, b), nil
	case TApp:
		f, err := TypeOf(g, m.M)
		if err != nil {
			return nil, err
		}
		if f.Dom == nil {
			return nil, fmt.Errorf("%s has type N and is applied", Show(m.M))
		}
		return f.Cod, want(g, m.N, f.Dom)
	}
	a, err := TypeOf(g, m.M)
	if err != nil {
		return nil, err
	}
	if err := want(g, m.N, Arrow(N, Arrow(a, a))); err != nil {
		return nil, err
	}
	return a, want(g, m.K, N)
}

func want(g map[string]*SType, m *Term, a *SType) error {
	b, err := TypeOf(g, m)
	if err != nil {
		return err
	}
	if !a.equal(b) {
		return fmt.Errorf("%s has type %s, not %s", Show(m), b, a)
	}
	return nil
}

func free(x string, m *Term) bool {
	switch m.Kind {
	case TVar:
		return m.Name == x
	case TZero:
		return false
	case TLam:
		return m.Name != x && free(x, m.M)
	}
	return free(x, m.M) || (m.N != nil && free(x, m.N)) || (m.K != nil && free(x, m.K))
}

// subst gives m[x := n], renaming a bound variable that n would capture.
func subst(x string, n, m *Term) *Term {
	switch m.Kind {
	case TVar:
		if m.Name == x {
			return n
		}
		return m
	case TZero:
		return m
	case TLam:
		if m.Name == x || !free(x, m.M) {
			return m
		}
		y, body := m.Name, m.M
		for free(y, n) {
			y += "'"
		}
		if y != m.Name {
			body = subst(m.Name, &Term{Kind: TVar, Name: y}, body)
		}
		return &Term{Kind: TLam, Name: y, Ty: m.Ty, M: subst(x, n, body)}
	}
	c := *m
	c.M = subst(x, n, m.M)
	if m.N != nil {
		c.N = subst(x, n, m.N)
	}
	if m.K != nil {
		c.K = subst(x, n, m.K)
	}
	return &c
}

// region indt-system-t
// Contract does the step at the root of m, if m is a redex, and names it.
func Contract(m *Term) (*Term, string, bool) {
	switch {
	case m.Kind == TApp && m.M.Kind == TLam: // (λx:A.b) n → b[x := n]
		return subst(m.M.Name, m.N, m.M.M), "β", true
	case m.Kind == TRec && m.K.Kind == TZero: // R a g 0 → a
		return m.M, "ι", true
	case m.Kind == TRec && m.K.Kind == TSucc: // R a g (S n) → g n (R a g n)
		n := m.K.M
		r := &Term{Kind: TRec, M: m.M, N: m.N, K: n}
		return &Term{Kind: TApp, M: &Term{Kind: TApp, M: m.N, N: n}, N: r}, "ι", true
	}
	return nil, "", false
}

// endregion

// Step does one step on m: at the root if m is a redex, else inside, the
// function before its argument, and in R a g n first n, then a, then g, so
// that the number is brought to the form 0 or S n before the recursor needs it.
func Step(m *Term) (*Term, string, bool) {
	if r, kind, ok := Contract(m); ok {
		return r, kind, true
	}
	var parts []*Term
	switch m.Kind {
	case TRec:
		parts = []*Term{m.K, m.M, m.N}
	case TApp:
		parts = []*Term{m.M, m.N}
	case TLam, TSucc:
		parts = []*Term{m.M}
	}
	for i, s := range parts {
		s2, kind, ok := Step(s)
		if !ok {
			continue
		}
		c := *m
		switch {
		case m.Kind == TRec && i == 0:
			c.K = s2
		case m.Kind == TRec && i == 1, m.Kind != TRec && i == 0:
			c.M = s2
		default:
			c.N = s2
		}
		return &c, kind, true
	}
	return nil, "", false
}

// Normalize steps m to normal form, at most limit steps, and counts the
// β-steps and the ι-steps. If trace is not nil it gets each term.
func Normalize(m *Term, limit int, trace *[]string) (nf *Term, beta, iota int, err error) {
	for {
		if trace != nil {
			*trace = append(*trace, Show(m))
		}
		next, kind, ok := Step(m)
		if !ok {
			return m, beta, iota, nil
		}
		if beta+iota == limit {
			return m, beta, iota, fmt.Errorf("no normal form in %d steps", limit)
		}
		if kind == "β" {
			beta++
		} else {
			iota++
		}
		m = next
	}
}

// Numeral reads S (S ... 0) as a number.
func Numeral(m *Term) (int, bool) {
	k := 0
	for m.Kind == TSucc {
		k++
		m = m.M
	}
	return k, m.Kind == TZero
}

// Show prints a term, with each numeral as its number.
func Show(m *Term) string { return showT(m, 0) }

// showT prints at a precedence: 0 for a whole term, 1 in function position,
// 2 as an argument.
func showT(m *Term, prec int) string {
	if k, ok := Numeral(m); ok {
		return strconv.Itoa(k)
	}
	var s string
	switch m.Kind {
	case TVar:
		return m.Name
	case TLam:
		s = fmt.Sprintf("λ%s:%s.%s", m.Name, m.Ty, showT(m.M, 0))
		if prec > 0 {
			s = "(" + s + ")"
		}
		return s
	case TApp:
		s = showT(m.M, 1) + " " + showT(m.N, 2)
	case TSucc:
		s = "S " + showT(m.M, 2)
	case TRec:
		s = "R " + showT(m.M, 2) + " " + showT(m.N, 2) + " " + showT(m.K, 2)
	}
	if prec > 1 {
		s = "(" + s + ")"
	}
	return s
}

// Defs are the terms of the chapter. ParseT replaces each name by its term.
var Defs = map[string]string{
	"add":  "λm:N.λn:N.R m (λk:N.λr:N.S r) n",
	"mul":  "λm:N.λn:N.R 0 (λk:N.λr:N.add r m) n",
	"pred": "λn:N.R 0 (λk:N.λr:N.k) n",
	"fact": "λn:N.R 1 (λk:N.λr:N.mul (S k) r) n",
	"ack":  "λm:N.R (λn:N.S n) (λk:N.λf:N → N.λn:N.R (f 1) (λj:N.λr:N.f r) n) m",
}

// ParseT reads a term of System T: λx:A.M (or \x:A.M), application, 0 and
// the other numerals, S M, R a g n, and the names of Defs.
func ParseT(src string) (*Term, error) {
	p := &tparser{toks: tlex(src)}
	m, err := p.term(nil)
	if err != nil {
		return nil, err
	}
	if p.i < len(p.toks) {
		return nil, fmt.Errorf("unexpected %q", p.toks[p.i])
	}
	return m, nil
}

// MustT parses a term and panics on an error.
func MustT(src string) *Term {
	m, err := ParseT(src)
	if err != nil {
		panic(err)
	}
	return m
}

type tparser struct {
	toks []string
	i    int
}

func tlex(src string) []string {
	var toks []string
	rs := []rune(src)
	for i := 0; i < len(rs); {
		switch r := rs[i]; {
		case unicode.IsSpace(r):
			i++
		case r == '-' && i+1 < len(rs) && rs[i+1] == '>':
			toks = append(toks, "→")
			i += 2
		case strings.ContainsRune("λ\\():.→", r):
			if r == '\\' {
				r = 'λ'
			}
			toks = append(toks, string(r))
			i++
		default:
			j := i
			for j < len(rs) && (unicode.IsLetter(rs[j]) || unicode.IsDigit(rs[j]) || rs[j] == '_' || rs[j] == '\'') {
				j++
			}
			if j == i {
				j++
			}
			toks = append(toks, string(rs[i:j]))
			i = j
		}
	}
	return toks
}

func (p *tparser) peek() string {
	if p.i < len(p.toks) {
		return p.toks[p.i]
	}
	return ""
}

func (p *tparser) expect(s string) error {
	if p.peek() != s {
		return fmt.Errorf("want %q, got %q", s, p.peek())
	}
	p.i++
	return nil
}

// term reads a term; bound lists the variables bound around it.
func (p *tparser) term(bound []string) (*Term, error) {
	if p.peek() == "λ" {
		p.i++
		x := p.peek()
		p.i++
		if err := p.expect(":"); err != nil {
			return nil, err
		}
		a, err := p.stype()
		if err != nil {
			return nil, err
		}
		if err := p.expect("."); err != nil {
			return nil, err
		}
		b, err := p.term(append(bound, x))
		if err != nil {
			return nil, err
		}
		return &Term{Kind: TLam, Name: x, Ty: a, M: b}, nil
	}
	m, err := p.atom(bound)
	if err != nil {
		return nil, err
	}
	for s := p.peek(); s != "" && s != ")" && s != "." && s != ":"; s = p.peek() {
		var n *Term
		if s == "λ" {
			n, err = p.term(bound)
		} else {
			n, err = p.atom(bound)
		}
		if err != nil {
			return nil, err
		}
		m = &Term{Kind: TApp, M: m, N: n}
	}
	return m, nil
}

func (p *tparser) atom(bound []string) (*Term, error) {
	s := p.peek()
	p.i++
	switch {
	case s == "(":
		m, err := p.term(bound)
		if err != nil {
			return nil, err
		}
		return m, p.expect(")")
	case s == "S":
		n, err := p.atom(bound)
		if err != nil {
			return nil, err
		}
		return &Term{Kind: TSucc, M: n}, nil
	case s == "R":
		var xs [3]*Term
		for i := range xs {
			x, err := p.atom(bound)
			if err != nil {
				return nil, err
			}
			xs[i] = x
		}
		return &Term{Kind: TRec, M: xs[0], N: xs[1], K: xs[2]}, nil
	case s != "" && unicode.IsDigit([]rune(s)[0]):
		k, err := strconv.Atoi(s)
		if err != nil {
			return nil, err
		}
		m := &Term{Kind: TZero}
		for ; k > 0; k-- {
			m = &Term{Kind: TSucc, M: m}
		}
		return m, nil
	case s != "" && (unicode.IsLetter([]rune(s)[0]) || s[0] == '_'):
		for _, x := range bound {
			if x == s {
				return &Term{Kind: TVar, Name: s}, nil
			}
		}
		if src, ok := Defs[s]; ok {
			return ParseT(src)
		}
		return &Term{Kind: TVar, Name: s}, nil
	}
	return nil, fmt.Errorf("unexpected %q", s)
}

func (p *tparser) stype() (*SType, error) {
	var a *SType
	switch p.peek() {
	case "N":
		p.i++
		a = N
	case "(":
		p.i++
		var err error
		if a, err = p.stype(); err != nil {
			return nil, err
		}
		if err := p.expect(")"); err != nil {
			return nil, err
		}
	default:
		return nil, fmt.Errorf("want a type, got %q", p.peek())
	}
	if p.peek() == "→" {
		p.i++
		b, err := p.stype()
		if err != nil {
			return nil, err
		}
		return Arrow(a, b), nil
	}
	return a, nil
}
