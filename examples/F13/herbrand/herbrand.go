// Package herbrand finds the instances of Herbrand's theorem, F13, Theorem thm:focl-herbrand, by search
// (Algorithm alg:focl-herbrand). The formulas and the test for validity come from the package cutelim.
package herbrand

import (
	"slices"

	"github.com/tamnd/math3-handbook/examples/F13/cutelim"
)

// A Problem asks for instances of the formulas of Gamma that are valid together. Each formula has the form
// ∃x1 ... ∃xn A with A free of quantifiers and without free variables. A universal axiom B enters as Not(B). Funcs
// gives the arity of each function symbol, 0 for a constant, in the order in which the terms are made.
type Problem struct {
	Gamma []*cutelim.Formula
	Funcs []Func
}

// A Func is a function symbol with its arity.
type Func struct {
	Name  string
	Arity int
}

// tuples calls visit for each choice of n members of ts.
func tuples(ts []cutelim.Term, n int, visit func([]cutelim.Term)) {
	if n == 0 {
		visit(nil)
		return
	}
	tuples(ts, n-1, func(us []cutelim.Term) {
		for _, t := range ts {
			visit(append(slices.Clone(us), t))
		}
	})
}

// Terms lists the closed terms whose depth is at most depth, the small depths first. A constant has the depth 0.
func Terms(funcs []Func, depth int) []cutelim.Term {
	var ts []cutelim.Term
	seen := map[string]bool{}
	for d := 0; d <= depth; d++ {
		old := slices.Clone(ts)
		for _, f := range funcs {
			tuples(old, f.Arity, func(us []cutelim.Term) {
				t := cutelim.F(f.Name, us...)
				if !seen[t.String()] {
					seen[t.String()] = true
					ts = append(ts, t)
				}
			})
		}
	}
	return ts
}

// Instances gives the instances of f for all choices of terms from ts.
func Instances(f *cutelim.Formula, ts []cutelim.Term) []*cutelim.Formula {
	if f.QF() {
		return []*cutelim.Formula{f}
	}
	var out []*cutelim.Formula
	for _, t := range ts {
		out = append(out, Instances(f.Inst(t), ts)...)
	}
	return out
}

// region search

// Search tries the terms of depth 0, 1, ..., limit. It returns a list of instances that is valid together and from
// which no member can be left out. It returns nil when it finds none; then the problem may still have a solution
// with deeper terms.
func Search(p Problem, limit int) []*cutelim.Formula {
	for depth := 0; depth <= limit; depth++ {
		ts := Terms(p.Funcs, depth)
		var s cutelim.Sequent
		for _, f := range p.Gamma {
			s = s.Plus(Instances(f, ts)...)
		}
		if !cutelim.ValidQF(s) {
			continue
		}
		for _, f := range slices.Clone(s) {
			if r := s.Minus(f); cutelim.ValidQF(r) {
				s = r
			}
		}
		return s
	}
	return nil
}

// endregion

// Fewest is the least number of instances of f with terms from ts that are valid together with side, or 0 when no
// number up to limit is enough.
func Fewest(f *cutelim.Formula, side cutelim.Sequent, ts []cutelim.Term, limit int) (int, []*cutelim.Formula) {
	all := Instances(f, ts)
	var choose func(from, n int, s []*cutelim.Formula) []*cutelim.Formula
	choose = func(from, n int, s []*cutelim.Formula) []*cutelim.Formula {
		if n == 0 {
			if cutelim.ValidQF(side.Plus(s...)) {
				return s
			}
			return nil
		}
		for i := from; i+n <= len(all); i++ {
			if r := choose(i+1, n-1, append(slices.Clone(s), all[i])); r != nil {
				return r
			}
		}
		return nil
	}
	for n := 1; n <= limit; n++ {
		if r := choose(0, n, nil); r != nil {
			return n, r
		}
	}
	return 0, nil
}
