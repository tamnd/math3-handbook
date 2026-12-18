package prec

import (
	"fmt"
	"strings"
)

// LOp is the kind of a LOOP instruction.
type LOp uint8

const (
	// LZero sets R to 0.
	LZero LOp = iota
	// LInc adds 1 to R.
	LInc
	// LCopy sets R to the value of S.
	LCopy
	// LLoop runs Body as many times as R holds on entry.
	LLoop
)

// LInstr is one instruction of a LOOP program.
type LInstr struct {
	Op   LOp
	R, S int
	Body []LInstr
}

// LOOP instructions.
func ZeroL(r int) LInstr                 { return LInstr{Op: LZero, R: r} }
func IncL(r int) LInstr                  { return LInstr{Op: LInc, R: r} }
func CopyLp(r, s int) LInstr             { return LInstr{Op: LCopy, R: r, S: s} }
func LoopL(r int, body ...LInstr) LInstr { return LInstr{Op: LLoop, R: r, Body: body} }

// Depth is the nesting depth of the loops of a program.
func Depth(p []LInstr) int {
	d := 0
	for _, in := range p {
		if in.Op == LLoop {
			d = max(d, 1+Depth(in.Body))
		}
	}
	return d
}

// MaxRegL is the largest register that p names.
func MaxRegL(p []LInstr) int {
	m := 0
	for _, in := range p {
		m = max(m, in.R, in.S)
		if in.Op == LLoop {
			m = max(m, MaxRegL(in.Body))
		}
	}
	return m
}

// region loop
// RunLoop runs a LOOP program on the registers r and returns the number of
// instructions it executes, counting a loop once on entry. The number of
// passes of a loop is read once, when the loop starts, so changes to its
// register inside the body do not change it.
func RunLoop(p []LInstr, r []int) int {
	steps := 0
	for _, in := range p {
		steps++
		switch in.Op {
		case LZero:
			r[in.R] = 0
		case LInc:
			r[in.R]++
		case LCopy:
			r[in.R] = r[in.S]
		case LLoop:
			for n := r[in.R]; n > 0; n-- {
				steps += RunLoop(in.Body, r)
			}
		}
	}
	return steps
}

// endregion loop

// Compute runs p with x_1, ..., x_k in R_1, ..., R_k and every other
// register 0, and returns R_0 and the number of steps.
func Compute(p []LInstr, x ...int) (int, int) {
	r := make([]int, max(MaxRegL(p), len(x))+1)
	copy(r[1:], x)
	steps := RunLoop(p, r)
	return r[0], steps
}

// WriteLoop writes p with one instruction a line, indented by depth.
func WriteLoop(p []LInstr) string {
	var b strings.Builder
	var w func([]LInstr, int)
	w = func(p []LInstr, d int) {
		for _, in := range p {
			pad := strings.Repeat("  ", d)
			switch in.Op {
			case LZero:
				fmt.Fprintf(&b, "%sR%d <- 0\n", pad, in.R)
			case LInc:
				fmt.Fprintf(&b, "%sR%d <- R%d + 1\n", pad, in.R, in.R)
			case LCopy:
				fmt.Fprintf(&b, "%sR%d <- R%d\n", pad, in.R, in.S)
			case LLoop:
				fmt.Fprintf(&b, "%sLOOP R%d DO\n", pad, in.R)
				w(in.Body, d+1)
				fmt.Fprintf(&b, "%sEND\n", pad)
			}
		}
	}
	w(p, 0)
	return b.String()
}

// AddL computes R_1 + R_2, MultL computes R_1 R_2, Pow2L computes 2^R_1 and
// FactL computes R_1!.
var (
	AddL  = []LInstr{CopyLp(0, 1), LoopL(2, IncL(0))}
	MultL = []LInstr{ZeroL(0), LoopL(2, LoopL(1, IncL(0)))}
	// Pow2L doubles R_0 R_1 times: R_0 <- 1, then R_2 <- R_0 and add R_2 to R_0.
	Pow2L = []LInstr{ZeroL(0), IncL(0), LoopL(1, CopyLp(2, 0), LoopL(2, IncL(0)))}
	// FactL keeps the counter y + 1 in R_2 and the product in R_0: each pass
	// adds 1 to R_2 and multiplies R_0 by R_2, with R_3 as scratch.
	FactL = []LInstr{
		ZeroL(0), IncL(0), ZeroL(2),
		LoopL(1,
			IncL(2),
			CopyLp(3, 0), ZeroL(0),
			LoopL(2, LoopL(3, IncL(0)))),
	}
)
