package tm

import "strings"

// S keeps the head of a tape where it is; only machines with several tapes
// use it.
const S Dir = 0

// MKey is a state and the k symbols under the k heads.
type MKey struct {
	State string
	Syms  string
}

// MAction writes k symbols, moves the k heads and goes to a state.
type MAction struct {
	Write string
	Moves []Dir
	Next  string
}

// Multi is a Turing machine with K tapes (def:turm-multitape). The input is
// on tape 1 (index 0) and the other tapes start blank; the output is read
// from tape 1 as for one tape.
type Multi struct {
	Name  string
	K     int
	Start string
	Halt  string
	Delta map[MKey]MAction
}

// MConfig is a configuration of a machine with K tapes.
type MConfig struct {
	State string
	Tapes []*Tape
	Heads []int
}

func (m *Multi) startConfig(w string) MConfig {
	c := MConfig{State: m.Start, Heads: make([]int, m.K)}
	c.Tapes = append(c.Tapes, NewTape(w))
	for i := 1; i < m.K; i++ {
		c.Tapes = append(c.Tapes, NewTape(""))
	}
	return c
}

func (c MConfig) syms() string {
	b := make([]byte, len(c.Tapes))
	for i, t := range c.Tapes {
		b[i] = t.Get(c.Heads[i])
	}
	return string(b)
}

// Step carries out one transition, and reports false when the machine has
// halted.
func (m *Multi) Step(c *MConfig) bool {
	a, ok := m.Delta[MKey{c.State, c.syms()}]
	if !ok {
		return false
	}
	for i, t := range c.Tapes {
		t.Set(c.Heads[i], a.Write[i])
		c.Heads[i] += int(a.Moves[i])
	}
	c.State = a.Next
	return true
}

// Run runs the machine on w for at most limit steps.
func (m *Multi) Run(w string, limit int) (MConfig, int, bool) {
	c := m.startConfig(w)
	n := 0
	for n < limit && m.Step(&c) {
		n++
	}
	_, ok := m.Delta[MKey{c.State, c.syms()}]
	return c, n, !ok
}

// PalTwoTapes decides the palindromes over {0, 1} with two tapes, in a
// number of steps linear in the length n of the input: it copies the input
// to tape 2, moves the head of tape 1 back to the start, and compares the
// input read forward with the copy read backward, erasing tape 1 as it goes.
// It halts with 1 or 0 on tape 1, the rest of tape 1 blank.
func PalTwoTapes() *Multi {
	m := &Multi{Name: "Pal2", K: 2, Start: "copy", Halt: "h", Delta: map[MKey]MAction{}}
	add := func(q, syms, write, moves, next string) {
		mv := make([]Dir, len(moves))
		for i, c := range moves {
			mv[i] = map[rune]Dir{'L': L, 'R': R, 'S': S}[c]
		}
		m.Delta[MKey{q, syms}] = MAction{write, mv, next}
	}
	all := []byte{'0', '1', Blank}
	for _, x := range []byte{'0', '1'} {
		add("copy", string([]byte{x, Blank}), string([]byte{x, x}), "RR", "copy")
	}
	add("copy", "__", "__", "LL", "rewind")
	for _, y := range all {
		for _, x := range []byte{'0', '1'} {
			add("rewind", string([]byte{x, y}), string([]byte{x, y}), "LS", "rewind")
		}
		add("rewind", string([]byte{Blank, y}), string([]byte{Blank, y}), "RS", "cmp")
	}
	for _, x := range []byte{'0', '1'} {
		for _, y := range all {
			if x == y {
				add("cmp", string([]byte{x, y}), string([]byte{Blank, y}), "RL", "cmp")
			} else {
				add("cmp", string([]byte{x, y}), string([]byte{Blank, y}), "RS", "rej")
			}
			add("rej", string([]byte{x, y}), string([]byte{Blank, y}), "RS", "rej")
		}
	}
	for _, y := range all {
		add("cmp", string([]byte{Blank, y}), string([]byte{'1', y}), "LS", "fin")
		add("rej", string([]byte{Blank, y}), string([]byte{'0', y}), "LS", "fin")
		add("fin", string([]byte{Blank, y}), string([]byte{Blank, y}), "RS", m.Halt)
	}
	return m
}

