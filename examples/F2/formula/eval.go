package formula

// An Assignment gives each variable the truth value 0 or 1. A variable that is not in the map has the value 0.
type Assignment map[string]int

// Eval is the value of the formula under the assignment v: the extension of v to all formulas by the clauses of
// Theorem thm:plf-valuation-extension, computed by recursion on the formation tree.
func (f *Formula) Eval(v Assignment) int {
	// region eval
	switch f.Kind {
	case Var:
		return v[f.Name]
	case Bot:
		return 0
	case Not:
		return 1 - f.A.Eval(v)
	}
	a, b := f.A.Eval(v), f.B.Eval(v)
	switch f.Kind {
	case And:
		return min(a, b)
	case Or:
		return max(a, b)
	case Imp:
		return max(1-a, b)
	}
	if a == b { // Iff
		return 1
	}
	return 0
	// endregion
}

// Vars lists the variables of the formula, each once, in the order of their first occurrence from the left.
func (f *Formula) Vars() []string {
	var out []string
	seen := map[string]bool{}
	var walk func(*Formula)
	walk = func(g *Formula) {
		switch g.Kind {
		case Var:
			if !seen[g.Name] {
				seen[g.Name] = true
				out = append(out, g.Name)
			}
		case Bot:
		case Not:
			walk(g.A)
		default:
			walk(g.A)
			walk(g.B)
		}
	}
	walk(f)
	return out
}

// Size is the number of symbols of the official string of the formula, parentheses included.
func (f *Formula) Size() int {
	switch f.Kind {
	case Var, Bot:
		return 1
	case Not:
		return 1 + f.A.Size()
	}
	return 3 + f.A.Size() + f.B.Size()
}

// Depth is the height of the formation tree: 0 for a variable and for ⊥.
func (f *Formula) Depth() int {
	switch f.Kind {
	case Var, Bot:
		return 0
	case Not:
		return 1 + f.A.Depth()
	}
	return 1 + max(f.A.Depth(), f.B.Depth())
}

// Subformulas lists the subformulas of the formula, each once, in the order of a walk of the tree that visits a node
// before its children.
func (f *Formula) Subformulas() []*Formula {
	var out []*Formula
	seen := map[string]bool{}
	var walk func(*Formula)
	walk = func(g *Formula) {
		if s := g.String(); !seen[s] {
			seen[s] = true
			out = append(out, g)
		}
		if g.A != nil {
			walk(g.A)
		}
		if g.B != nil {
			walk(g.B)
		}
	}
	walk(f)
	return out
}

// A Table is the truth table of a formula: its variables, and for each row the values of the variables followed by
// the value of the formula.
type Table struct {
	Vars []string
	Rows [][]int
}

// TruthTable computes the table of the formula in the order of F1: in row r, the i-th variable has the value 1 when
// bit i of r, counted from the left among n bits, is 0. So the first row gives every variable the value 1.
func TruthTable(f *Formula) Table {
	vars := f.Vars()
	n := len(vars)
	t := Table{Vars: vars}
	// region table
	for r := 0; r < 1<<n; r++ {
		v := Assignment{}
		row := make([]int, 0, n+1)
		for i, x := range vars {
			v[x] = 1 - (r>>(n-1-i))&1
			row = append(row, v[x])
		}
		t.Rows = append(t.Rows, append(row, f.Eval(v)))
	}
	// endregion
	return t
}

// Tautology reports whether the formula has the value 1 in every row of its truth table, and Satisfiable whether it
// has the value 1 in some row.
func Tautology(f *Formula) bool {
	for _, row := range TruthTable(f).Rows {
		if row[len(row)-1] == 0 {
			return false
		}
	}
	return true
}

func Satisfiable(f *Formula) bool {
	for _, row := range TruthTable(f).Rows {
		if row[len(row)-1] == 1 {
			return true
		}
	}
	return false
}
