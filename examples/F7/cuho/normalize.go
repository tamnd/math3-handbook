package cuho

import (
	"fmt"
	"strings"
)

// FreeVars gives the set of free variables of m.
func FreeVars(m *Term) map[string]bool {
	out := map[string]bool{}
	var walk func(m *Term, bound map[string]int)
	walk = func(m *Term, bound map[string]int) {
		if m == nil {
			return
		}
		switch m.Kind {
		case Var:
			if bound[m.X] == 0 {
				out[m.X] = true
			}
		case Lam:
			bound[m.X]++
			walk(m.M, bound)
			bound[m.X]--
		case Case:
			walk(m.M, bound)
			bound[m.X]++
			walk(m.N, bound)
			bound[m.X]--
			bound[m.Y]++
			walk(m.P, bound)
			bound[m.Y]--
		default:
			walk(m.M, bound)
			walk(m.N, bound)
		}
	}
	walk(m, map[string]int{})
	return out
}

// fresh gives a variable with the name x and primes added that is not in avoid.
func fresh(x string, avoid map[string]bool) string {
	for avoid[x] {
		x += "'"
	}
	return x
}

// Subst gives m[x := n], renaming the bound variables of m that would capture a free variable of n.
func Subst(m *Term, x string, n *Term) *Term {
	fv := FreeVars(n)
	var sub func(m *Term) *Term
	// under substitutes in the body b of a binder of y; it renames y if y would capture a free variable of n
	under := func(y string, b *Term) (string, *Term) {
		if y == x {
			return y, b
		}
		if fv[y] && FreeVars(b)[x] {
			avoid := FreeVars(b)
			for v := range fv {
				avoid[v] = true
			}
			z := fresh(y, avoid)
			b = Subst(b, y, Va(z))
			y = z
		}
		return y, sub(b)
	}
	sub = func(m *Term) *Term {
		if m == nil {
			return nil
		}
		c := *m
		switch m.Kind {
		case Var:
			if m.X == x {
				return n
			}
			return m
		case Lam:
			c.X, c.M = under(m.X, m.M)
		case Case:
			c.M = sub(m.M)
			c.X, c.N = under(m.X, m.N)
			c.Y, c.P = under(m.Y, m.P)
		default:
			c.M, c.N = sub(m.M), sub(m.N)
		}
		return &c
	}
	return sub(m)
}

// elim reports whether m is an elimination, whose principal part is m.M: an application, fst, snd, case or abort.
func elim(m *Term) bool {
	return m.Kind == App || m.Kind == Fst || m.Kind == Snd || m.Kind == Case || m.Kind == Abort
}

// region cuho-detour
// contract gives the reduct of m if m is a detour, with the kind of the detour: an introduction followed by the
// elimination of the same connective (→, ∧, ∨), an elimination of the conclusion of ⊥E (⊥), or an elimination of
// the conclusion of ∨E (∨c, a commuting conversion). The context g gives the types of the free variables.
func contract(g Context, m *Term) (*Term, string) {
	if !elim(m) {
		return nil, ""
	}
	p := m.M
	switch {
	case m.Kind == App && p.Kind == Lam:
		return Subst(p.M, p.X, m.N), "→"
	case m.Kind == Fst && p.Kind == Pair:
		return p.M, "∧"
	case m.Kind == Snd && p.Kind == Pair:
		return p.N, "∧"
	case m.Kind == Case && p.Kind == Inl:
		return Subst(m.N, m.X, p.M), "∨"
	case m.Kind == Case && p.Kind == Inr:
		return Subst(m.P, m.Y, p.M), "∨"
	case p.Kind == Abort:
		a, err := TypeOf(g, m)
		if err != nil {
			panic(err)
		}
		return &Term{Kind: Abort, T: a, M: p.M}, "⊥"
	case p.Kind == Case:
		// E[case M of inl x ⇒ N | inr y ⇒ P] becomes case M of inl x ⇒ E[N] | inr y ⇒ E[P]; x and y are renamed
		// first if E has them free.
		avoid := FreeVars(m)
		c := *p
		if avoid[c.X] {
			z := fresh(c.X, avoid)
			c.N, c.X = Subst(c.N, c.X, Va(z)), z
		}
		if avoid[c.Y] {
			z := fresh(c.Y, avoid)
			c.P, c.Y = Subst(c.P, c.Y, Va(z)), z
		}
		e1, e2 := *m, *m
		e1.M, e2.M = c.N, c.P
		c.N, c.P = &e1, &e2
		return &c, "∨c"
	}
	return nil, ""
}

// Step contracts the leftmost outermost detour of m. It gives the reduct, the kind of the detour and its path, a
// string of 1, 2 and 3 for the parts M, N and P; ok is false if m is normal.
func Step(g Context, m *Term) (r *Term, kind, path string, ok bool) {
	if r, kind := contract(g, m); r != nil {
		return r, kind, "", true
	}
	parts := []**Term{&m.M, &m.N, &m.P}
	for i, q := range parts {
		if *q == nil {
			continue
		}
		h := g
		switch {
		case m.Kind == Lam && i == 0:
			h = g.extend(m.X, m.T)
		case m.Kind == Case && i > 0:
			s, err := TypeOf(g, m.M)
			if err != nil {
				panic(err)
			}
			if i == 1 {
				h = g.extend(m.X, s.A)
			} else {
				h = g.extend(m.Y, s.B)
			}
		}
		if s, kind, path, ok := Step(h, *q); ok {
			c := *m
			*([]**Term{&c.M, &c.N, &c.P}[i]) = s
			return &c, kind, fmt.Sprint(i+1) + path, true
		}
	}
	return m, "", "", false
}

// Normalize contracts detours, leftmost outermost first, until none is left or limit steps are done. It gives the
// terms of the reduction and the kinds of the steps.
func Normalize(g Context, m *Term, limit int) ([]*Term, []string, bool) {
	terms, kinds := []*Term{m}, []string{}
	for len(kinds) < limit {
		r, kind, _, ok := Step(g, m)
		if !ok {
			return terms, kinds, true
		}
		m = r
		terms, kinds = append(terms, m), append(kinds, kind)
	}
	return terms, kinds, false
}

// endregion

// Trace writes a reduction as Normalize gives it, one line for each term with the kind of the step that follows.
func Trace(terms []*Term, kinds []string) string {
	var b strings.Builder
	for i, m := range terms {
		k := "normal"
		if i < len(kinds) {
			k = kinds[i] + " detour"
		}
		fmt.Fprintf(&b, "%-2d %-10s %s\n", i, k, m)
	}
	return b.String()
}