// track is a cell of the one tape of the simulation: a symbol for each of
// the K tapes and a mark for each head that is on the cell.
type track struct {
	syms  []byte
	heads []bool
}

// SimulateOneTape runs a machine with K tapes on w by the one-tape machine of
// thm:turm-multitape and counts the steps of both (alg:turm-multitape). The
// one tape holds a left end marker at position a, a right end marker at b,
// and between them a cell for each position that a head of the K tapes has
// visited, with K tracks of symbols and K tracks of head marks. Each step of
// the K tapes costs one sweep from a to b, which reads the symbols under
// the marks, and one sweep from b back to a, which writes the new symbols
// and moves the marks; a mark that moves right costs two more steps, and a
// marker that must move out costs one or three more. The function moves the
// head of the one tape one cell at a time and counts every move.
func SimulateOneTape(m *Multi, w string, limit int) (out string, kSteps, oneSteps int, halted bool) {
	n := len(w)
	cells := map[int]*track{}
	cell := func(p int) *track {
		if c, ok := cells[p]; ok {
			return c
		}
		c := &track{syms: []byte(strings.Repeat(string(Blank), m.K)), heads: make([]bool, m.K)}
		cells[p] = c
		return c
	}
	head := 0
	move := func(to int) { // the head of the one tape walks to the cell to
		for head != to {
			if to > head {
				head++
			} else {
				head--
			}
			oneSteps++
		}
	}
	// Set-up: mark the left end, rewrite the input as cells with tracks,
	// mark the right end, and walk back.
	a, b := -1, max(n, 1)
	move(a)
	for p := 0; p < b; p++ {
		c := cell(p)
		if p < n {
			c.syms[0] = w[p]
		}
	}
	for i := range m.K {
		cell(0).heads[i] = true
	}
	move(b)
	move(a)
	state := m.Start
	for kSteps < limit {
		// Sweep right: read the symbol under each mark.
		read := make([]byte, m.K)
		for head < b {
			move(head + 1)
			if head < b {
				for i, h := range cell(head).heads {
					if h {
						read[i] = cell(head).syms[i]
					}
				}
			}
		}
		act, ok := m.Delta[MKey{state, string(read)}]
		if !ok {
			halted = true
			break
		}
		// Sweep left: write and move the marks.
		done := make([]bool, m.K)
		growLeft := false
		for head > a {
			move(head - 1)
			if head == a {
				break
			}
			c := cell(head)
			for i := range m.K {
				if !c.heads[i] || done[i] {
					continue
				}
				done[i] = true
				c.syms[i] = act.Write[i]
				switch act.Moves[i] {
				case L:
					c.heads[i] = false
					cell(head - 1).heads[i] = true
					if head-1 == a {
						growLeft = true
					}
				case R:
					c.heads[i] = false
					here := head
					move(here + 1)
					if head == b { // move the right marker out by one
						move(b + 1)
						b++
						move(b - 1)
					}
					cell(head).heads[i] = true
					move(here)
				}
			}
		}
		if growLeft { // the cell of the left marker becomes a cell with tracks
			move(a - 1)
			a--
		}
		state = act.Next
		kSteps++
	}
	// Read tape 1 from its head to the first blank.
	var hp int
	for p, c := range cells {
		if c.heads[0] {
			hp = p
		}
	}
	var sb strings.Builder
	for p := hp; cell(p).syms[0] != Blank; p++ {
		sb.WriteByte(cell(p).syms[0])
	}
	return sb.String(), kSteps, oneSteps, halted
}
