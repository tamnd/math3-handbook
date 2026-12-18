package regm

import "fmt"

// Kind is the kind of a line of a macro program.
type Kind uint8

const (
	// Plain is an instruction inc(r), dec(r, k) or halt; k is a line number.
	Plain Kind = iota
	// Goto jumps to line K.
	Goto
	// Clear sets register R to 0.
	Clear
	// Copy sets register S to the content of register R, and keeps R.
	Copy
	// Call sets register S to the value of the program Sub on the
	// registers Args, and runs forever if Sub does not halt.
	Call
)

// Line is one line of a macro program.
type Line struct {
	Kind Kind
	In   Instr   // Plain
	K    int     // Goto
	R, S int     // Clear R; Copy R to S; Call into S
	Sub  Program // Call
	Args []int   // Call
}

// The lines of a macro program.
func L(in Instr) Line                       { return Line{Kind: Plain, In: in} }
func GotoL(k int) Line                      { return Line{Kind: Goto, K: k} }
func ClearL(r int) Line                     { return Line{Kind: Clear, R: r} }
func CopyL(r, s int) Line                   { return Line{Kind: Copy, R: r, S: s} }
func CallL(s int, q Program, a ...int) Line { return Line{Kind: Call, S: s, Sub: q, Args: a} }

func (l Line) String() string {
	switch l.Kind {
	case Goto:
		return fmt.Sprintf("goto %d", l.K)
	case Clear:
		return fmt.Sprintf("clear(%d)", l.R)
	case Copy:
		return fmt.Sprintf("copy(%d, %d)", l.R, l.S)
	case Call:
		return fmt.Sprintf("R%d := f%v", l.S, l.Args)
	}
	return l.In.String()
}

// MacroProgram is a numbered list of lines; line j is m[j-1].
type MacroProgram []Line

// MaxReg is the largest register that a line names (not the registers inside
// the programs that the lines call).
func (m MacroProgram) MaxReg() int {
	r := -1
	for _, l := range m {
		switch l.Kind {
		case Plain:
			if l.In.Op != Halt {
				r = max(r, l.In.R)
			}
		case Clear:
			r = max(r, l.R)
		case Copy, Call:
			r = max(r, l.R, l.S)
			for _, a := range l.Args {
				r = max(r, a)
			}
		}
	}
	return r
}

// A target of a jump in a block: a line of the macro program, a place in
// the block, or the end of the block.
type target struct {
	kind int // 0 line, 1 local, 2 exit
	n    int
}

type binstr struct {
	op  Op
	r   int
	tgt target
}

// Expand turns a macro program into a plain program with the same runs on
// the registers of the macro program (alg:rgm-expand, prop:rgm-macro). The
// fresh registers come after the largest register of m: first a register z
// that no instruction increases, so that dec(z, k) always jumps, then a
// register t for copying, then a block of registers for each call.
func Expand(m MacroProgram) Program {
	return ExpandK(m, 0)
}

// ExpandK is Expand for a macro program that is run on k arguments: its
// fresh registers come after R_k as well, so that no argument lands in z
// or t when the program names fewer registers than it has arguments, as
// copy(2, 0) does for the projection proj^3_2.
func ExpandK(m MacroProgram, k int) Program {
	// region expand
	z := max(m.MaxReg(), k) + 1
	t := z + 1
	next := t + 1
	blocks := make([][]binstr, len(m))
	for j, l := range m {
		var b []binstr
		switch l.Kind {
		case Plain:
			b = []binstr{{l.In.Op, l.In.R, target{0, l.In.K}}}
		case Goto:
			b = []binstr{{Dec, z, target{0, l.K}}}
		case Clear:
			b = clearBlock(l.R, z, 0)
		case Copy:
			b = copyBlock(l.R, l.S, t, z, 0)
		case Call:
			b, next = callBlock(l, z, t, next)
		}
		blocks[j] = b
	}
	// addr[j] is the address of the first instruction of line j+1, and
	// addr[len(m)] is the address after the last instruction.
	addr := make([]int, len(m)+1)
	addr[0] = 1
	for j, b := range blocks {
		addr[j+1] = addr[j] + len(b)
	}
	var p Program
	for j, b := range blocks {
		for _, bi := range b {
			in := Instr{Op: bi.op, R: bi.r}
			if bi.op == Dec {
				switch bi.tgt.kind {
				case 0: // a line of the macro program; any other number halts
					k := bi.tgt.n
					if k >= 1 && k <= len(m) {
						in.K = addr[k-1]
					} else {
						in.K = addr[len(m)]
					}
				case 1:
					in.K = addr[j] + bi.tgt.n
				case 2:
					in.K = addr[j+1]
				}
			}
			p = append(p, in)
		}
	}
	return p
	// endregion expand
}

