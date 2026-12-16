package arith

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F2/fol"
)

// Lang is the language of arithmetic of Definition def:pa-language, with the symbols 0, S, +, · and <.
var Lang = &fol.Language{Funcs: map[string]int{"0": 0, "S": 1, "+": 2, "·": 2}, Rels: map[string]int{"<": 2}}

// Value is the value of the term t in the standard model under the assignment s. A variable that is not in s has
// the value 0.
func Value(t *fol.Term, s map[string]uint64) uint64 {
	if t.IsVar() {
		return s[t.Var]
	}
	switch t.Fun {
	case "0":
		return 0
	case "S":
		return Value(t.Args[0], s) + 1
	case "+":
		return Value(t.Args[0], s) + Value(t.Args[1], s)
	case "·":
		return Value(t.Args[0], s) * Value(t.Args[1], s)
	}
	panic("arith: the symbol " + t.Fun + " is not in the language of arithmetic")
}

// bound returns t and ψ when the formula is a bounded quantifier ∀x (x < t → ψ) or ∃x (x < t ∧ ψ) and x does not
// occur in t (Definition def:pa-delta-zero).
func bound(f *fol.Formula) (*fol.Term, *fol.Formula, bool) {
	want := map[fol.Kind]fol.Kind{fol.All: fol.Imp, fol.Ex: fol.And}[f.Kind]
	g := f.A
	if g.Kind != want || g.A.Kind != fol.Atom || g.A.Rel != "<" {
		return nil, nil, false
	}
	x, t := g.A.Args[0], g.A.Args[1]
	if !x.IsVar() || x.Var != f.Var {
		return nil, nil, false
	}
	for _, v := range t.Vars() {
		if v == f.Var {
			return nil, nil, false
		}
	}
	return t, g.B, true
}

// IsDeltaZero reports whether each quantifier of f is bounded.
func IsDeltaZero(f *fol.Formula) bool {
	switch {
	case f.Kind == fol.Atom || f.Kind == fol.Eq || f.Kind == fol.Bot:
		return true
	case f.Kind == fol.Not:
		return IsDeltaZero(f.A)
	case f.Kind.IsBinary():
		return IsDeltaZero(f.A) && IsDeltaZero(f.B)
	}
	_, body, ok := bound(f)
	return ok && IsDeltaZero(body)
}

// Sat decides whether the standard model satisfies the Δ₀ formula f under the assignment s (Algorithm
// alg:pa-delta-zero). It returns an error at a quantifier that is not bounded. The map s is changed during the run
// and restored at the end.
func Sat(f *fol.Formula, s map[string]uint64) (bool, error) {
	switch f.Kind {
	case fol.Bot:
		return false, nil
	case fol.Eq:
		return Value(f.Args[0], s) == Value(f.Args[1], s), nil
	case fol.Atom:
		return Value(f.Args[0], s) < Value(f.Args[1], s), nil
	case fol.Not:
		v, err := Sat(f.A, s)
		return !v, err
	case fol.And, fol.Or, fol.Imp, fol.Iff:
		a, err := Sat(f.A, s)
		if err != nil {
			return false, err
		}
		b, err := Sat(f.B, s)
		return map[fol.Kind]bool{fol.And: a && b, fol.Or: a || b, fol.Imp: !a || b, fol.Iff: a == b}[f.Kind], err
	}
	// region bounded
	t, body, ok := bound(f)
	if !ok {
		return false, fmt.Errorf("arith: the quantifier %s%s is not bounded", map[fol.Kind]string{fol.All: "∀", fol.Ex: "∃"}[f.Kind], f.Var)
	}
	n := Value(t, s) // the bound, computed before x changes
	old, had := s[f.Var]
	defer func() {
		if had {
			s[f.Var] = old
		} else {
			delete(s, f.Var)
		}
	}()
	for a := uint64(0); a < n; a++ {
		s[f.Var] = a
		v, err := Sat(body, s)
		if err != nil {
			return false, err
		}
		if v == (f.Kind == fol.Ex) { // a witness for ∃, or a counterexample for ∀
			return v, nil
		}
	}
	return f.Kind == fol.All, nil
	// endregion
}
