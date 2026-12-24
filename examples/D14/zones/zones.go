// Package zones simulates one tape of a Turing machine with the zones of Hennie and Stearns (D14, Section 1.4).
//
// The head of the simulated tape stays at cell 0, and the symbols move. On each side of cell 0 there are zones 0, 1,
// 2, ... Zone i has six blocks of 2^i cells, and a block is full or empty. At the start three blocks are full. The
// timetable depends on the number of the round only: a round t that 2^(i+1) divides may move blocks between the
// zones i and i+1.
package zones

import "math/bits"

// Blank is the blank symbol.
const Blank = '_'

// Tape is one simulated tape. A zone is the list of the symbols in its full blocks,
// and the symbol nearest to cell 0 is the first.
type Tape struct {
	Center      byte     // the symbol under the head
	Left, Right [][]byte // the zones, at most 6 * 2^i symbols in zone i
	Round       int      // the number of rounds so far
	Moved       int      // the moved symbols, 2 * 2^v if zone v is the last to change
	Last        []int    // Last[v] counts the rounds in which zone v is the last
	input       []byte   // the symbols of the start that no zone holds yet
}

// region tape

// Move does one round: the head moves by d, which is -1, 0 or 1, and then come the carries.
func (z *Tape) Move(d int) {
	z.Round++
	last := -1
	switch d {
	case 1:
		z.Left[0], last = append([]byte{z.Center}, z.Left[0]...), 0
		z.Center, z.Right[0] = z.Right[0][0], z.Right[0][1:]
	case -1:
		z.Right[0], last = append([]byte{z.Center}, z.Right[0]...), 0
		z.Center, z.Left[0] = z.Left[0][0], z.Left[0][1:]
	}
	for i := range bits.TrailingZeros(uint(z.Round)) {
		if i+1 == len(z.Left) {
			z.grow()
		}
		if z.carry(i) {
			last = i + 1
		}
	}
	if last >= 0 {
		z.Last[last]++
		z.Moved += 2 << last
	}
}

// endregion tape

// region carry

// Excess is the number of full blocks of zone i on the left, minus 3. On the right it is the opposite number.
func (z *Tape) Excess(i int) int { return len(z.Left[i])>>i - 3 }

// carry moves blocks between the zones i and i+1 if one side of zone i has at least five full blocks.
func (z *Tape) carry(i int) bool {
	switch e := z.Excess(i); {
	case e >= 2:
		out(z.Left, i)
		in(z.Right, i)
	case e <= -2:
		out(z.Right, i)
		in(z.Left, i)
	default:
		return false
	}
	return true
}

// out joins the two outer blocks of zone i to the inner block of zone i+1.
func out(side [][]byte, i int) {
	cut := len(side[i]) - 2<<i
	side[i+1] = append(append([]byte{}, side[i][cut:]...), side[i+1]...)
	side[i] = side[i][:cut:cut]
}

// in splits the inner block of zone i+1 into two outer blocks of zone i.
func in(side [][]byte, i int) {
	side[i] = append(append([]byte{}, side[i]...), side[i+1][:2<<i]...)
	side[i+1] = side[i+1][2<<i:]
}

// endregion carry

// New gives the tape with the word w to the right of the head, which is on the first symbol of w.
func New(w string) *Tape {
	z := &Tape{input: []byte(w)}
	z.Center = z.load(1)[0]
	z.grow()
	return z
}

// load takes the next n symbols of the start, with blanks after the end of the word.
func (z *Tape) load(n int) []byte {
	b := make([]byte, n)
	for i := range b {
		b[i] = Blank
	}
	z.input = z.input[copy(b, z.input):]
	return b
}

// grow adds one zone on each side with three full blocks.
func (z *Tape) grow() {
	n := 3 << len(z.Left)
	z.Right = append(z.Right, z.load(n))
	b := make([]byte, n)
	for i := range b {
		b[i] = Blank
	}
	z.Left = append(z.Left, b)
	z.Last = append(z.Last, 0)
}

// Word gives the symbols of all zones from left to right.
func (z *Tape) Word() string {
	var w []byte
	for i := len(z.Left) - 1; i >= 0; i-- {
		for j := len(z.Left[i]) - 1; j >= 0; j-- {
			w = append(w, z.Left[i][j])
		}
	}
	w = append(w, z.Center)
	for _, r := range z.Right {
		w = append(w, r...)
	}
	return string(w)
}

// Timetable gives the largest zone that round t visits, the exponent of 2 in t.
func Timetable(t int) int { return bits.TrailingZeros(uint(t)) }
