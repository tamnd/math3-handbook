package sat

import "github.com/tamnd/math3-handbook/examples/F2/formula"

// Tseitin is a CNF that is satisfiable exactly when f is (Proposition prop:bool-tseitin), by Algorithm
// alg:bool-tseitin. Each node of the tree of f that is not a variable gets a new variable x and at most four clauses
// that say x ↔ (the node), and one more clause asserts the variable of the root. So the CNF has length linear in f.
func Tseitin(f *formula.Formula, vs *Vars) CNF {
	var out CNF
	root := tseitin(f, vs, &out)
	return append(out, Clause{root})
}

// tseitin adds the clauses of the node f and of the nodes below it to out, and returns the literal of the node.
func tseitin(f *formula.Formula, vs *Vars, out *CNF) Lit {
	// region tseitin
	if f.Kind == formula.Var {
		return vs.Lit(f.Name, false)
	}
	x := vs.Fresh()
	add := func(cs ...Clause) { *out = append(*out, cs...) }
	switch f.Kind {
	case formula.Bot: // x ↔ ⊥
		add(Clause{-x})
		return x
	case formula.Not: // x ↔ ¬a
		a := tseitin(f.A, vs, out)
		add(Clause{-x, -a}, Clause{x, a})
		return x
	}
	a, b := tseitin(f.A, vs, out), tseitin(f.B, vs, out)
	switch f.Kind {
	case formula.And: // x ↔ (a ∧ b)
		add(Clause{-x, a}, Clause{-x, b}, Clause{x, -a, -b})
	case formula.Or: // x ↔ (a ∨ b)
		add(Clause{-x, a, b}, Clause{x, -a}, Clause{x, -b})
	case formula.Imp: // x ↔ (a → b)
		add(Clause{-x, -a, b}, Clause{x, a}, Clause{x, -b})
	case formula.Iff: // x ↔ (a ↔ b)
		add(Clause{-x, -a, b}, Clause{-x, a, -b}, Clause{x, a, b}, Clause{x, -a, -b})
	}
	return x
	// endregion
}
