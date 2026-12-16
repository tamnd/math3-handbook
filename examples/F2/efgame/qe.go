package efgame

import (
	"fmt"
	"slices"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F2/fol"
)

// An atom of a formula about an order is u < v (Less true) or u = v (Less false), with variables u and v. A
// conjunction is a list of atoms, and a formula in normal form is a list of conjunctions, read as their disjunction.
type atom struct {
	Less bool
	U, V string
}
type conj []atom

var top = fol.Neg(fol.Falsum())

func isTop(f *fol.Formula) bool { return f.Kind == fol.Not && f.A.Kind == fol.Bot }

// Eliminate returns a formula with no quantifiers that is equivalent to f in each dense linear order without
// endpoints, with the same free variables or fewer (Algorithm alg:dfn-dlo-qe, Theorem thm:dfn-dlo-qe). The formula
// f is in the language {<}, so its terms are variables.
func Eliminate(f *fol.Formula) *fol.Formula {
	switch f.Kind {
	case fol.Atom, fol.Eq, fol.Bot:
		return f
	case fol.Not:
		return fol.Neg(Eliminate(f.A))
	case fol.All: // ∀x ψ is ¬∃x ¬ψ
		return fol.Neg(build(exists(f.Var, normal(fol.Neg(Eliminate(f.A)), true))))
	case fol.Ex:
		return build(exists(f.Var, normal(Eliminate(f.A), true)))
	}
	return fol.Binary(f.Kind, Eliminate(f.A), Eliminate(f.B))
}

// normal writes a formula with no quantifiers as a disjunction of conjunctions of atoms, when pos is true, and its
// negation, when pos is false. In a linear order ¬(u < v) is (v < u ∨ u = v) and ¬(u = v) is (u < v ∨ v < u), so no
// negated atoms are needed.
func normal(f *fol.Formula, pos bool) []conj {
	switch f.Kind {
	case fol.Bot:
		if pos {
			return nil
		}
		return []conj{{}}
	case fol.Eq, fol.Atom:
		if f.Kind == fol.Atom && f.Rel != "<" {
			panic("efgame: the language of orders has only <, not " + f.Rel)
		}
		u, v := f.Args[0].Var, f.Args[1].Var
		if u == "" || v == "" {
			panic(fmt.Sprintf("efgame: the terms of %s must be variables", f))
		}
		switch {
		case pos:
			return []conj{{{f.Kind == fol.Atom, u, v}}}
		case f.Kind == fol.Atom:
			return []conj{{{true, v, u}}, {{false, u, v}}}
		}
		return []conj{{{true, u, v}}, {{true, v, u}}}
	case fol.Not:
		return normal(f.A, !pos)
	}
	a, b := f.A, f.B
	switch f.Kind {
	case fol.Imp: // (φ → ψ) is (¬φ ∨ ψ)
		return orAnd(normal(a, !pos), normal(b, pos), pos)
	case fol.Iff: // (φ ↔ ψ) is ((φ ∧ ψ) ∨ (¬φ ∧ ¬ψ))
		both := append(product(normal(a, true), normal(b, true)), product(normal(a, false), normal(b, false))...)
		if pos {
			return both
		}
		return append(product(normal(a, true), normal(b, false)), product(normal(a, false), normal(b, true))...)
	case fol.And:
		return orAnd(normal(a, pos), normal(b, pos), !pos)
	case fol.Or:
		return orAnd(normal(a, pos), normal(b, pos), pos)
	}
	panic("efgame: normal needs a formula with no quantifiers")
}

// orAnd is the disjunction of p and q when or is true, and their conjunction otherwise.
func orAnd(p, q []conj, or bool) []conj {
	if or {
		return append(p, q...)
	}
	return product(p, q)
}

// product is the conjunction of two disjunctions, by the distributive law.
func product(p, q []conj) []conj {
	var out []conj
	for _, c := range p {
		for _, d := range q {
			out = append(out, append(slices.Clone(c), d...))
		}
	}
	return out
}

// exists removes ∃x from a disjunction of conjunctions, one conjunction at a time, since ∃x distributes over ∨.
func exists(x string, p []conj) []conj {
	var out []conj
	seen := make(map[string]bool)
	for _, c := range p {
		d, ok := existsConj(x, c)
		if !ok {
			continue
		}
		key := slices.Clone(d)
		slices.SortFunc(key, func(a, b atom) int { return strings.Compare(fmt.Sprint(a), fmt.Sprint(b)) })
		if k := fmt.Sprint(key); !seen[k] { // drop a conjunction that is already in the list
			seen[k] = true
			out = append(out, d)
		}
	}
	return out
}

