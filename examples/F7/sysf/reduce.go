package sysf

import (
	"fmt"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/ulc"
)

// Unfold replaces each name of Defs in m by its body.
func Unfold(m *Term) *Term {
	switch m.Kind {
	case Const:
		return Unfold(m.M)
	case Lam:
		return La(m.Name, m.Ann, Unfold(m.M))
	case TLam:
		return TL(m.Name, Unfold(m.M))
	case App:
		return Ap(Unfold(m.M), Unfold(m.N))
	case TApp:
		return TA(Unfold(m.M), m.Ann)
	}
	return m
}

// fv says whether the term variable x is free in m, and ftv whether the type
// variable x is free in m.
func fv(x string, m *Term) bool {
	switch m.Kind {
	case Var:
		return m.Name == x
	case Lam:
		return m.Name != x && fv(x, m.M)
	case TLam, TApp:
		return fv(x, m.M)
	case App:
		return fv(x, m.M) || fv(x, m.N)
	}
	return false
}

func ftv(x string, m *Term) bool {
	switch m.Kind {
	case Lam:
		return FTV(x, m.Ann) || ftv(x, m.M)
	case TLam:
		return m.Name != x && ftv(x, m.M)
	case TApp:
		return FTV(x, m.Ann) || ftv(x, m.M)
	case App:
		return ftv(x, m.M) || ftv(x, m.N)
	}
	return false
}

// region sysf-subst
// Subst gives m[x := n], and SubstT gives m[X := b] for a type variable X.
// Both rename a binder of m that would capture a free variable of n or b.
func Subst(m *Term, x string, n *Term) *Term {
	switch m.Kind {
	case Var:
		if m.Name == x {
			return n
		}
		return m
	case App:
		return Ap(Subst(m.M, x, n), Subst(m.N, x, n))
	case TApp:
		return TA(Subst(m.M, x, n), m.Ann)
	case Lam:
		if m.Name == x || !fv(x, m.M) {
			return m
		}
		y, body := m.Name, m.M
		if fv(y, n) {
			y = fresh(y, func(z string) bool { return fv(z, n) || fv(z, body) })
			body = Subst(body, m.Name, Va(y))
		}
		return La(y, m.Ann, Subst(body, x, n))
	case TLam:
		y, body := m.Name, m.M
		if ftv(y, n) {
			y = fresh(y, func(z string) bool { return ftv(z, n) || ftv(z, body) })
			body = SubstT(body, m.Name, TV(y))
		}
		return TL(y, Subst(body, x, n))
	}
	return m
}

func SubstT(m *Term, x string, b *Type) *Term {
	switch m.Kind {
	case App:
		return Ap(SubstT(m.M, x, b), SubstT(m.N, x, b))
	case TApp:
		return TA(SubstT(m.M, x, b), TSubst(m.Ann, x, b))
	case Lam:
		return La(m.Name, TSubst(m.Ann, x, b), SubstT(m.M, x, b))
	case TLam:
		if m.Name == x || !ftv(x, m.M) {
			return m
		}
		y, body := m.Name, m.M
		if FTV(y, b) {
			y = fresh(y, func(z string) bool { return FTV(z, b) || ftv(z, body) })
			body = SubstT(body, m.Name, TV(y))
		}
		return TL(y, SubstT(body, x, b))
	}
	return m
}

// endregion

// region sysf-step
// Step contracts the leftmost outermost redex of m: a β-redex (λx:A.M) N,
// which gives M[x := N], or a type redex (ΛX.M) [A], which gives M[X := A].
// It names the kind of the step, "β" or "β∀", and gives false when m is
// normal. The names of Defs must be unfolded first.
func Step(m *Term) (*Term, string, bool) {
	switch m.Kind {
	case App:
		if m.M.Kind == Lam {
			return Subst(m.M.M, m.M.Name, m.N), "β", true
		}
		if n, k, ok := Step(m.M); ok {
			return Ap(n, m.N), k, true
		}
		if n, k, ok := Step(m.N); ok {
			return Ap(m.M, n), k, true
		}
	case TApp:
		if m.M.Kind == TLam {
			return SubstT(m.M.M, m.M.Name, m.Ann), "β∀", true
		}
		if n, k, ok := Step(m.M); ok {
			return TA(n, m.Ann), k, true
		}
	case Lam:
		if n, k, ok := Step(m.M); ok {
			return La(m.Name, m.Ann, n), k, true
		}
	case TLam:
		if n, k, ok := Step(m.M); ok {
			return TL(m.Name, n), k, true
		}
	}
	return m, "", false
}

