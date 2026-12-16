package sat

import (
	"sort"

	"github.com/tamnd/math3-handbook/examples/D12/np"
)

// Tableau holds the formula of the Cook-Levin theorem for a machine, an input and
// a number of steps, with the names of its variables.
type Tableau struct {
	CNF
	Rows, Width int      // the rows 0..Rows-1 and the cells 0..Width-1 of each row
	Symbols     []string // a tape symbol "0", or a state with the symbol under the head "q:0"
}

// Var returns the variable "the cell j of the row i holds the symbol s".
func (t Tableau) Var(i, j, s int) int { return (i*t.Width+j)*len(t.Symbols) + s }

// sym is a cell of the tableau: a tape symbol, with a state if the head is there.
type sym struct {
	state string // "" if the head is not on the cell
	c     byte
}

// NewTableau writes the formula that is satisfiable exactly when m accepts within
// steps steps on the input followed by some string of free bits.
func NewTableau(m np.TM, input string, free, steps int) Tableau {
	// region tableau
	// the alphabet of the cells: tape symbols, and pairs of a state and a symbol
	tape := map[byte]bool{'_': true, '0': true, '1': true}
	states := map[string]bool{m.Start: true, m.Accept: true, m.Reject: true}
	for k, a := range m.Delta {
		tape[k.Sym], tape[a.Write] = true, true
		states[k.State], states[a.State] = true, true
	}
	var cells []sym
	for c := range tape {
		cells = append(cells, sym{"", c})
		for q := range states {
			cells = append(cells, sym{q, c})
		}
	}
	sort.Slice(cells, func(a, b int) bool {
		if cells[a].state != cells[b].state {
			return cells[a].state < cells[b].state
		}
		return cells[a].c < cells[b].c
	})
	index := map[sym]int{}
	t := Tableau{Rows: steps + 1, Width: max(steps+1, len(input)+free)}
	for i, s := range cells {
		index[s] = i
		name := string(s.c)
		if s.state != "" {
			name = s.state + ":" + name
		}
		t.Symbols = append(t.Symbols, name)
	}
	S := len(cells)
	t.N = t.Rows * t.Width * S
	add := func(c ...int) { t.Clauses = append(t.Clauses, c) }
	// each cell holds exactly one symbol
	for i := range t.Rows {
		for j := range t.Width {
			var some []int
			for s := range S {
				some = append(some, Pos(t.Var(i, j, s)))
				for r := s + 1; r < S; r++ {
					add(Neg(t.Var(i, j, s)), Neg(t.Var(i, j, r)))
				}
			}
			add(some...)
		}
	}
	// the start row: the head in the start state on cell 0, the input, free bits, blanks
	for j := range t.Width {
		var allowed []byte
		switch {
		case j < len(input):
			allowed = []byte{input[j]}
		case j < len(input)+free:
			allowed = []byte{'0', '1'}
		default:
			allowed = []byte{'_'}
		}
		var c []int
		for _, b := range allowed {
			s := sym{"", b}
			if j == 0 {
				s.state = m.Start
			}
			c = append(c, Pos(t.Var(0, j, index[s])))
		}
		add(c...)
	}
	// the moves: the three cells above a cell fix it (see next)
	for i := 0; i+1 < t.Rows; i++ {
		for j := range t.Width {
			for _, a := range neighbours(cells, j > 0) {
				for _, b := range cells {
					for _, c := range neighbours(cells, j+1 < t.Width) {
						if heads(a, b, c) > 1 {
							continue // a row of a run has one head
						}
						var cl []int
						if a != nil {
							cl = append(cl, Neg(t.Var(i, j-1, index[*a])))
						}
						cl = append(cl, Neg(t.Var(i, j, index[b])))
						if c != nil {
							cl = append(cl, Neg(t.Var(i, j+1, index[*c])))
						}
						cl = append(cl, Pos(t.Var(i+1, j, index[next(m, a, b, c)])))
						add(cl...)
					}
				}
			}
		}
	}
	// the last row is in the accepting state
	var acc []int
	for j := range t.Width {
		for c := range tape {
			acc = append(acc, Pos(t.Var(t.Rows-1, j, index[sym{m.Accept, c}])))
		}
	}
	add(acc...)
	return t
	// endregion tableau
}

// neighbours lists the possible contents of a neighbouring cell, or nil for the
// end of the tape.
func neighbours(cells []sym, exists bool) []*sym {
	if !exists {
		return []*sym{nil}
	}
	out := make([]*sym, len(cells))
	for i := range cells {
		out[i] = &cells[i]
	}
	return out
}

func heads(a *sym, b sym, c *sym) int {
	k := 0
	if a != nil && a.state != "" {
		k++
	}
	if b.state != "" {
		k++
	}
	if c != nil && c.state != "" {
		k++
	}
	return k
}

// step returns the action of m in the cell s, and false if m has halted there.
// A state with no rule for the symbol rejects, as in np.TM.Run.
func step(m np.TM, s sym) (np.Action, bool) {
	if s.state == m.Accept || s.state == m.Reject {
		return np.Action{}, false
	}
	a, ok := m.Delta[np.Key{State: s.state, Sym: s.c}]
	if !ok {
		return np.Action{State: m.Reject, Write: s.c, Move: 0}, true
	}
	return a, true
}

// next returns the content of a cell after one step, from the cell b and its
// neighbours a (left) and c (right); nil is the end of the tape.
func next(m np.TM, a *sym, b sym, c *sym) sym {
	// region window
	if b.state != "" { // the head is here
		act, ok := step(m, b)
		if !ok {
			return b // a halted machine stays as it is
		}
		stay := act.Move == 0 || (act.Move < 0 && a == nil) || (act.Move > 0 && c == nil)
		if stay {
			return sym{act.State, act.Write}
		}
		return sym{"", act.Write}
	}
	if a != nil && a.state != "" { // the head may come from the left
		if act, ok := step(m, *a); ok && act.Move > 0 {
			return sym{act.State, b.c}
		}
	}
	if c != nil && c.state != "" { // the head may come from the right
		if act, ok := step(m, *c); ok && act.Move < 0 {
			return sym{act.State, b.c}
		}
	}
	return b
	// endregion window
}
