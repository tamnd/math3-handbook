package sat

// Horn decides a CNF of Horn clauses, each with at most one positive literal, by the marking algorithm (Algorithm
// alg:bool-horn). The variables are 1, ..., n. It returns the marked variables and whether the CNF is satisfiable;
// when it is, the assignment that gives exactly the marked variables the value 1 satisfies it (Theorem
// thm:bool-horn-sat). Each literal is looked at a bounded number of times, so the time is linear in the length.
func Horn(c CNF, n int) (marked []bool, ok bool) {
	// region horn
	marked = make([]bool, n+1)
	need := make([]int, len(c)) // need[i]: the negative literals of clause i whose variable is not marked
	head := make([]Lit, len(c)) // head[i]: the positive literal of clause i, or 0
	watch := make([][]int, n+1) // watch[k]: the clauses that contain ¬k
	var queue []int             // the marked variables whose clauses are not updated yet
	fire := func(i int) bool {  // all negative literals of clause i are marked
		if head[i] == 0 {
			return false // a clause with no positive literal fails
		}
		if k := head[i].Var(); !marked[k] {
			marked[k] = true
			queue = append(queue, k)
		}
		return true
	}
	for i, cl := range c {
		for _, l := range cl {
			if l > 0 {
				head[i] = l
			} else {
				need[i]++
				watch[l.Var()] = append(watch[l.Var()], i)
			}
		}
	}
	for i := range c {
		if need[i] == 0 && !fire(i) {
			return marked, false
		}
	}
	for len(queue) > 0 {
		k := queue[0]
		queue = queue[1:]
		for _, i := range watch[k] {
			need[i]--
			if need[i] == 0 && !fire(i) {
				return marked, false
			}
		}
	}
	return marked, true
	// endregion
}

// IsHorn reports whether each clause has at most one positive literal.
func IsHorn(c CNF) bool {
	for _, cl := range c {
		pos := 0
		for _, l := range cl {
			if l > 0 {
				pos++
			}
		}
		if pos > 1 {
			return false
		}
	}
	return true
}
