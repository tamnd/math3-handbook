package np

// Key is a state and the symbol under the head.
type Key struct {
	State string
	Sym   byte
}

// Action writes a symbol, moves the head by Move (-1 left, +1 right) and enters State.
type Action struct {
	State string
	Write byte
	Move  int
}

// TM is a one-tape deterministic Turing machine. The blank symbol is '_'.
type TM struct {
	Start, Accept, Reject string
	Delta                 map[Key]Action
}

// Run runs m on the input for at most limit steps. It reports whether m accepted,
// whether it halted, and the number of steps. A missing rule means reject.
func (m TM) Run(input string, limit int) (accepted, halted bool, steps int) {
	// region turing-run
	tape := []byte(input)
	if len(tape) == 0 {
		tape = []byte{'_'}
	}
	state, head := m.Start, 0
	for steps < limit {
		if state == m.Accept || state == m.Reject {
			return state == m.Accept, true, steps
		}
		a, ok := m.Delta[Key{state, tape[head]}]
		if !ok {
			return false, true, steps
		}
		tape[head] = a.Write
		head += a.Move
		if head < 0 {
			head = 0 // the head stays at the left end
		}
		if head == len(tape) {
			tape = append(tape, '_') // the tape grows to the right with blanks
		}
		state = a.State
		steps++
	}
	// endregion turing-run
	return state == m.Accept, state == m.Accept || state == m.Reject, steps
}

// Palindromes returns a machine that accepts the words over {0, 1} that read the
// same backwards. It crosses off the first letter, runs to the last letter, and
// compares, so it takes O(n^2) steps.
func Palindromes() TM {
	d := map[Key]Action{}
	set := func(s string, c byte, t string, w byte, mv int) { d[Key{s, c}] = Action{t, w, mv} }
	set("start", '_', "yes", '_', 1)
	for _, c := range []byte{'0', '1'} {
		r := "right" + string(c) // remember the first letter c
		set("start", c, r, '_', 1)
		set(r, '0', r, '0', 1)
		set(r, '1', r, '1', 1)
		set(r, '_', "check"+string(c), '_', -1)
		set("check"+string(c), '_', "yes", '_', 1) // the word had one letter
		set("check"+string(c), c, "back", '_', -1) // the last letter matches
		set("back", c, "back", c, -1)
	}
	set("back", '_', "start", '_', 1)
	return TM{Start: "start", Accept: "yes", Reject: "no", Delta: d}
}

// Adder returns a machine that adds two binary numbers x and y written in
// columns. The input has one symbol per bit position, least significant first:
// 'a' for the bits (0, 0), 'b' for (0, 1), 'c' for (1, 0) and 'd' for (1, 1).
// The machine overwrites the tape with the bits of x + y, least significant
// first, in n + 1 steps for n columns.
func Adder() TM {
	// region turing-adder
	d := map[Key]Action{}
	sum := map[byte]int{'a': 0, 'b': 1, 'c': 1, 'd': 2}
	carry := []string{"c0", "c1"} // the state holds the carry
	for c := 0; c <= 1; c++ {
		for sym, s := range sum {
			t := s + c
			d[Key{carry[c], sym}] = Action{carry[t/2], byte('0' + t%2), 1}
		}
	}
	d[Key{"c0", '_'}] = Action{"done", '_', 1}
	d[Key{"c1", '_'}] = Action{"done", '1', 1}
	return TM{Start: "c0", Accept: "done", Reject: "no", Delta: d}
	// endregion turing-adder
}

// Tape runs m on the input and returns the tape contents without trailing blanks.
func (m TM) Tape(input string, limit int) (string, int) {
	tape := []byte(input)
	if len(tape) == 0 {
		tape = []byte{'_'}
	}
	state, head, steps := m.Start, 0, 0
	for steps < limit && state != m.Accept && state != m.Reject {
		a, ok := m.Delta[Key{state, tape[head]}]
		if !ok {
			break
		}
		tape[head] = a.Write
		head = max(head+a.Move, 0)
		if head == len(tape) {
			tape = append(tape, '_')
		}
		state = a.State
		steps++
	}
	for len(tape) > 0 && tape[len(tape)-1] == '_' {
		tape = tape[:len(tape)-1]
	}
	return string(tape), steps
}