// endregion

// Reduction is a reduction of a typed term by Step: the terms, the kind of
// each step, and whether the last term is normal.
type Reduction struct {
	Terms  []*Term
	Kinds  []string
	Normal bool
}

// Reduce unfolds the names of m and runs Step at most limit times.
func Reduce(m *Term, limit int) Reduction {
	m = Unfold(m)
	r := Reduction{Terms: []*Term{m}}
	for len(r.Kinds) < limit {
		n, k, ok := Step(m)
		if !ok {
			r.Normal = true
			return r
		}
		m = n
		r.Terms, r.Kinds = append(r.Terms, m), append(r.Kinds, k)
	}
	_, _, more := Step(m)
	r.Normal = !more
	return r
}

// Count gives the numbers of β-steps and of β∀-steps.
func (r Reduction) Count() (beta, tbeta int) {
	for _, k := range r.Kinds {
		if k == "β" {
			beta++
		} else {
			tbeta++
		}
	}
	return
}

// region sysf-erase
// Erase removes the types of m: λx:A.M becomes λx.M, and ΛX.M and M [A]
// become M. The names of Defs are unfolded.
func Erase(m *Term) *ulc.Named {
	switch m.Kind {
	case Var:
		return ulc.NVar(m.Name)
	case Lam:
		return ulc.NLam(m.Name, Erase(m.M))
	case App:
		return ulc.NApp(Erase(m.M), Erase(m.N))
	}
	return Erase(m.M) // TLam, TApp and Const
}

// endregion

// Normalize erases m and reduces it in normal order, at most limit steps. It
// gives the normal form, the number of steps, and whether the form is normal.
func Normalize(m *Term, limit int) (*ulc.Term, int, bool) {
	ts, ok := ulc.Reduce(ulc.NormalOrder, ulc.ToIndex(Erase(m)), limit)
	return ts[len(ts)-1], len(ts) - 1, ok
}

// Value reads an erased normal form by the type of the term: a numeral for
// Nat and a Boolean for Bool. The erased term alone does not say which, since
// false and 0 both erase to λx.λy.y. Other forms are printed as terms.
func Value(a *Type, n *ulc.Term) string {
	switch a.String() {
	case "Nat":
		if k, ok := DecodeNat(n); ok {
			return fmt.Sprint(k)
		}
	case "Bool":
		if b, ok := DecodeBool(n); ok {
			return fmt.Sprint(b)
		}
	}
	return ulc.Show(n)
}

// app applies the erased term ms[0] to the rest of ms.
func app(ms ...*ulc.Named) *ulc.Named {
	m := ms[0]
	for _, n := range ms[1:] {
		m = ulc.NApp(m, n)
	}
	return m
}

// list is the erased list of xs, built with cons and nil.
func list(xs ...*ulc.Named) *ulc.Named {
	m := Erase(defs["nil"])
	for i := len(xs) - 1; i >= 0; i-- {
		m = app(Erase(defs["cons"]), xs[i], m)
	}
	return m
}

// nf is the normal form of an erased term in normal order.
func nf(m *ulc.Named) *ulc.Term {
	ts, _ := ulc.Reduce(ulc.NormalOrder, ulc.ToIndex(m), 10000)
	return ts[len(ts)-1]
}

// region sysf-free
// FreeTheorem gives the erased normal forms of map f (r l) and
// r l' [List] cons nil, for l = [u, v, w] and l' = [f u, f v, f w],
// and whether they are equal.
func FreeTheorem(r *Term) (lhs, rhs *ulc.Term, equal bool) {
	f, u, v, w := ulc.NVar("f"), ulc.NVar("u"), ulc.NVar("v"), ulc.NVar("w")
	l := list(u, v, w)
	l2 := list(app(f, u), app(f, v), app(f, w))
	left := app(Erase(defs["map"]), f, app(Erase(r), l))
	right := app(Erase(r), l2, Erase(defs["cons"]), Erase(defs["nil"]))
	lhs, rhs = nf(left), nf(right)
	return lhs, rhs, ulc.Equal(lhs, rhs)
}

// endregion

// Show prints a reduction, one term on each line with its number and the
// kind of the step that reached it.
func (r Reduction) String() string {
	var b strings.Builder
	for i, t := range r.Terms {
		k := ""
		if i > 0 {
			k = r.Kinds[i-1]
		}
		fmt.Fprintf(&b, "%-3d %-3s %s\n", i, k, t)
	}
	return b.String()
}
