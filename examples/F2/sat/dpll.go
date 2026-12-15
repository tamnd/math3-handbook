package sat

// Stats counts the work of DPLL: Calls is the number of calls of the search, the nodes of its search tree.
type Stats struct{ Calls int }

// DPLL decides whether a CNF with the variables 1, ..., n is satisfiable (Algorithm alg:bool-dpll). When it is, DPLL
// returns a satisfying assignment v, with v[k] the value of the variable k.
func DPLL(c CNF, n int, st *Stats) ([]int, bool) {
	v := make([]int, n+1)
	if dpll(c, v, st) {
		return v, true
	}
	return nil, false
}

// dpll searches for an assignment that satisfies c, and records the values that it sets in v.
func dpll(c CNF, v []int, st *Stats) bool {
	// region dpll
	st.Calls++
	for {
		if len(c) == 0 {
			return true // no clause is left: each clause is satisfied
		}
		l, ok := Lit(0), false
		for _, cl := range c {
			if len(cl) == 0 {
				return false // an empty clause: this branch fails
			}
			if len(cl) == 1 {
				l, ok = cl[0], true // a unit clause
			}
		}
		if !ok {
			l, ok = pure(c)
		}
		if !ok {
			break
		}
		c = assign(c, l, v) // unit propagation, or a pure literal
	}
	l := c[0][0] // split on a literal of the first clause
	w := append([]int{}, v...)
	if dpll(assign(c, l, w), w, st) {
		copy(v, w)
		return true
	}
	return dpll(assign(c, -l, v), v, st)
	// endregion
}

// assign makes the literal l true: it records the value in v, deletes the clauses that contain l, and deletes ¬l
// from the other clauses.
func assign(c CNF, l Lit, v []int) CNF {
	if l > 0 {
		v[l.Var()] = 1
	} else {
		v[l.Var()] = 0
	}
	out := CNF{}
	for _, cl := range c {
		if contains(cl, l) {
			continue
		}
		nc := Clause{}
		for _, m := range cl {
			if m != -l {
				nc = append(nc, m)
			}
		}
		out = append(out, nc)
	}
	return out
}

// pure finds a pure literal: one whose negation occurs in no clause.
func pure(c CNF) (Lit, bool) {
	seen := map[Lit]bool{}
	for _, cl := range c {
		for _, l := range cl {
			seen[l] = true
		}
	}
	for _, cl := range c {
		for _, l := range cl {
			if !seen[-l] {
				return l, true
			}
		}
	}
	return 0, false
}

// Pigeonhole is the CNF that puts n + 1 pigeons into n holes with at most one pigeon in each hole. The variable
// (i-1)n + j says that pigeon i sits in hole j. The CNF has n(n+1) variables, and it is unsatisfiable.
func Pigeonhole(n int) CNF {
	p := func(i, j int) Lit { return Lit((i-1)*n + j) }
	var c CNF
	for i := 1; i <= n+1; i++ {
		cl := Clause{}
		for j := 1; j <= n; j++ {
			cl = append(cl, p(i, j))
		}
		c = append(c, cl)
	}
	for j := 1; j <= n; j++ {
		for i := 1; i <= n+1; i++ {
			for k := i + 1; k <= n+1; k++ {
				c = append(c, Clause{-p(i, j), -p(k, j)})
			}
		}
	}
	return c
}
