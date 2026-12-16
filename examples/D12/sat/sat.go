// Package sat holds the satisfiability solvers and the reductions of D12, Chapter 12.
// A literal is an int: 2i is the variable i and 2i+1 is its negation, as in the
// function TwoSAT of the package graphs.
package sat

// region cnf-type

// CNF is a formula in conjunctive normal form over the variables 0, ..., N-1.
// Each clause is a list of literals, and the formula is the conjunction of its clauses.
type CNF struct {
	N       int
	Clauses [][]int
}

// Pos and Neg return the two literals of the variable i.
func Pos(i int) int { return 2 * i }
func Neg(i int) int { return 2*i + 1 }

// Eval reports whether the assignment x makes every clause of f true.
func (f CNF) Eval(x []bool) bool {
	for _, c := range f.Clauses {
		ok := false
		for _, l := range c {
			if x[l>>1] != (l&1 == 1) { // the literal 2i is true when x[i] is true
				ok = true
				break
			}
		}
		if !ok {
			return false
		}
	}
	return true
}

// endregion cnf-type

// BruteSAT tries all 2^N assignments of f and returns a satisfying one, if any.
func BruteSAT(f CNF) ([]bool, bool) {
	// region brute-sat
	x := make([]bool, f.N)
	for mask := 0; mask < 1<<f.N; mask++ {
		for i := range x {
			x[i] = mask>>i&1 == 1
		}
		if f.Eval(x) {
			return x, true
		}
	}
	return nil, false
	// endregion brute-sat
}

// DPLL decides f by backtracking: it sets a variable, follows the clauses that
// have one free literal left, and undoes the choice on a conflict.
func DPLL(f CNF) ([]bool, bool) {
	// region backtrack-sat
	val := make([]int8, f.N) // 0 free, 1 true, -1 false
	var trail []int          // the variables set so far, in order
	value := func(l int) int8 {
		if l&1 == 1 {
			return -val[l>>1]
		}
		return val[l>>1]
	}
	set := func(l int) {
		val[l>>1] = int8(1 - 2*(l&1))
		trail = append(trail, l>>1)
	}
	undo := func(mark int) {
		for _, v := range trail[mark:] {
			val[v] = 0
		}
		trail = trail[:mark]
	}
	// propagate sets the last free literal of each clause whose other literals
	// are false. It returns false if some clause has all its literals false.
	propagate := func() bool {
		for changed := true; changed; {
			changed = false
			for _, c := range f.Clauses {
				free, last, sat := 0, -1, false
				for _, l := range c {
					switch value(l) {
					case 1:
						sat = true
					case 0:
						free, last = free+1, l
					}
				}
				if sat {
					continue
				}
				if free == 0 {
					return false
				}
				if free == 1 {
					set(last)
					changed = true
				}
			}
		}
		return true
	}
	var solve func(next int) bool
	solve = func(next int) bool {
		mark := len(trail)
		if propagate() {
			for next < f.N && val[next] != 0 {
				next++
			}
			if next == f.N {
				return true // every variable is set and no clause is false
			}
			for _, l := range []int{Pos(next), Neg(next)} {
				m := len(trail)
				set(l)
				if solve(next + 1) {
					return true
				}
				undo(m)
			}
		}
		undo(mark)
		return false
	}
	if !solve(0) {
		return nil, false
	}
	x := make([]bool, f.N)
	for i, v := range val {
		x[i] = v == 1
	}
	return x, true
	// endregion backtrack-sat
}
