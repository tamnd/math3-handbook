package cuho

import (
	"fmt"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F2/nd"
)

// A Binding gives a variable its type; a Context is a list of them, in which a later binding hides an earlier one.
type Binding struct {
	Name string
	Type *Prop
}

type Context []Binding

// String writes a context as x1 : A, x2 : B.
func (g Context) String() string {
	var s []string
	for _, b := range g {
		s = append(s, b.Name+" : "+b.Type.String())
	}
	return strings.Join(s, ", ")
}

func (g Context) lookup(x string) (*Prop, bool) {
	for i := len(g) - 1; i >= 0; i-- {
		if g[i].Name == x {
			return g[i].Type, true
		}
	}
	return nil, false
}

func (g Context) extend(x string, a *Prop) Context {
	return append(append(Context{}, g...), Binding{x, a})
}

// TypeOf gives the type of m in the context g, by the rules of Section 3.3, or says which rule fails.
func TypeOf(g Context, m *Term) (*Prop, error) {
	switch m.Kind {
	case Var:
		if a, ok := g.lookup(m.X); ok {
			return a, nil
		}
		return nil, fmt.Errorf("%s is not in the context", m.X)
	case Lam:
		b, err := TypeOf(g.extend(m.X, m.T), m.M)
		if err != nil {
			return nil, err
		}
		return Im(m.T, b), nil
	case Pair:
		a, err := TypeOf(g, m.M)
		if err != nil {
			return nil, err
		}
		b, err := TypeOf(g, m.N)
		if err != nil {
			return nil, err
		}
		return Cj(a, b), nil
	case Inl, Inr:
		a, err := TypeOf(g, m.M)
		if err != nil {
			return nil, err
		}
		if m.Kind == Inl {
			return Dj(a, m.T), nil
		}
		return Dj(m.T, a), nil
	}
	a, err := TypeOf(g, m.M)
	if err != nil {
		return nil, err
	}
	switch m.Kind {
	case App:
		b, err := TypeOf(g, m.N)
		if err != nil {
			return nil, err
		}
		if a.Kind != Imp {
			return nil, fmt.Errorf("(→E) %s has type %s, not an implication", m.M, a)
		}
		if !Equal(a.A, b) {
			return nil, fmt.Errorf("(→E) %s needs %s, but %s has type %s", m.M, a.A, m.N, b)
		}
		return a.B, nil
	case Fst, Snd:
		if a.Kind != And {
			return nil, fmt.Errorf("(∧E) %s has type %s, not a conjunction", m.M, a)
		}
		if m.Kind == Fst {
			return a.A, nil
		}
		return a.B, nil
	case Abort:
		if a.Kind != Bot {
			return nil, fmt.Errorf("(⊥E) %s has type %s, not ⊥", m.M, a)
		}
		return m.T, nil
	}
	if a.Kind != Or {
		return nil, fmt.Errorf("(∨E) %s has type %s, not a disjunction", m.M, a)
	}
	c1, err := TypeOf(g.extend(m.X, a.A), m.N)
	if err != nil {
		return nil, err
	}
	c2, err := TypeOf(g.extend(m.Y, a.B), m.P)
	if err != nil {
		return nil, err
	}
	if !Equal(c1, c2) {
		return nil, fmt.Errorf("(∨E) the branches have types %s and %s", c1, c2)
	}
	return c1, nil
}

// region cuho-extract
// Extract turns an intuitionistic derivation of examples/F2/nd into a proof term. The assumption with the label n
// becomes the variable xn, and each rule becomes its term former. An open assumption with the label 0, or with a
// label that an open assumption of another formula has, becomes a variable un instead, one for each formula.
// Extract also gives the context of the open assumptions.
func Extract(d *nd.Derivation) (*Term, Context, error) {
	var open Context
	var ext func(d *nd.Derivation, bound map[int]bool) (*Term, error)
	ext = func(d *nd.Derivation, bound map[int]bool) (*Term, error) {
		a := FromF2(d.Concl)
		x := func(i int) string { return fmt.Sprintf("x%d", d.Labels[i]) }
		with := func(ls ...int) map[int]bool {
			b := map[int]bool{}
			for k := range bound {
				b[k] = true
			}
			for _, l := range ls {
				b[l] = true
			}
			return b
		}
		var ms []*Term
		for k, s := range d.Sub {
			b := bound
			if d.Rule == "impI" {
				b = with(d.Labels[0])
			} else if d.Rule == "orE" && k > 0 {
				b = with(d.Labels[k-1])
			}
			m, err := ext(s, b)
			if err != nil {
				return nil, err
			}
			ms = append(ms, m)
		}
		switch d.Rule {
		case "hyp":
			if bound[d.Labels[0]] {
				return Va(x(0)), nil
			}
			for _, b := range open {
				if b.Type.String() == a.String() && (b.Name == x(0) || d.Labels[0] == 0 && b.Name[0] == 'u') {
					return Va(b.Name), nil
				}
			}
			name := x(0)
			if _, used := open.lookup(name); used || d.Labels[0] == 0 {
				name = fmt.Sprintf("u%d", len(open)+1)
			}
			open = append(open, Binding{name, a})
			return Va(name), nil
		case "impI":
			return La(x(0), a.A, ms[0]), nil
		case "impE":
			return Ap(ms[0], ms[1]), nil
		case "andI":
			return &Term{Kind: Pair, M: ms[0], N: ms[1]}, nil
		case "andE1":
			return &Term{Kind: Fst, M: ms[0]}, nil
		case "andE2":
			return &Term{Kind: Snd, M: ms[0]}, nil
		case "orI1":
			return &Term{Kind: Inl, T: a.B, M: ms[0]}, nil
		case "orI2":
			return &Term{Kind: Inr, T: a.A, M: ms[0]}, nil
		case "orE":
			return &Term{Kind: Case, M: ms[0], X: x(0), N: ms[1], Y: x(1), P: ms[2]}, nil
		case "botE":
			return &Term{Kind: Abort, T: a, M: ms[0]}, nil
		}
		return nil, fmt.Errorf("the rule %s has no proof term: the derivation is not intuitionistic", d.Rule)
	}
	m, err := ext(d, map[int]bool{})
	if err != nil {
		return nil, nil, err
	}
	if _, err := TypeOf(open, m); err != nil {
		return nil, nil, err
	}
	return m, open, nil
}

