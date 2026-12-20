package hier

import (
	"fmt"
	"strconv"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F5/regm"
)

// Ask is the fourth instruction of an oracle machine: ask(r, k) goes to the
// next instruction when R_r is in the oracle set, and jumps to instruction k
// when it is not (def:ahier-oracle). It extends the kinds of regm.
const Ask regm.Op = regm.Dec + 1

// A builds the instruction ask(r, k).
func A(r, k int) regm.Instr { return regm.Instr{Op: Ask, R: r, K: k} }

// Show prints an instruction of an oracle program.
func Show(in regm.Instr) string {
	if in.Op == Ask {
		return fmt.Sprintf("ask(%d, %d)", in.R, in.K)
	}
	return in.String()
}

// Parse reads an oracle program in the format of regm.Parse, with ask(r, k)
// as a fourth instruction.
func Parse(src string) (regm.Program, error) {
	var p regm.Program
	for ln, line := range strings.Split(src, "\n") {
		f := strings.Fields(strings.NewReplacer("(", " ", ")", " ", ",", " ").Replace(line))
		if len(f) > 0 {
			if _, err := strconv.Atoi(f[0]); err == nil {
				f = f[1:]
			}
		}
		if len(f) == 3 && f[0] == "ask" {
			r, err1 := strconv.Atoi(f[1])
			k, err2 := strconv.Atoi(f[2])
			if err1 != nil || err2 != nil || r < 0 || k < 0 {
				return nil, fmt.Errorf("line %d: cannot read %q", ln+1, line)
			}
			p = append(p, A(r, k))
			continue
		}
		if len(f) == 0 {
			continue
		}
		q, err := regm.Parse(strings.Join(f, " "))
		if err != nil {
			return nil, fmt.Errorf("line %d: %v", ln+1, err)
		}
		p = append(p, q...)
	}
	return p, nil
}

// MustParse is Parse for programs written in the source.
func MustParse(src string) regm.Program {
	p, err := Parse(src)
	if err != nil {
		panic(err)
	}
	return p
}

// Query is one question to the oracle: the step, the number asked and the
// answer.
type Query struct {
	Step, X int
	In      bool
}

// Result is the outcome of a run with an oracle.
type Result struct {
	Halted  bool
	Steps   int
	Out     int
	Queries []Query
}

// Run runs the oracle program p with the oracle set given by in, on the
// input, for at most limit steps (alg:ahier-oracle).
func Run(p regm.Program, in func(int) bool, limit int, input ...int) Result {
	c := regm.Start(p, input...)
	var qs []Query
	for t := 0; ; t++ {
		if p.Halted(c) {
			return Result{Halted: true, Steps: t, Out: c.Reg(0), Queries: qs}
		}
		if t == limit {
			return Result{Steps: t, Out: c.Reg(0), Queries: qs}
		}
		// region ask
		if ins := p[c.L-1]; ins.Op == Ask {
			x := c.Reg(ins.R)
			ans := in(x)
			qs = append(qs, Query{Step: t, X: x, In: ans})
			if ans {
				c.L++
			} else {
				c.L = ins.K
			}
			continue
		}
		p.Step(&c) // inc, dec and halt as in regm
		// endregion ask
	}
}

// Plain replaces each ask(r, k) by dec(z, k), with z a register that is
// neither used by p nor the input register 1, so that it holds 0. With the empty oracle the two programs do the
// same steps, which gives ∅′ ≡ K (prop:ahier-empty-jump).
func Plain(p regm.Program) regm.Program {
	z := max(p.MaxReg(), 1) + 1
	q := make(regm.Program, len(p))
	for i, in := range p {
		q[i] = in
		if in.Op == Ask {
			q[i] = regm.D(z, in.K)
		}
	}
	return q
}

// InstrCode is the number of an oracle instruction: halt is 0, inc(r) is
// 3r + 1, dec(r, k) is 3π(r, k) + 2 and ask(r, k) is 3π(r, k) + 3.
func InstrCode(in regm.Instr) int {
	switch in.Op {
	case regm.Inc:
		return 3*in.R + 1
	case regm.Dec:
		return 3*regm.Pair(in.R, in.K) + 2
	case Ask:
		return 3*regm.Pair(in.R, in.K) + 3
	}
	return 0
}

// InstrOf is the inverse of InstrCode.
func InstrOf(c int) regm.Instr {
	if c == 0 {
		return regm.H()
	}
	if c%3 == 1 {
		return regm.I((c - 1) / 3)
	}
	r, k := regm.Unpair((c - 2) / 3)
	if c%3 == 2 {
		return regm.D(r, k)
	}
	r, k = regm.Unpair((c - 3) / 3)
	return A(r, k)
}

// Code is the number of an oracle program, the sequence code of the numbers
// of its instructions; ProgramOf is its inverse.
func Code(p regm.Program) int {
	a := make([]int, len(p))
	for i, in := range p {
		a[i] = InstrCode(in)
	}
	return regm.SeqCode(a...)
}

func ProgramOf(e int) regm.Program {
	var p regm.Program
	for _, c := range regm.SeqDecode(e) {
		p = append(p, InstrOf(c))
	}
	return p
}

// NextIn is the oracle program that outputs the least y ≥ x in the oracle
// set, and runs forever when there is none. Register 2 stays 0, so
// dec(2, k) is a jump to k.
var NextIn = MustParse(`
1 ask(1, 5)
2 dec(1, 7)
3 inc(0)
4 dec(2, 2)
5 inc(1)
6 dec(2, 1)
`)
