package npsets

// CNF is a formula in conjunctive normal form over the variables 1, ..., Vars. The literal v is
// the variable v, and -v is its negation.
type CNF struct {
	Vars    int
	Clauses [][]int
}

func (f *CNF) fresh() int { f.Vars++; return f.Vars }

func (f *CNF) clause(lits ...int) { f.Clauses = append(f.Clauses, lits) }

// The two leaves of a decision tree. An inner node is the number of its variable.
const (
	no  = 0
	yes = -1
)

// region condition

// Condition adds clauses that say "g is true on the variables vars". It builds the decision tree
// of g from the leaves to the root. An inner node has a new variable u, and the clauses say
// u = a if v is true, and u = b if v is false, for the next variable v and the nodes a, b below.
// If merge is true, equal nodes are shared, and a node with a = b is left out.
func (f *CNF) Condition(vars []int, g func([]bool) bool, merge bool) {
	seen := map[[3]int]int{}
	x := make([]bool, len(vars))
	var node func(i int) int
	node = func(i int) int {
		if i == len(vars) {
			if g(x) {
				return yes
			}
			return no
		}
		x[i] = true
		a := node(i + 1)
		x[i] = false
		b := node(i + 1)
		key := [3]int{vars[i], a, b}
		if merge && a == b {
			return a
		}
		if u, ok := seen[key]; merge && ok {
			return u
		}
		u := f.fresh()
		seen[key] = u
		f.choose(vars[i], u, a)
		f.choose(-vars[i], u, b)
		return u
	}
	switch root := node(0); root {
	case yes:
	case no:
		f.clause() // the empty clause: g is never true
	default:
		f.clause(root)
	}
}

// endregion condition

// choose adds clauses that say: if the literal v is true, then u equals the node a.
func (f *CNF) choose(v, u, a int) {
	switch a {
	case no:
		f.clause(-v, -u)
	case yes:
		f.clause(-v, u)
	default:
		f.clause(-v, -a, u)
		f.clause(-v, a, -u)
	}
}

// Width is the number of bits of a snapshot: 4 for the state, 2 for each symbol, 1 for the choice.
const Width = 9

// Short is the formula of the machine Mult for the inputs of length n.
type Short struct {
	CNF
	N     int
	Merge bool
}

func (f *Short) bits(s, from, to int) []int {
	var v []int
	for i := from; i < to; i++ {
		v = append(v, f.N+Width*(s-1)+i+1)
	}
	return v
}

// State, In, Work and Choice return the variables of the parts of the snapshot s = 1, 2, ...
func (f *Short) State(s int) []int  { return f.bits(s, 0, 4) }
func (f *Short) In(s int) []int     { return f.bits(s, 4, 6) }
func (f *Short) Work(s int) []int   { return f.bits(s, 6, 8) }
func (f *Short) Choice(s int) []int { return f.bits(s, 8, 9) }

func number(x []bool) int {
	v := 0
	for _, b := range x {
		v *= 2
		if b {
			v++
		}
	}
	return v
}

// after returns the step that a coded snapshot describes. It reports false if x is not a code.
func after(x []bool) (r Rule, guess, ok bool) {
	q, in, work, b := number(x[:4]), number(x[4:6]), number(x[6:8]), number(x[8:9])
	if q >= States || in >= Symbols || work >= Symbols {
		return Rule{}, false, false
	}
	return Mult(q, in, work, b), IsGuess(q, in, work), true
}

// is returns the condition that a word of bits is the number v.
func is(v int) func([]bool) bool { return func(x []bool) bool { return number(x) == v } }

func join(parts ...[]int) []int {
	var v []int
	for _, p := range parts {
		v = append(v, p...)
	}
	return v
}

// region short

