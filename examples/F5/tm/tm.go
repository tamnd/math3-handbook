// Package tm is the Turing machine of F5 Chapter 2. A machine has a finite
// set of states, a finite alphabet with the blank '_', and a table of
// transitions; Run executes it on a tape infinite in both directions with a
// step limit (alg:turm-run), Trace records each configuration in the form
// u q v of the text, and Diagram prints the space-time diagram of a run, time
// going down the page. The file multitape.go has the machines with several
// tapes and their simulation on one tape (alg:turm-multitape), fromregm.go
// the compiler from register programs (alg:turm-from-regm) and beaver.go the
// search over small machines (alg:turm-busy-beaver).
package tm

import (
	"fmt"
	"sort"
	"strings"
)

// Blank is the blank symbol, written ⊔ in the text.
const Blank byte = '_'

// Dir is a move of the head.
type Dir int8

const (
	// L moves the head one cell to the left.
	L Dir = -1
	// R moves the head one cell to the right.
	R Dir = 1
)

func (d Dir) String() string {
	if d == L {
		return "L"
	}
	return "R"
}

// Key is a state and the symbol under the head.
type Key struct {
	State string
	Sym   byte
}

// Action is what the machine does: write a symbol, move, and go to a state.
type Action struct {
	Write byte
	Move  Dir
	Next  string
}

// Machine is a Turing machine with one tape. Delta is the transition
// function; it is partial, and a run halts at a state and a symbol where
// Delta is undefined. Halt names the halting state, which has no transitions.
type Machine struct {
	Name  string
	Start string
	Halt  string
	Delta map[Key]Action
}

// New builds a machine from rows "q a b D p": in state q reading a, write b,
// move D (L or R) and go to state p.
func New(name, start, halt string, rows ...string) *Machine {
	m := &Machine{Name: name, Start: start, Halt: halt, Delta: map[Key]Action{}}
	for _, row := range rows {
		f := strings.Fields(row)
		if len(f) != 5 || len(f[1]) != 1 || len(f[2]) != 1 || (f[3] != "L" && f[3] != "R") {
			panic("tm: bad row " + row)
		}
		k := Key{f[0], f[1][0]}
		if _, ok := m.Delta[k]; ok {
			panic("tm: two rows for " + row)
		}
		if f[0] == halt {
			panic("tm: a row for the halting state: " + row)
		}
		d := R
		if f[3] == "L" {
			d = L
		}
		m.Delta[k] = Action{f[2][0], d, f[4]}
	}
	return m
}

// States lists the states of the machine, the start first and the halting
// state last.
func (m *Machine) States() []string {
	seen := map[string]bool{m.Start: true, m.Halt: true}
	var rest []string
	for k, a := range m.Delta {
		for _, q := range []string{k.State, a.Next} {
			if !seen[q] {
				seen[q] = true
				rest = append(rest, q)
			}
		}
	}
	sort.Strings(rest)
	return append(append([]string{m.Start}, rest...), m.Halt)
}

// Rows lists the transitions as "q a b D p", sorted by state and symbol.
func (m *Machine) Rows() []string {
	var rows []string
	for k, a := range m.Delta {
		rows = append(rows, fmt.Sprintf("%s %c %c %v %s", k.State, k.Sym, a.Write, a.Move, a.Next))
	}
	sort.Strings(rows)
	return rows
}

// Tape is a tape infinite in both directions: cells[i] is the cell at
// position i + off, and every cell outside holds the blank.
type Tape struct {
	cells []byte
	off   int
}

// NewTape returns a tape with w written from position 0 on.
func NewTape(w string) *Tape {
	return &Tape{cells: []byte(w)}
}

// Get is the symbol at position p.
func (t *Tape) Get(p int) byte {
	i := p - t.off
	if i < 0 || i >= len(t.cells) {
		return Blank
	}
	return t.cells[i]
}

// Set writes the symbol c at position p.
func (t *Tape) Set(p int, c byte) {
	i := p - t.off
	for i < 0 {
		n := len(t.cells) + 1
		t.cells = append(make([]byte, n, n+len(t.cells)), t.cells...)
		for j := 0; j < n; j++ {
			t.cells[j] = Blank
		}
		t.off -= n
		i += n
	}
	for i >= len(t.cells) {
		t.cells = append(t.cells, Blank)
	}
	t.cells[i] = c
}

// Span is the least and the greatest position that is not blank, and ok is
// false when the tape is blank.
func (t *Tape) Span() (lo, hi int, ok bool) {
	lo, hi = 1, 0
	for i, c := range t.cells {
		if c != Blank {
			if !ok {
				lo, ok = i+t.off, true
			}
			hi = i + t.off
		}
	}
	return lo, hi, ok
}

// Word is the tape from position lo to position hi.
func (t *Tape) Word(lo, hi int) string {
	var b strings.Builder
	for p := lo; p <= hi; p++ {
		b.WriteByte(t.Get(p))
	}
	return b.String()
}

// Config is a configuration: the state, the tape and the position of the
// head.
type Config struct {
	State string
	Tape  *Tape
	Head  int
}

