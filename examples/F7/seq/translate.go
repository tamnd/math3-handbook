package seq

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F7/cuho"
)

// Id gives a cut-free derivation of Γ, A ⇒ A for any formula A, by induction on A: the axiom needs an atom, so a
// compound A is taken apart on both sides.
func Id(g []*P, a *P) *Deriv {
	ga := with(g, a)
	switch a.Kind {
	case cuho.Atom:
		return mk(ga, a, Ax, a)
	case cuho.Bot:
		return mk(ga, a, LBot, nil)
	case cuho.And: // Γ, A ∧ B ⇒ A ∧ B from Γ, A, B ⇒ A and Γ, A, B ⇒ B
		l := Weaken(Id(g, a.A), a.B)
		r := Id(with(g, a.A), a.B)
		return mk(ga, a, LAnd, a, mk(with(g, a.A, a.B), a, RAnd, nil, l, r))
	case cuho.Or:
		return mk(ga, a, LOr, a, mk(with(g, a.A), a, ROr1, nil, Id(g, a.A)), mk(with(g, a.B), a, ROr2, nil, Id(g, a.B)))
	}
	// Γ, A → B ⇒ A → B from Γ, A → B, A ⇒ B, by L→ with the premises Γ, A → B, A ⇒ A and Γ, A, B ⇒ B
	gaa := with(ga, a.A)
	l := Weaken(Id(g, a.A), a)
	r := Id(with(g, a.A), a.B)
	return mk(ga, a, RImp, nil, mk(gaa, a.B, LImp, a, l, r))
}

// FromTerm turns a proof term m of type C in the context g, a natural deduction derivation written as a term, into
// a derivation of Γ ⇒ C in LJ, where Γ lists the types of g. An introduction becomes a right rule, and an
// elimination becomes the left rule for its major premise. If the major premise is not a variable, a cut on its
// type comes first, so that every detour of m becomes a cut on a formula that a right rule made in the step before.
func FromTerm(g cuho.Context, m *cuho.Term) (*Deriv, error) {
	if _, err := cuho.TypeOf(g, m); err != nil {
		return nil, err
	}
	return fromTerm(g, m), nil
}

// region cutel-from-nd
// fromTerm is FromTerm for a term that has a type in g, and so has each of its parts.
func fromTerm(g cuho.Context, m *cuho.Term) *Deriv {
	gamma := make([]*P, len(g))
	for i, b := range g {
		gamma[i] = b.Type
	}
	c, _ := cuho.TypeOf(g, m)
	ext := func(x string, a *P) cuho.Context {
		return append(append(cuho.Context{}, g...), cuho.Binding{Name: x, Type: a})
	}
	switch m.Kind {
	case cuho.Var:
		return Id(without(gamma, c), c)
	case cuho.Lam:
		return mk(gamma, c, RImp, nil, fromTerm(ext(m.X, m.T), m.M))
	case cuho.Pair:
		return mk(gamma, c, RAnd, nil, fromTerm(g, m.M), fromTerm(g, m.N))
	case cuho.Inl:
		return mk(gamma, c, ROr1, nil, fromTerm(g, m.M))
	case cuho.Inr:
		return mk(gamma, c, ROr2, nil, fromTerm(g, m.M))
	}
	// an elimination: the left rule for its major premise, of type a. If the major premise is a variable, a is in Γ
	// and the left rule acts on it. Otherwise a cut on a comes first, whose right premise Γ, a ⇒ C ends with the
	// left rule.
	a, _ := cuho.TypeOf(g, m.M)
	if m.M.Kind == cuho.Var {
		return left(g, gamma, m, a, c, false)
	}
	return mk(gamma, c, Cut, a, fromTerm(g, m.M), left(g, with(gamma, a), m, a, c, true))
}

// endregion

// left gives a derivation of Γ ⇒ C, with a in Γ, that ends with the left rule for a, for the elimination m whose
// major premise has the type a. Its other premises come from the parts of m. The left rules of LJ drop the formula
// they act on, except L→ in its left premise, so a case takes a second copy of a and contracts it afterwards. If
// cut is true, a is the cut formula, which g does not have, and the derivations of the parts are weakened by a.
func left(g cuho.Context, gamma []*P, m *cuho.Term, a, c *P, cut bool) *Deriv {
	rest := without(gamma, a)
	sub := func(x string, b *P, n *cuho.Term) *Deriv {
		h := g
		if x != "" {
			h = append(append(cuho.Context{}, g...), cuho.Binding{Name: x, Type: b})
		}
		d := fromTerm(h, n)
		if cut {
			d = Weaken(d, a)
		}
		return d
	}
	switch m.Kind {
	case cuho.App: // L→ from Γ ⇒ A and Γ', C ⇒ C
		return mk(gamma, c, LImp, a, sub("", nil, m.N), Id(rest, c))
	case cuho.Fst: // L∧ from Γ', A, B ⇒ A
		return mk(gamma, c, LAnd, a, Weaken(Id(rest, a.A), a.B))
	case cuho.Snd:
		return mk(gamma, c, LAnd, a, Id(with(rest, a.A), a.B))
	case cuho.Case: // L∨ on a second copy of a, from Γ, A ⇒ C and Γ, B ⇒ C, then contraction
		d := mk(with(gamma, a), c, LOr, a, sub(m.X, a.A, m.N), sub(m.Y, a.B, m.P))
		return Contract(d, a)
	}
	return mk(gamma, c, LBot, nil) // abort
}

