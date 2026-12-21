package time

import (
	"sort"

	"github.com/tamnd/math3-handbook/examples/F2/sat"
	"github.com/tamnd/math3-handbook/examples/F5/tm"
)

// Sym is the content of a cell of the tableau: a tape symbol C, and the state
// of the machine when the head is on the cell ("" when it is not).
type Sym struct {
	State string
	C     byte
}

// Tableau is the formula of thm:pnp-bounded-tableau for a one-way machine M,
// a fixed word U, Free free cells and T steps. The variable Var(t, x, s) says
// that after t steps the cell x holds Syms[s], for 0 <= t, x <= T.
type Tableau struct {
	CNF     sat.CNF
	M       *tm.Machine
	U       string
	Free, T int
	Gamma   []byte   // the tape symbols
	States  []string // the states, the halting state last
	Syms    []Sym    // the symbols of the cells, ("" and States) x Gamma
	index   map[Sym]int
}

// Var is the number of the variable "after t steps the cell x holds Syms[s]".
func (tb *Tableau) Var(t, x, s int) int { return (t*(tb.T+1)+x)*len(tb.Syms) + s + 1 }

// N is the number of variables.
func (tb *Tableau) N() int { return (tb.T + 1) * (tb.T + 1) * len(tb.Syms) }

// OneWay runs m as a one-way machine (thm:turm-one-way): a move left at cell 0
// keeps the head at cell 0. It returns the number of steps and whether the
// run halted within limit steps.
func OneWay(m *tm.Machine, w string, limit int) (int, bool) {
	tape := map[int]byte{}
	for i := range len(w) {
		tape[i] = w[i]
	}
	q, h := m.Start, 0
	for n := 0; ; n++ {
		a, ok := m.Delta[tm.Key{State: q, Sym: cell(tape, h)}]
		if !ok {
			return n, true
		}
		if n == limit {
			return n, false
		}
		tape[h], q, h = a.Write, a.Next, max(h+int(a.Move), 0)
	}
}

func cell(tape map[int]byte, i int) byte {
	if c, ok := tape[i]; ok {
		return c
	}
	return tm.Blank
}

// next is the local rule: the content of cell x after a step, from the cells
// x - 1, x and x + 1 before it. l is nil at cell 0, and r is nil at cell T,
// whose right neighbour is blank and never holds the head.
func (tb *Tableau) next(l *Sym, c Sym, r *Sym) Sym {
	// region next
	if c.State != "" {
		a, ok := tb.M.Delta[tm.Key{State: c.State, Sym: c.C}]
		switch {
		case !ok:
			return c // the run has halted: the cell is copied
		case a.Move == tm.L && l == nil:
			return Sym{a.Next, a.Write} // a move left at cell 0 stays
		default:
			return Sym{"", a.Write} // the head leaves the cell
		}
	}
	if l != nil && l.State != "" {
		a, ok := tb.M.Delta[tm.Key{State: l.State, Sym: l.C}]
		if ok && a.Move == tm.R {
			return Sym{a.Next, c.C} // the head comes from the left
		}
	}
	if r != nil && r.State != "" {
		a, ok := tb.M.Delta[tm.Key{State: r.State, Sym: r.C}]
		if ok && a.Move == tm.L {
			return Sym{a.Next, c.C} // the head comes from the right
		}
	}
	return c
	// endregion next
}

// Halting reports whether the cell holds the head in a state and a symbol
// for which M has no row.
func (tb *Tableau) Halting(s Sym) bool {
	_, ok := tb.M.Delta[tm.Key{State: s.State, Sym: s.C}]
	return s.State != "" && !ok
}