// String writes the configuration as u q v: u is the tape to the left of the
// head, v the tape from the head on, both from the first to the last cell
// that is not blank, and v starts with the symbol under the head even when
// that symbol is blank.
func (c Config) String() string {
	lo, hi, ok := c.Tape.Span()
	if !ok || lo > c.Head {
		lo = c.Head
	}
	if !ok || hi < c.Head {
		hi = c.Head
	}
	u := c.Tape.Word(lo, c.Head-1)
	v := c.Tape.Word(c.Head, hi)
	if u == "" {
		return c.State + " " + v
	}
	return u + " " + c.State + " " + v
}

// Halted reports whether the machine has no transition at c.
func (m *Machine) Halted(c Config) bool {
	_, ok := m.Delta[Key{c.State, c.Tape.Get(c.Head)}]
	return !ok
}

// Step carries out one transition, and reports false when the machine has
// halted at c.
func (m *Machine) Step(c *Config) bool {
	// region step
	a, ok := m.Delta[Key{c.State, c.Tape.Get(c.Head)}]
	if !ok {
		return false
	}
	c.Tape.Set(c.Head, a.Write)
	c.Head += int(a.Move)
	c.State = a.Next
	return true
	// endregion step
}

// StartConfig is the first configuration on the input w: the start state, w
// written from position 0, and the head at position 0.
func (m *Machine) StartConfig(w string) Config {
	return Config{State: m.Start, Tape: NewTape(w), Head: 0}
}

// Result is the end of a run: the last configuration, the number of steps,
// and whether the run halted within the limit.
type Result struct {
	Last   Config
	Steps  int
	Halted bool
}

// Run runs the machine on w for at most limit steps.
func (m *Machine) Run(w string, limit int) Result {
	c := m.StartConfig(w)
	n := 0
	for n < limit && m.Step(&c) {
		n++
	}
	return Result{Last: c, Steps: n, Halted: m.Halted(c)}
}

// Output is the word on the tape from the head to the first blank on its
// right, and clean reports whether every other cell is blank, as the
// definition of a computed function asks.
func Output(c Config) (out string, clean bool) {
	p := c.Head
	for c.Tape.Get(p) != Blank {
		p++
	}
	out = c.Tape.Word(c.Head, p-1)
	lo, hi, ok := c.Tape.Span()
	clean = !ok || (lo >= c.Head && hi < p)
	return out, clean
}

// Compute runs the machine on w and returns its output, when the run halts
// within the limit with a clean tape.
func (m *Machine) Compute(w string, limit int) (string, int, bool) {
	r := m.Run(w, limit)
	if !r.Halted {
		return "", r.Steps, false
	}
	out, clean := Output(r.Last)
	return out, r.Steps, clean
}

// Trace returns the configurations of the run on w, the first included, for
// at most limit steps.
func (m *Machine) Trace(w string, limit int) []string {
	c := m.StartConfig(w)
	tr := []string{c.String()}
	for n := 0; n < limit && m.Step(&c); n++ {
		tr = append(tr, c.String())
	}
	return tr
}

// Row is one row of a space-time diagram: the step, the state, the head and
// the tape from lo to hi.
type Row struct {
	Step  int
	State string
	Head  int
	Cells string
}

// DiagramRows returns the rows of the space-time diagram of the run on w, for at
// most limit steps, over the cells from the least to the greatest position
// that the run visits or writes.
func (m *Machine) DiagramRows(w string, limit int) (rows []Row, lo, hi int) {
	type snap struct {
		state string
		head  int
		cells map[int]byte
	}
	c := m.StartConfig(w)
	lo, hi = 0, len(w)-1
	if hi < 0 {
		hi = 0
	}
	take := func(n int) snap {
		s := snap{c.State, c.Head, map[int]byte{}}
		l, h, ok := c.Tape.Span()
		if ok {
			for p := l; p <= h; p++ {
				s.cells[p] = c.Tape.Get(p)
			}
			lo, hi = min(lo, l), max(hi, h)
		}
		lo, hi = min(lo, c.Head), max(hi, c.Head)
		return s
	}
	snaps := []snap{take(0)}
	for n := 0; n < limit && m.Step(&c); n++ {
		snaps = append(snaps, take(n+1))
	}
	for n, s := range snaps {
		var b strings.Builder
		for p := lo; p <= hi; p++ {
			ch, ok := s.cells[p]
			if !ok {
				ch = Blank
			}
			b.WriteByte(ch)
		}
		rows = append(rows, Row{n, s.state, s.head, b.String()})
	}
	return rows, lo, hi
}

// Diagram prints the space-time diagram of the run on w: one row a step,
// the cell under the head in brackets, the state on the right.
func (m *Machine) Diagram(w string, limit int) string {
	rows, lo, _ := m.DiagramRows(w, limit)
	var b strings.Builder
	for _, r := range rows {
		fmt.Fprintf(&b, "%4d ", r.Step)
		for i := 0; i < len(r.Cells); i++ {
			if i+lo == r.Head {
				fmt.Fprintf(&b, "[%c]", r.Cells[i])
			} else {
				fmt.Fprintf(&b, " %c ", r.Cells[i])
			}
		}
		fmt.Fprintf(&b, "  %s\n", r.State)
	}
	return b.String()
}