// endregion

// region cuho-derive
// Derive turns a proof term with its context into a derivation of examples/F2/nd. The variables of the context get
// the labels 1, 2, ... in order, and each bound variable gets the next label when its binder is met.
func Derive(g Context, m *Term) (*nd.Derivation, error) {
	next := 0
	label := map[string]int{}
	for _, b := range g {
		next++
		label[b.Name] = next
	}
	var der func(g Context, label map[string]int, m *Term) (*nd.Derivation, error)
	der = func(g Context, label map[string]int, m *Term) (*nd.Derivation, error) {
		a, err := TypeOf(g, m)
		if err != nil {
			return nil, err
		}
		node := &nd.Derivation{Concl: ToF2(a)}
		bind := func(x string) (map[string]int, int) {
			next++
			l := map[string]int{}
			for k, v := range label {
				l[k] = v
			}
			l[x] = next
			return l, next
		}
		sub := func(g Context, label map[string]int, ms ...*Term) error {
			for _, n := range ms {
				d, err := der(g, label, n)
				if err != nil {
					return err
				}
				node.Sub = append(node.Sub, d)
			}
			return nil
		}
		switch m.Kind {
		case Var:
			node.Rule, node.Labels = "hyp", []int{label[m.X]}
		case Lam:
			l, n := bind(m.X)
			node.Rule, node.Labels = "impI", []int{n}
			err = sub(g.extend(m.X, m.T), l, m.M)
		case App:
			node.Rule = "impE"
			err = sub(g, label, m.M, m.N)
		case Pair:
			node.Rule = "andI"
			err = sub(g, label, m.M, m.N)
		case Fst, Snd, Inl, Inr, Abort:
			node.Rule = map[Kind]string{Fst: "andE1", Snd: "andE2", Inl: "orI1", Inr: "orI2", Abort: "botE"}[m.Kind]
			err = sub(g, label, m.M)
		case Case:
			s, _ := TypeOf(g, m.M)
			l1, n1 := bind(m.X)
			l2, n2 := bind(m.Y)
			node.Rule, node.Labels = "orE", []int{n1, n2}
			if err = sub(g, label, m.M); err == nil {
				if err = sub(g.extend(m.X, s.A), l1, m.N); err == nil {
					err = sub(g.extend(m.Y, s.B), l2, m.P)
				}
			}
		}
		return node, err
	}
	return der(g, label, m)
}

// endregion

// Show writes a derivation of examples/F2/nd as a tree, the conclusion first and each premise one step further in,
// with the rule and its labels at the start of each line and the formulas written as String writes them.
func Show(d *nd.Derivation) string {
	var b strings.Builder
	var walk func(d *nd.Derivation, depth int)
	walk = func(d *nd.Derivation, depth int) {
		r := map[string]string{"hyp": "", "impI": "→I", "impE": "→E", "andI": "∧I", "andE1": "∧E1", "andE2": "∧E2",
			"orI1": "∨I1", "orI2": "∨I2", "orE": "∨E", "botE": "⊥E", "raa": "RAA"}[d.Rule]
		var ls []string
		for _, l := range d.Labels {
			ls = append(ls, fmt.Sprint(l))
		}
		head := r
		if len(ls) > 0 {
			if head != "" {
				head += " "
			}
			head += strings.Join(ls, ",")
		}
		if d.Rule == "hyp" {
			head = "[" + head + "]"
		}
		fmt.Fprintf(&b, "%s%s  %s\n", strings.Repeat("  ", depth), head, FromF2(d.Concl))
		for _, s := range d.Sub {
			walk(s, depth+1)
		}
	}
	walk(d, 0)
	return b.String()
}

// Open lists the formulas of the open assumptions of a derivation as F2's checker finds them.
func Open(d *nd.Derivation) ([]*Prop, error) {
	fs, err := nd.Check(d)
	var out []*Prop
	for _, f := range fs {
		out = append(out, FromF2(f))
	}
	return out, err
}
