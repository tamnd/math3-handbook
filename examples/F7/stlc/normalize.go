package stlc

import (
	"fmt"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/ulc"
)

// Tm is a term of the → fragment with de Bruijn indices, as in ulc, and
// with the type of the variable on each λ.
type Tm struct {
	Kind     ulc.Kind // ulc.Var, ulc.Lam, ulc.App or ulc.Free
	Index    int
	Name     string // of Free, and the name that a Lam had
	Ann      *Type  // of Lam
	Body     *Tm
	Fun, Arg *Tm
}

// Index translates a term of the → fragment to indices. The free variables
// keep their names; other forms than variables, λ and application are an
// error.
func Index(m *Term) (*Tm, error) { return index(m, nil) }

func index(m *Term, env []string) (*Tm, error) {
	switch m.Kind {
	case Var:
		for k := len(env) - 1; k >= 0; k-- {
			if env[k] == m.Name {
				return &Tm{Kind: ulc.Var, Index: len(env) - 1 - k, Name: m.Name}, nil
			}
		}
		return &Tm{Kind: ulc.Free, Name: m.Name}, nil
	case Lam:
		b, err := index(m.M, append(env[:len(env):len(env)], m.Name))
		return &Tm{Kind: ulc.Lam, Name: m.Name, Ann: m.Ann, Body: b}, err
	case App:
		f, err := index(m.M, env)
		if err != nil {
			return nil, err
		}
		a, err := index(m.N, env)
		return &Tm{Kind: ulc.App, Fun: f, Arg: a}, err
	}
	return nil, fmt.Errorf("%s is not in the → fragment", m)
}

// Erase forgets the types and gives the untyped term of Chapter 1.
func Erase(m *Tm) *ulc.Term {
	switch m.Kind {
	case ulc.Var:
		return ulc.V(m.Index)
	case ulc.Free:
		return ulc.F(m.Name)
	case ulc.Lam:
		return ulc.LN(m.Name, Erase(m.Body))
	}
	return ulc.A(Erase(m.Fun), Erase(m.Arg))
}

func (m *Tm) String() string { return ulc.Show(Erase(m)) }

func shift(d, c int, m *Tm) *Tm {
	switch m.Kind {
	case ulc.Var:
		if m.Index >= c {
			return &Tm{Kind: ulc.Var, Index: m.Index + d, Name: m.Name}
		}
		return m
	case ulc.Free:
		return m
	case ulc.Lam:
		return &Tm{Kind: ulc.Lam, Name: m.Name, Ann: m.Ann, Body: shift(d, c+1, m.Body)}
	}
	return &Tm{Kind: ulc.App, Fun: shift(d, c, m.Fun), Arg: shift(d, c, m.Arg)}
}

func subst(j int, n, m *Tm) *Tm {
	switch m.Kind {
	case ulc.Var:
		if m.Index == j {
			return n
		}
		return m
	case ulc.Free:
		return m
	case ulc.Lam:
		return &Tm{Kind: ulc.Lam, Name: m.Name, Ann: m.Ann, Body: subst(j+1, shift(1, 0, n), m.Body)}
	}
	return &Tm{Kind: ulc.App, Fun: subst(j, n, m.Fun), Arg: subst(j, n, m.Arg)}
}

// TypeOf gives the type of m, with the types of the free variables in g
// and of the bound variables in env (innermost last). It assumes that m is
// typable.
func TypeOf(g Context, env []*Type, m *Tm) *Type {
	switch m.Kind {
	case ulc.Var:
		return env[len(env)-1-m.Index]
	case ulc.Free:
		a, _ := g.lookup(m.Name)
		return a
	case ulc.Lam:
		return Fn(m.Ann, TypeOf(g, append(env[:len(env):len(env)], m.Ann), m.Body))
	}
	return TypeOf(g, env, m.Fun).R
}

// Redex is the place of a β-redex, as a path of ulc, with its degree.
type Redex struct {
	Path   ulc.Path
	Degree int
}

// region stlc-redexes
// Redexes lists the redexes of m from left to right, each with its degree:
// the degree of the type A → B of the λ-abstraction of the redex.
func Redexes(g Context, m *Tm) []Redex {
	var rs []Redex
	var walk func(m *Tm, env []*Type, p ulc.Path)
	walk = func(m *Tm, env []*Type, p ulc.Path) {
		switch m.Kind {
		case ulc.Lam:
			walk(m.Body, append(env[:len(env):len(env)], m.Ann), p+"b")
		case ulc.App:
			if m.Fun.Kind == ulc.Lam {
				rs = append(rs, Redex{p, Degree(TypeOf(g, env, m.Fun))})
			}
			walk(m.Fun, env, p+"f")
			walk(m.Arg, env, p+"a")
		}
	}
	walk(m, nil, "")
	return rs
}