// clearBlock empties register r. Its instructions start at offset o of
// their block.
func clearBlock(r, z, o int) []binstr {
	return []binstr{
		{Dec, r, target{1, o + 2}},
		{Dec, z, target{1, o}},
	}
}

// copyBlock sets s to r through the empty register t, which it leaves empty:
// it empties s, moves r into s and t, and moves t back into r.
func copyBlock(r, s, t, z, o int) []binstr {
	if r == s {
		return nil
	}
	return []binstr{
		{Dec, s, target{1, o + 2}}, // o+0: empty s
		{Dec, z, target{1, o}},
		{Dec, r, target{1, o + 6}}, // o+2: move r to s and t
		{Inc, s, target{}},
		{Inc, t, target{}},
		{Dec, z, target{1, o + 2}},
		{Dec, t, target{1, o + 9}}, // o+6: move t back to r
		{Inc, r, target{}},
		{Dec, z, target{1, o + 6}},
	}
}

// callBlock empties fresh registers u_0, ..., u_q for the registers of the
// program, copies the arguments into u_1, u_2, ..., runs the program on the
// u's, with halt and every jump out of the program sent to the end of the
// program, and copies u_0 into s.
func callBlock(l Line, z, t, next int) ([]binstr, int) {
	q := max(l.Sub.MaxReg(), len(l.Args), 0)
	u := func(r int) int { return next + r }
	var b []binstr
	for r := 0; r <= q; r++ {
		b = append(b, clearBlock(u(r), z, len(b))...)
	}
	for i, a := range l.Args {
		b = append(b, copyBlock(a, u(i+1), t, z, len(b))...)
	}
	start := len(b)
	end := start + len(l.Sub)
	for _, in := range l.Sub {
		switch in.Op {
		case Inc:
			b = append(b, binstr{Inc, u(in.R), target{}})
		case Dec:
			k := end
			if in.K >= 1 && in.K <= len(l.Sub) {
				k = start + in.K - 1
			}
			b = append(b, binstr{Dec, u(in.R), target{1, k}})
		case Halt:
			b = append(b, binstr{Dec, z, target{1, end}})
		}
	}
	b = append(b, copyBlock(u(0), l.S, t, z, len(b))...)
	return b, next + q + 1
}

// RunMacro runs a macro program by the meaning of its lines, with a limit on
// the number of lines done and on the steps of each call. It is the
// specification that Expand is tested against.
func RunMacro(m MacroProgram, limit int, input ...int) (Config, bool) {
	c := Config{L: 1, R: make([]int, max(m.MaxReg(), len(input))+1)}
	copy(c.R[1:], input)
	for n := 0; n < limit; n++ {
		if c.L < 1 || c.L > len(m) {
			return c, true
		}
		l := m[c.L-1]
		switch l.Kind {
		case Plain:
			if l.In.Op == Halt {
				return c, true
			}
			switch r := l.In.R; {
			case l.In.Op == Inc:
				c.R[r]++
				c.L++
			case c.R[r] > 0:
				c.R[r]--
				c.L++
			default:
				c.L = l.In.K
			}
		case Goto:
			c.L = l.K
		case Clear:
			c.R[l.R] = 0
			c.L++
		case Copy:
			c.R[l.S] = c.R[l.R]
			c.L++
		case Call:
			args := make([]int, len(l.Args))
			for i, a := range l.Args {
				args[i] = c.R[a]
			}
			r := Run(l.Sub, limit, args...)
			if !r.Halted {
				return c, false
			}
			c.R[l.S] = r.Out
			c.L++
		}
	}
	return c, false
}
