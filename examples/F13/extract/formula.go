package extract

import "slices"

// Op is the outermost sign of a formula.
type Op int

// The signs. An equation is between terms of type N.
const (
	Eq Op = iota
	Bot
	And
	Or
	Imp
	All
	Ex
)

// Formula is a formula of arithmetic in all finite types. A quantifier has
// its variable in X and its body in A.
type Formula struct {
	Op   Op
	S, T *Term
	A, B *Formula
	X    *Term
}

// Equal is s = t.
func Equal(s, t *Term) *Formula { return &Formula{Op: Eq, S: s, T: t} }

// LessEq is s <= t, which is an equation for the difference.
func LessEq(s, t *Term) *Formula { return Equal(Monus(s, t), O) }

// False is falsity.
var False = &Formula{Op: Bot}

// Conj is A and B.
func Conj(a, b *Formula) *Formula { return &Formula{Op: And, A: a, B: b} }

// Disj is A or B.
func Disj(a, b *Formula) *Formula { return &Formula{Op: Or, A: a, B: b} }

// Then is A -> B.
func Then(a, b *Formula) *Formula { return &Formula{Op: Imp, A: a, B: b} }

// Not is A -> falsity.
func Not(a *Formula) *Formula { return Then(a, False) }

// Forall is "for all x, A".
func Forall(x *Term, a *Formula) *Formula { return &Formula{Op: All, X: x, A: a} }

// Exists is "there is an x with A".
func Exists(x *Term, a *Formula) *Formula { return &Formula{Op: Ex, X: x, A: a} }

// Subst puts u for the free variable x in f.
func Subst(f *Formula, x string, u *Term) *Formula {
	switch f.Op {
	case Eq:
		return Equal(Replace(f.S, x, u), Replace(f.T, x, u))
	case Bot:
		return f
	case All, Ex:
		if f.X.Name == x {
			return f
		}
		y := newVar(f.X.Name, f.X.Type)
		return &Formula{Op: f.Op, X: y, A: Subst(Subst(f.A, f.X.Name, y), x, u)}
	}
	return &Formula{Op: f.Op, A: Subst(f.A, x, u), B: Subst(f.B, x, u)}
}

// Same says if two formulas agree up to the names of bound variables.
func Same(f, g *Formula) bool { return sameFormula(f, g, nil) }

type pair struct{ a, b string }

func sameFormula(f, g *Formula, bound []pair) bool {
	if f.Op != g.Op {
		return false
	}
	switch f.Op {
	case Eq:
		return sameTerm(f.S, g.S, bound) && sameTerm(f.T, g.T, bound)
	case Bot:
		return true
	case All, Ex:
		return f.X.Type.String() == g.X.Type.String() &&
			sameFormula(f.A, g.A, append(slices.Clone(bound), pair{f.X.Name, g.X.Name}))
	}
	return sameFormula(f.A, g.A, bound) && sameFormula(f.B, g.B, bound)
}

func sameTerm(s, t *Term, bound []pair) bool {
	if s == nil || t == nil {
		return s == t
	}
	if s.Kind != t.Kind {
		return false
	}
	switch s.Kind {
	case Variable:
		for i := len(bound) - 1; i >= 0; i-- {
			if bound[i].a == s.Name || bound[i].b == t.Name {
				return bound[i].a == s.Name && bound[i].b == t.Name
			}
		}
		return s.Name == t.Name
	case Lambda:
		return sameTerm(s.A, t.A, append(slices.Clone(bound), pair{s.Name, t.Name}))
	}
	return sameTerm(s.A, t.A, bound) && sameTerm(s.B, t.B, bound) && sameTerm(s.C, t.C, bound)
}

// Types gives the types of the witnesses and of the challenges of f.
func Types(f *Formula) (wit, chal []*Type) {
	switch f.Op {
	case Eq, Bot:
		return nil, nil
	case All:
		w, c := Types(f.A)
		return under([]*Type{f.X.Type}, w), append([]*Type{f.X.Type}, c...)
	case Ex:
		w, c := Types(f.A)
		return append([]*Type{f.X.Type}, w...), c
	}
	u, x := Types(f.A)
	v, y := Types(f.B)
	switch f.Op {
	case Or:
		return slices.Concat([]*Type{Nat}, u, v), slices.Concat(x, y)
	case Imp:
		return slices.Concat(under(u, v), under(u, under(y, x))), slices.Concat(u, y)
	}
	return slices.Concat(u, v), slices.Concat(x, y)
}

// under gives the types a1 -> ... -> ak -> b for each b in bs.
func under(as, bs []*Type) []*Type {
	var out []*Type
	for _, b := range bs {
		for _, a := range slices.Backward(as) {
			b = Arrow(a, b)
		}
		out = append(out, b)
	}
	return out
}

// region matrix

// Matrix is the formula f_D for the witnesses w and the challenges c.
func Matrix(f *Formula, w, c []*Term) *Formula {
	switch f.Op {
	case Eq, Bot:
		return f
	case All:
		return Matrix(Subst(f.A, f.X.Name, c[0]), each(w, c[0]), c[1:])
	case Ex:
		return Matrix(Subst(f.A, f.X.Name, w[0]), w[1:], c)
	}
	wa, ca := Types(f.A)
	wb, _ := Types(f.B)
	switch f.Op {
	case And:
		return Conj(Matrix(f.A, w[:len(wa)], c[:len(ca)]), Matrix(f.B, w[len(wa):], c[len(ca):]))
	case Or:
		z, u, v := Equal(w[0], O), w[1:1+len(wa)], w[1+len(wa):]
		return Conj(Then(z, Matrix(f.A, u, c[:len(ca)])), Then(Not(z), Matrix(f.B, v, c[len(ca):])))
	}
	u, y := c[:len(wa)], c[len(wa):]
	V, X := w[:len(wb)], w[len(wb):]
	return Then(Matrix(f.A, u, each(X, c...)), Matrix(f.B, each(V, u...), y))
}

// endregion

// each applies all terms of a list to the same arguments.
func each(fs []*Term, args ...*Term) []*Term {
	var out []*Term
	for _, f := range fs {
		out = append(out, Ap(f, args...))
	}
	return out
}

// Chi is the characteristic term of a formula without quantifiers and
// without "or": 1 if the formula holds and 0 if not.
func Chi(f *Formula) *Term {
	switch f.Op {
	case Eq:
		return Monus(Num(1), Add(Monus(f.S, f.T), Monus(f.T, f.S)))
	case Bot:
		return O
	case And:
		return Mul(Chi(f.A), Chi(f.B))
	case Imp:
		return Monus(Num(1), Mul(Chi(f.A), Monus(Num(1), Chi(f.B))))
	}
	panic("Chi: quantifier or disjunction")
}

// Holds says if a formula without quantifiers is true for the values in e.
func Holds(f *Formula, e *Env) bool {
	switch f.Op {
	case Eq:
		return Eval(f.S, e) == Eval(f.T, e)
	case Bot:
		return false
	case And:
		return Holds(f.A, e) && Holds(f.B, e)
	case Or:
		return Holds(f.A, e) || Holds(f.B, e)
	case Imp:
		return !Holds(f.A, e) || Holds(f.B, e)
	}
	panic("Holds: quantifier")
}