// region cutel-to-nd
// ToTerm reads a proof term off a derivation of Γ ⇒ C in LJ, in a context that names the formulas of Γ: the right
// rules are the introductions, a left rule substitutes an elimination for the variables of its new formulas, and a
// cut on D becomes the detour (λd:D.N) M. A cut-free derivation gives a term with no detour.
func ToTerm(d *Deriv, g0 cuho.Context) (*cuho.Term, error) {
	fresh := 0
	var walk func(d *Deriv, g cuho.Context) (*cuho.Term, error)
	walk = func(d *Deriv, g cuho.Context) (*cuho.Term, error) {
		name := func(a *P) (string, cuho.Context, error) { // a variable of type a, and g without it
			for i := len(g) - 1; i >= 0; i-- {
				if cuho.Equal(g[i].Type, a) {
					rest := append(append(cuho.Context{}, g[:i]...), g[i+1:]...)
					return g[i].Name, rest, nil
				}
			}
			return "", nil, fmt.Errorf("%s at %s: no variable of type %s", d.Rule, d.Seq, a)
		}
		bind := func(h cuho.Context, as ...*P) (cuho.Context, []string) {
			h = append(cuho.Context{}, h...)
			var xs []string
			for _, a := range as {
				x := ""
				for x == "" || taken(g0, x) {
					fresh++
					x = fmt.Sprintf("x%d", fresh)
				}
				h, xs = append(h, cuho.Binding{Name: x, Type: a}), append(xs, x)
			}
			return h, xs
		}
		c := d.Seq.C
		switch d.Rule {
		case Ax:
			x, _, err := name(c)
			return cuho.Va(x), err
		case LBot:
			x, _, err := name(cuho.Falsum())
			return &cuho.Term{Kind: cuho.Abort, T: c, M: cuho.Va(x)}, err
		case RAnd:
			m, err := walk(d.Prem[0], g)
			if err != nil {
				return nil, err
			}
			n, err := walk(d.Prem[1], g)
			return &cuho.Term{Kind: cuho.Pair, M: m, N: n}, err
		case ROr1, ROr2:
			m, err := walk(d.Prem[0], g)
			if d.Rule == ROr1 {
				return &cuho.Term{Kind: cuho.Inl, T: c.B, M: m}, err
			}
			return &cuho.Term{Kind: cuho.Inr, T: c.A, M: m}, err
		case RImp:
			h, xs := bind(g, c.A)
			m, err := walk(d.Prem[0], h)
			return cuho.La(xs[0], c.A, m), err
		case Cut:
			m, err := walk(d.Prem[0], g)
			if err != nil {
				return nil, err
			}
			h, xs := bind(g, d.Main)
			n, err := walk(d.Prem[1], h)
			return cuho.Ap(cuho.La(xs[0], d.Main, n), m), err
		}
		a := d.Main
		y, rest, err := name(a)
		if err != nil {
			return nil, err
		}
		switch d.Rule {
		case LAnd:
			h, xs := bind(rest, a.A, a.B)
			m, err := walk(d.Prem[0], h)
			if err != nil {
				return nil, err
			}
			m = cuho.Subst(m, xs[0], &cuho.Term{Kind: cuho.Fst, M: cuho.Va(y)})
			return cuho.Subst(m, xs[1], &cuho.Term{Kind: cuho.Snd, M: cuho.Va(y)}), nil
		case LOr:
			h0, x0 := bind(rest, a.A)
			n, err := walk(d.Prem[0], h0)
			if err != nil {
				return nil, err
			}
			h1, x1 := bind(rest, a.B)
			p, err := walk(d.Prem[1], h1)
			return &cuho.Term{Kind: cuho.Case, M: cuho.Va(y), X: x0[0], N: n, Y: x1[0], P: p}, err
		}
		// L→: the left premise gives s : A, and the right premise is read with y s for its new B
		s, err := walk(d.Prem[0], g)
		if err != nil {
			return nil, err
		}
		h, xs := bind(rest, a.B)
		m, err := walk(d.Prem[1], h)
		if err != nil {
			return nil, err
		}
		return cuho.Subst(m, xs[0], cuho.Ap(cuho.Va(y), s)), nil
	}
	return walk(d, g0)
}

// taken reports whether g binds x.
func taken(g cuho.Context, x string) bool {
	for _, b := range g {
		if b.Name == x {
			return true
		}
	}
	return false
}

// endregion