// NewShort writes the formula for the inputs of length n. The variables 1, ..., n are the letters
// of the input, and then come the snapshots.
func NewShort(n int, merge bool) *Short {
	steps := Steps(n)
	f := &Short{CNF{Vars: n + Width*steps}, n, merge}
	f.Condition(f.State(1), is(Guess), merge) // 1. the start
	for s := 1; s <= steps; s++ {
		all := f.bits(s, 0, Width)
		if s > 1 { // 2. the state
			f.Condition(join(f.bits(s-1, 0, Width), f.State(s)), func(x []bool) bool {
				r, _, ok := after(x[:Width])
				return ok && r.State == number(x[Width:])
			}, merge)
		}
		if p := Last(n, s); p == 0 { // 3. the symbol on the work tape
			f.Condition(f.Work(s), is(Blank), merge)
		} else {
			f.Condition(join(f.bits(p, 0, Width), f.Work(s)), func(x []bool) bool {
				r, _, ok := after(x[:Width])
				return ok && r.Write == number(x[Width:])
			}, merge)
		}
		if j := Pos(n, s); j == 0 || j == n+1 { // 4. the symbol on the input tape
			f.Condition(f.In(s), is(Blank), merge)
		} else {
			f.Condition(append([]int{j}, f.In(s)...), func(x []bool) bool {
				return number(x[1:]) == number(x[:1])
			}, merge)
		}
		f.Condition(all, func(x []bool) bool { // 5. the choice
			_, guess, ok := after(x)
			return ok && (guess || !x[Width-1])
		}, merge)
	}
	f.Condition(f.bits(steps, 0, Width), func(x []bool) bool { // 6. the end
		r, _, ok := after(x)
		return ok && r.State == Acc
	}, merge)
	return f
}

// endregion short

// WithInput adds one unit clause for each letter of x.
func (f *Short) WithInput(x []int) CNF {
	g := CNF{f.Vars, f.Clauses[:len(f.Clauses):len(f.Clauses)]}
	for i, a := range x {
		g.clause((2*a - 1) * (i + 1))
	}
	return g
}

// TreeClauses is the number of clauses of the formula with full decision trees, without the unit
// clauses for the input.
func TreeClauses(n int) int { return 58404*n + 29253 }

// Count returns the number of satisfying assignments of f. It sets forced literals first, and then
// it tries both values of the first free variable.
func (f CNF) Count(visit func([]bool)) int {
	occ := make(map[int][]int)
	for i, c := range f.Clauses {
		for _, l := range c {
			occ[-l] = append(occ[-l], i) // the clauses that can become unit when l is false
		}
	}
	val := make([]int8, f.Vars+1)
	truth := func(l int) int8 {
		if l < 0 {
			return -val[-l]
		}
		return val[l]
	}
	var trail []int
	set := func(l int) {
		if l < 0 {
			val[-l] = -1
		} else {
			val[l] = 1
		}
		trail = append(trail, l)
	}
	// check returns false if clause i is false, and it sets the last free literal of the clause.
	check := func(i int) bool {
		free, last := 0, 0
		for _, l := range f.Clauses[i] {
			switch truth(l) {
			case 1:
				return true
			case 0:
				free, last = free+1, l
			}
		}
		if free == 1 {
			set(last)
		}
		return free > 0
	}
	propagate := func(from int) bool {
		for ; from < len(trail); from++ {
			for _, i := range occ[trail[from]] {
				if !check(i) {
					return false
				}
			}
		}
		return true
	}
	undo := func(to int) {
		for _, l := range trail[to:] {
			val[max(l, -l)] = 0
		}
		trail = trail[:to]
	}
	for i := range f.Clauses {
		if !check(i) {
			return 0
		}
	}
	if !propagate(0) {
		return 0
	}
	var count func(from int) int
	count = func(from int) int {
		for from <= f.Vars && val[from] != 0 {
			from++
		}
		if from > f.Vars {
			if visit != nil {
				x := make([]bool, f.Vars+1)
				for i := range x {
					x[i] = val[i] == 1
				}
				visit(x)
			}
			return 1
		}
		total, mark := 0, len(trail)
		for _, l := range [2]int{from, -from} {
			set(l)
			if propagate(mark) {
				total += count(from)
			}
			undo(mark)
		}
		return total
	}
	return count(1)
}
