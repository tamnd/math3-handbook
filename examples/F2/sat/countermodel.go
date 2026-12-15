package sat

import "github.com/tamnd/math3-handbook/examples/F2/formula"

// Countermodel searches for an assignment that satisfies each formula of gamma and gives phi the value 0 (Algorithm
// alg:psc-countermodel of F2, Chapter 4). It returns such an assignment and true when there is one, so that gamma does
// not entail phi and, by soundness, phi is not derivable from gamma. It returns false when gamma entails phi. The
// assignment gives values to the variables of gamma and phi.
func Countermodel(gamma []*formula.Formula, phi *formula.Formula) (formula.Assignment, bool) {
	// region countermodel
	var vs Vars
	var c CNF
	for _, g := range gamma {
		c = append(c, Tseitin(g, &vs)...)
	}
	c = append(c, Tseitin(formula.Neg(phi), &vs)...)
	v, ok := DPLL(c, len(vs.Names), &Stats{})
	if !ok {
		return nil, false // Γ ∪ {¬φ} is unsatisfiable, so Γ ⊨ φ
	}
	a := formula.Assignment{}
	for k, name := range vs.Names {
		if name[0] != '_' { // skip the new variables of the Tseitin transformation
			a[name] = v[k+1]
		}
	}
	return a, true
	// endregion
}

// Branch searches the tree of partial assignments of gamma for a branch of full length: an assignment to the
// variables vars that satisfies each formula of gamma. A node of depth n gives values to vars[0], ..., vars[n-1],
// with 0 to the left and 1 to the right. It is cut when a formula of gamma whose variables are all among these has
// the value 0. Branch returns the assignment, the number of nodes that it visits, and whether there is such a branch.
// Each variable of gamma must be in vars.
func Branch(gamma []*formula.Formula, vars []string) (formula.Assignment, int, bool) {
	pos := map[string]int{}
	for i, x := range vars {
		pos[x] = i + 1
	}
	at := make([][]*formula.Formula, len(vars)+1) // at[n]: the formulas that get their value at depth n
	for _, g := range gamma {
		d := 0
		for _, x := range g.Vars() {
			if pos[x] == 0 {
				panic("Branch: the variable " + x + " is not in vars")
			}
			d = max(d, pos[x])
		}
		at[d] = append(at[d], g)
	}
	v := formula.Assignment{}
	nodes := 0
	var walk func(n int) bool
	walk = func(n int) bool {
		// region branch
		nodes++
		for _, g := range at[n] {
			if g.Eval(v) == 0 {
				return false // the node is cut: a formula of Γ is false under it
			}
		}
		if n == len(vars) {
			return true // a branch of full length
		}
		for _, b := range []int{0, 1} {
			v[vars[n]] = b
			if walk(n + 1) {
				return true
			}
		}
		delete(v, vars[n])
		return false
		// endregion
	}
	if walk(0) {
		return v, nodes, true
	}
	return nil, nodes, false
}
