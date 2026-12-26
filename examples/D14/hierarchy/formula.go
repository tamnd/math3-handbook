// Package hierarchy has the programs of Chapter 4 of D14: a solver for formulas with two blocks
// of quantifiers, the binary search with an oracle, and the stages of the oracle B of Baker, Gill
// and Solovay.
package hierarchy

// Lit is a literal: the variable Var, negated if Neg is true. The variables are 0, 1, 2, ...
type Lit struct {
	Var int
	Neg bool
}

// DNF is a formula in disjunctive normal form: a list of terms, each a conjunction of literals.
type DNF [][]Lit

// Eval gives the value of f. The bit v of the word a is the value of the variable v.
func (f DNF) Eval(a uint64) bool {
	for _, term := range f {
		ok := true
		for _, l := range term {
			if (a>>l.Var&1 == 1) == l.Neg {
				ok = false
				break
			}
		}
		if ok {
			return true
		}
	}
	return false
}