// existsConj returns a conjunction without x that is equivalent to ∃x c in each dense linear order without
// endpoints, and false as its second value when ∃x c is false in all of them.
func existsConj(x string, c conj) (conj, bool) {
	// region exists
	var rest conj
	var below, above []string // the y with y < x, and the z with x < z
	for _, a := range c {
		switch {
		case a.U == x && a.V == x:
			if a.Less { // x < x is false
				return nil, false
			}
		case !a.Less && (a.U == x || a.V == x): // x = y: put y for x everywhere
			y := a.U
			if y == x {
				y = a.V
			}
			return substitute(c, x, y)
		case a.Less && a.V == x:
			below = append(below, a.U)
		case a.Less && a.U == x:
			above = append(above, a.V)
		default:
			rest = append(rest, a)
		}
	}
	// some x lies above each y and below each z exactly when each y lies below each z
	for _, y := range below {
		for _, z := range above {
			rest = append(rest, atom{true, y, z})
		}
	}
	return clean(rest)
	// endregion
}

// substitute puts y for x in each atom of c, and then cleans the result.
func substitute(c conj, x, y string) (conj, bool) {
	d := make(conj, len(c))
	for i, a := range c {
		if a.U == x {
			a.U = y
		}
		if a.V == x {
			a.V = y
		}
		d[i] = a
	}
	return clean(d)
}

// clean drops the atoms u = u and repeated atoms, and reports false when an atom u < u makes the conjunction false.
func clean(c conj) (conj, bool) {
	var out conj
	for _, a := range c {
		if a.U == a.V {
			if a.Less {
				return nil, false
			}
			continue
		}
		if !slices.Contains(out, a) {
			out = append(out, a)
		}
	}
	return out, true
}

// build writes a disjunction of conjunctions as a formula: ⊥ for no conjunctions and ¬⊥ for an empty conjunction.
func build(p []conj) *fol.Formula {
	var out *fol.Formula
	for _, c := range p {
		var f *fol.Formula
		for _, a := range c {
			g := fol.Equals(fol.V(a.U), fol.V(a.V))
			if a.Less {
				g = fol.R("<", fol.V(a.U), fol.V(a.V))
			}
			if f == nil {
				f = g
			} else {
				f = fol.Conj(f, g)
			}
		}
		if f == nil {
			return top
		}
		if out == nil {
			out = f
		} else {
			out = fol.Disj(out, f)
		}
	}
	if out == nil {
		return fol.Falsum()
	}
	return out
}

// SatQ reports whether (ℚ, <) satisfies f when each free variable x of f has the value s[x]. At a quantifier it
// tries finitely many values: those of s, one point between each two neighbours among them, and one point below and
// one above all of them. Each rational has the same place relative to the values of s as one of these points, and an
// automorphism of (ℚ, <) that fixes the values of s moves it to that point, so by Theorem thm:dfn-automorphism the
// finite search gives the right answer.
func SatQ(f *fol.Formula, s map[string]float64) bool {
	switch f.Kind {
	case fol.Bot:
		return false
	case fol.Eq:
		return s[f.Args[0].Var] == s[f.Args[1].Var]
	case fol.Atom:
		return s[f.Args[0].Var] < s[f.Args[1].Var]
	case fol.Not:
		return !SatQ(f.A, s)
	case fol.And:
		return SatQ(f.A, s) && SatQ(f.B, s)
	case fol.Or:
		return SatQ(f.A, s) || SatQ(f.B, s)
	case fol.Imp:
		return !SatQ(f.A, s) || SatQ(f.B, s)
	case fol.Iff:
		return SatQ(f.A, s) == SatQ(f.B, s)
	}
	old, had := s[f.Var]
	delete(s, f.Var)
	result := f.Kind == fol.All
	for _, q := range candidates(s) {
		s[f.Var] = q
		if SatQ(f.A, s) != result {
			result = !result
			break
		}
	}
	delete(s, f.Var)
	if had {
		s[f.Var] = old
	}
	return result
}

// candidates lists the values of s, the midpoints of neighbouring values, and one value below and one above all.
func candidates(s map[string]float64) []float64 {
	var vals []float64
	for _, v := range s {
		vals = append(vals, v)
	}
	slices.Sort(vals)
	vals = slices.Compact(vals)
	if len(vals) == 0 {
		return []float64{0}
	}
	out := []float64{vals[0] - 1, vals[len(vals)-1] + 1}
	for i, v := range vals {
		out = append(out, v)
		if i > 0 {
			out = append(out, (vals[i-1]+v)/2)
		}
	}
	return out
}