// endregion

// Contract contracts the redex at the path p of m.
func Contract(m *Tm, p ulc.Path) *Tm {
	if p == "" {
		return shift(-1, 0, subst(0, shift(1, 0, m.Arg), m.Fun.Body))
	}
	switch p[0] {
	case 'b':
		return &Tm{Kind: ulc.Lam, Name: m.Name, Ann: m.Ann, Body: Contract(m.Body, p[1:])}
	case 'f':
		return &Tm{Kind: ulc.App, Fun: Contract(m.Fun, p[1:]), Arg: m.Arg}
	}
	return &Tm{Kind: ulc.App, Fun: m.Fun, Arg: Contract(m.Arg, p[1:])}
}

// Measure is the pair (d, n) of the proof of weak normalization: d is the
// largest degree of a redex of the term, and n the number of redexes of that
// degree. It is (0, 0) for a normal term.
func Measure(rs []Redex) (d, n int) {
	for _, r := range rs {
		if r.Degree > d {
			d, n = r.Degree, 0
		}
		if r.Degree == d {
			n++
		}
	}
	return d, n
}

// region stlc-weak
// Pick chooses the redex that the proof of weak normalization contracts: of
// the redexes of the largest degree, the one that starts furthest to the
// right. No redex of that degree lies inside it.
func Pick(rs []Redex) (Redex, bool) {
	d, _ := Measure(rs)
	for k := len(rs) - 1; k >= 0; k-- {
		if rs[k].Degree == d {
			return rs[k], true
		}
	}
	return Redex{}, false
}

// Step is one line of a trace of WeakNormalize.
type Step struct {
	Term     *Tm
	D, N     int   // the measure of Term
	Contract Redex // the redex contracted next, if Term is not normal
}

// WeakNormalize contracts the redex that Pick chooses until the term is
// normal or limit steps are done.
func WeakNormalize(g Context, m *Tm, limit int) ([]Step, bool) {
	var steps []Step
	for k := 0; ; k++ {
		rs := Redexes(g, m)
		d, n := Measure(rs)
		r, ok := Pick(rs)
		steps = append(steps, Step{Term: m, D: d, N: n, Contract: r})
		if !ok {
			return steps, true
		}
		if k == limit {
			return steps, false
		}
		m = Contract(m, r.Path)
	}
}

// endregion

// TraceWeak prints a trace of WeakNormalize: the step, the measure (d, n),
// the degree and path of the redex contracted next, and the term.
func TraceWeak(steps []Step) string {
	var b strings.Builder
	for k, s := range steps {
		next := "normal"
		if s.D > 0 {
			next = fmt.Sprintf("contract degree %d at %q", s.Contract.Degree, string(s.Contract.Path))
		}
		fmt.Fprintf(&b, "%-3d (%d,%d)  %s  %s\n", k, s.D, s.N, next, s)
	}
	return b.String()
}

func (s Step) String() string { return s.Term.String() }

// Numeral is the Church numeral n at the type A: λf:A→A.λx:A.f(f(...(fx))).
func Numeral(n int, a *Type) *Term {
	body := &Term{Kind: Var, Name: "x"}
	for k := 0; k < n; k++ {
		body = &Term{Kind: App, M: &Term{Kind: Var, Name: "f"}, N: body}
	}
	return &Term{Kind: Lam, Name: "f", Ann: Fn(a, a), M: &Term{Kind: Lam, Name: "x", Ann: a, M: body}}
}

// region stlc-tower
// Twos is the term 2 2 ... 2 with k numerals, applied to the left. The last
// numeral has the type of numerals at o, and each numeral before it has the
// type A → A where A is the type at which the next numeral is taken, so that
// the term has the type (o → o) → o → o.
func Twos(k int) *Term {
	types := make([]*Type, k)
	types[k-1] = O("o")
	for j := k - 2; j >= 0; j-- {
		types[j] = Fn(types[j+1], types[j+1])
	}
	m := Numeral(2, types[0])
	for j := 1; j < k; j++ {
		m = &Term{Kind: App, M: m, N: Numeral(2, types[j])}
	}
	return m
}

// endregion
