package sysf

import (
	"fmt"
	"strings"
)

// Binding is a typed variable x : A of a context.
type Binding struct {
	Name string
	Type *Type
}

// Context is a list of bindings; a later binding of a name hides an earlier
// one.
type Context []Binding

func (g Context) lookup(x string) (*Type, bool) {
	for i := len(g) - 1; i >= 0; i-- {
		if g[i].Name == x {
			return g[i].Type, true
		}
	}
	return nil, false
}

func (g Context) extend(x string, a *Type) Context {
	return append(g[:len(g):len(g)], Binding{x, a})
}

// freeIn says whether the type variable x is free in a type of g.
func (g Context) freeIn(x string) bool {
	for _, b := range g {
		if FTV(x, b.Type) {
			return true
		}
	}
	return false
}

func (g Context) String() string {
	parts := make([]string, len(g))
	for i, b := range g {
		parts[i] = b.Name + " : " + b.Type.String()
	}
	return strings.Join(parts, ", ")
}

// Deriv is a typing derivation: the judgement Ctx ⊢ Term : Type, the rule
// that ends it and the derivations of its premises.
type Deriv struct {
	Ctx      Context
	Term     *Term
	Type     *Type
	Rule     string
	Premises []*Deriv
}

// Check gives the derivation of g ⊢ m : A for the one type A of m, or the
// rule that fails. A name of Defs is a leaf with the type of its body. The
// rule ∀I needs X not free in g; when it is, ΛX.M is renamed to ΛY.M[X := Y].
func Check(g Context, m *Term) (*Deriv, error) {
	d := &Deriv{Ctx: g, Term: m}
	switch m.Kind {
	case Var:
		a, ok := g.lookup(m.Name)
		if !ok {
			return nil, fmt.Errorf("(var) %s is not in the context", m.Name)
		}
		d.Rule, d.Type = "var", a
	case Const:
		p, err := Check(nil, m.M)
		if err != nil {
			return nil, fmt.Errorf("%s: %v", m.Name, err)
		}
		d.Rule, d.Type = "def", p.Type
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
	// region sysf-check
	case TLam:
		if g.freeIn(m.Name) { // rename the bound variable, so that it is not free in g
			y := fresh(m.Name, func(z string) bool { return g.freeIn(z) || ftv(z, m.M) })
			m = TL(y, SubstT(m.M, m.Name, TV(y)))
			d.Term = m
		}
		p, err := Check(g, m.M)
		if err != nil {
			return nil, err
		}
		d.Rule, d.Type, d.Premises = "∀I", All(m.Name, p.Type), []*Deriv{p}
	case TApp:
		p, err := Check(g, m.M)
		if err != nil {
			return nil, err
		}
		if p.Type.Kind != Forall {
			return nil, fmt.Errorf("(∀E) %s has type %s, not a type ∀X.A", m.M, p.Type)
		}
		d.Rule, d.Type, d.Premises = "∀E", TSubst(p.Type.R, p.Type.Name, m.Ann), []*Deriv{p}
		// endregion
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

// TypeOf gives the type of a closed term.
func TypeOf(m *Term) (*Type, error) {
	d, err := Check(nil, m)
	if err != nil {
		return nil, err
	}
	return d.Type, nil
}
