package fol

import (
	"slices"
	"strconv"
)

// SubstTerm is the term u[t/x]: u with each occurrence of the variable x replaced by the term t.
func SubstTerm(u *Term, x string, t *Term) *Term {
	if u.IsVar() {
		if u.Var == x {
			return t
		}
		return u
	}
	args := make([]*Term, len(u.Args))
	for i, a := range u.Args {
		args[i] = SubstTerm(a, x, t)
	}
	return F(u.Fun, args...)
}

// Substitutable reports whether the term t is substitutable for the variable x in the formula f (Definition
// def:fol-substitutable): no free occurrence of x in f lies in the scope of a quantifier on a variable of t.
func Substitutable(f *Formula, x string, t *Term) bool {
	switch {
	case f.Kind == Atom || f.Kind == Eq || f.Kind == Bot:
		return true
	case f.Kind == Not:
		return Substitutable(f.A, x, t)
	case f.Kind.IsBinary():
		return Substitutable(f.A, x, t) && Substitutable(f.B, x, t)
	}
	if f.Var == x || !f.A.IsFree(x) {
		return true // x has no free occurrence in f
	}
	return !slices.Contains(t.Vars(), f.Var) && Substitutable(f.A, x, t)
}

// SubstNaive replaces each free occurrence of x in f by t, with no renaming. When t is not substitutable for x in f, a
// variable of t is captured and the result can mean something else (Figure fig:fol-capture).
func SubstNaive(f *Formula, x string, t *Term) *Formula {
	switch {
	case f.Kind == Atom || f.Kind == Eq:
		args := make([]*Term, len(f.Args))
		for i, a := range f.Args {
			args[i] = SubstTerm(a, x, t)
		}
		return &Formula{Kind: f.Kind, Rel: f.Rel, Args: args}
	case f.Kind == Bot:
		return f
	case f.Kind == Not:
		return Neg(SubstNaive(f.A, x, t))
	case f.Kind.IsBinary():
		return Binary(f.Kind, SubstNaive(f.A, x, t), SubstNaive(f.B, x, t))
	}
	if f.Var == x {
		return f
	}
	return &Formula{Kind: f.Kind, Var: f.Var, A: SubstNaive(f.A, x, t)}
}

// Fresh is the first of the variables z, u, v, w, v1, v2, ... that is not in the list used.
func Fresh(used []string) string {
	for _, z := range []string{"z", "u", "v", "w"} {
		if !slices.Contains(used, z) {
			return z
		}
	}
	for i := 1; ; i++ {
		if z := "v" + strconv.Itoa(i); !slices.Contains(used, z) {
			return z
		}
	}
}

// Subst is the formula f[t/x] with renaming (Algorithm alg:fol-substitute): each free occurrence of x in f is replaced
// by t, and a quantifier on a variable y of t whose scope has a free occurrence of x first gets a new variable z, so
// that no variable of t is captured. When t is substitutable for x in f, Subst and SubstNaive give the same formula.
func Subst(f *Formula, x string, t *Term) *Formula {
	// region subst
	switch {
	case f.Kind == Atom || f.Kind == Eq || f.Kind == Bot:
		return SubstNaive(f, x, t)
	case f.Kind == Not:
		return Neg(Subst(f.A, x, t))
	case f.Kind.IsBinary():
		return Binary(f.Kind, Subst(f.A, x, t), Subst(f.B, x, t))
	}
	y, body := f.Var, f.A // f is ∀y body or ∃y body
	if y == x || !body.IsFree(x) {
		return f // no free occurrence of x: nothing to replace
	}
	if slices.Contains(t.Vars(), y) { // y would capture a variable of t
		z := Fresh(append(append(t.Vars(), body.Vars()...), x))
		body = Subst(body, y, V(z)) // rename the bound variable y to z
		y = z
	}
	return &Formula{Kind: f.Kind, Var: y, A: Subst(body, x, t)}
	// endregion
}