// Build writes the formula of thm:pnp-bounded-tableau (alg:pnp-tableau). It
// is satisfiable exactly when some word y over {0, 1} of length free makes
// the one-way machine m halt on u y within T steps. It needs T >= 1 and
// len(u) + free <= T + 1.
func Build(m *tm.Machine, u string, free, T int) *Tableau {
	if T < 1 || len(u)+free > T+1 {
		panic("time: the tableau needs T >= 1 and len(u) + free <= T + 1")
	}
	tb := &Tableau{M: m, U: u, Free: free, T: T, States: m.States(), index: map[Sym]int{}}
	g := map[byte]bool{tm.Blank: true}
	if free > 0 {
		g['0'], g['1'] = true, true
	}
	for i := range len(u) {
		g[u[i]] = true
	}
	for k, a := range m.Delta {
		g[k.Sym], g[a.Write] = true, true
	}
	for c := range g {
		tb.Gamma = append(tb.Gamma, c)
	}
	sort.Slice(tb.Gamma, func(i, j int) bool { return tb.Gamma[i] < tb.Gamma[j] })
	for _, q := range append([]string{""}, tb.States...) {
		for _, c := range tb.Gamma {
			tb.index[Sym{q, c}] = len(tb.Syms)
			tb.Syms = append(tb.Syms, Sym{q, c})
		}
	}
	add := func(c ...int) {
		cl := make(sat.Clause, len(c))
		for i, l := range c {
			cl[i] = sat.Lit(l)
		}
		tb.CNF = append(tb.CNF, cl)
	}
	at := func(x int, c byte) int { // the start symbol of cell x
		if x == 0 {
			return tb.index[Sym{m.Start, c}]
		}
		return tb.index[Sym{"", c}]
	}
	// region tableau
	S := len(tb.Syms)
	for t := 0; t <= T; t++ { // each cell holds exactly one symbol
		for x := 0; x <= T; x++ {
			some := make([]int, S)
			for s := range S {
				some[s] = tb.Var(t, x, s)
				for s2 := s + 1; s2 < S; s2++ {
					add(-tb.Var(t, x, s), -tb.Var(t, x, s2))
				}
			}
			add(some...)
		}
	}
	for x := 0; x <= T; x++ { // the start: u, the free cells, blanks
		switch {
		case x < len(u):
			add(tb.Var(0, x, at(x, u[x])))
		case x < len(u)+free:
			add(tb.Var(0, x, at(x, '0')), tb.Var(0, x, at(x, '1')))
		default:
			add(tb.Var(0, x, at(x, tm.Blank)))
		}
	}
	for t := 0; t < T; t++ { // each step follows the local rule
		for x := 0; x <= T; x++ {
			for _, w := range tb.windows(x) {
				cl := []int{-tb.Var(t, x, w[1])}
				var l, r *Sym
				if w[0] >= 0 {
					cl, l = append(cl, -tb.Var(t, x-1, w[0])), &tb.Syms[w[0]]
				}
				if w[2] >= 0 {
					cl, r = append(cl, -tb.Var(t, x+1, w[2])), &tb.Syms[w[2]]
				}
				f := tb.next(l, tb.Syms[w[1]], r)
				add(append(cl, tb.Var(t+1, x, tb.index[f]))...)
			}
		}
	}
	var halt []int // the run has halted within T steps
	for x := 0; x <= T; x++ {
		for s, sy := range tb.Syms {
			if tb.Halting(sy) {
				halt = append(halt, tb.Var(T, x, s))
			}
		}
	}
	add(halt...)
	// endregion tableau
	return tb
}

// windows lists the triples (l, c, r) of symbols of the cells x - 1, x and
// x + 1 with at most one head; l = -1 at cell 0 and r = -1 at cell T.
func (tb *Tableau) windows(x int) [][3]int {
	ls, rs := []int{-1}, []int{-1}
	all := make([]int, len(tb.Syms))
	for s := range all {
		all[s] = s
	}
	if x > 0 {
		ls = all
	}
	if x < tb.T {
		rs = all
	}
	var out [][3]int
	for _, l := range ls {
		for c := range tb.Syms {
			for _, r := range rs {
				heads := 0
				for _, s := range []int{l, c, r} {
					if s >= 0 && tb.Syms[s].State != "" {
						heads++
					}
				}
				if heads <= 1 {
					out = append(out, [3]int{l, c, r})
				}
			}
		}
	}
	return out
}

// Count is the number of clauses of prop:pnp-tableau-size for g tape
// symbols, q states and T >= 1 steps, with s = g(q + 1) symbols of cells.
func Count(g, q, T int) int {
	s := g * (q + 1)
	return (T+1)*(T+1)*(1+s*(s-1)/2) + (T + 1) +
		T*(2*g*g*(1+2*q)+(T-1)*g*g*g*(1+3*q)) + 1
}

// Solve runs the DPLL program of F2 on the formula. It returns the word y in
// the free cells of a satisfying assignment, whether there is one, and the
// number of calls of the search.
func (tb *Tableau) Solve() (string, bool, int) {
	var st sat.Stats
	v, ok := sat.DPLL(tb.CNF, tb.N(), &st)
	if !ok {
		return "", false, st.Calls
	}
	y := make([]byte, tb.Free)
	for i := range y {
		x := len(tb.U) + i
		for s, sy := range tb.Syms {
			if sy.State == map[bool]string{true: tb.M.Start}[x == 0] && v[tb.Var(0, x, s)] == 1 {
				y[i] = sy.C
			}
		}
	}
	return string(y), true, st.Calls
}

// Parity is the one-way machine of Section 14.5, with the states E, O and H.
// It reads its input from left to right; in E (even) or O (odd) it keeps the
// parity of the number of 1s read so far. At the first blank it halts from O
// and runs to the right for ever from E. So it halts on w exactly when w has
// an odd number of 1s, and then after len(w) + 1 steps.
func Parity() *tm.Machine {
	return tm.New("Parity", "E", "H",
		"E 0 0 R E",
		"E 1 1 R O",
		"O 0 0 R O",
		"O 1 1 R E",
		"E _ _ R E",
		"O _ _ L H",
	)
}
