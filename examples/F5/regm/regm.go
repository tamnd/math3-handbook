// Package regm is the register machine of F5 Chapter 1. A program is a
// numbered list of the instructions inc(r), dec(r, k) and halt; Run executes
// it with a step limit (alg:rgm-run), Trace records each configuration in the
// form of the trace tables of the text, Expand turns a program with macros
// into a plain program (alg:rgm-expand), and the file code.go has the pairing
// of F1 and the codes of sequences, strings and programs (alg:rgm-pair).
// Later chapters of F5 import the package.
package regm

import (
	"errors"
	"fmt"
	"io"
	"strconv"
	"strings"
)

// Op is the kind of an instruction.
type Op uint8

const (
	// Halt stops the machine.
	Halt Op = iota
	// Inc adds 1 to register R and goes to the next instruction.
	Inc
	// Dec subtracts 1 from register R and goes to the next instruction when
	// R is not zero, and jumps to instruction K when R is zero.
	Dec
)

// Instr is one instruction: inc(R), dec(R, K) or halt.
type Instr struct {
	Op   Op
	R, K int
}

// I, D and H build the three instructions.
func I(r int) Instr    { return Instr{Op: Inc, R: r} }
func D(r, k int) Instr { return Instr{Op: Dec, R: r, K: k} }
func H() Instr         { return Instr{Op: Halt} }

func (in Instr) String() string {
	switch in.Op {
	case Inc:
		return fmt.Sprintf("inc(%d)", in.R)
	case Dec:
		return fmt.Sprintf("dec(%d, %d)", in.R, in.K)
	}
	return "halt"
}

// Program is a register program. Instruction j of the text, for
// j = 1, ..., n, is p[j-1].
type Program []Instr

// String lists the program with the numbers of its instructions.
func (p Program) String() string {
	var b strings.Builder
	for j, in := range p {
		fmt.Fprintf(&b, "%d %v\n", j+1, in)
	}
	return b.String()
}

// MaxReg is the largest register that the program names, or -1.
func (p Program) MaxReg() int {
	m := -1
	for _, in := range p {
		if in.Op != Halt && in.R > m {
			m = in.R
		}
	}
	return m
}

// Parse reads a program written one instruction to a line, as "inc(1)",
// "dec(2, 7)" or "halt", each line optionally starting with its number. A '#'
// starts a comment. Numbers at the start of lines must be 1, 2, 3, ...
func Parse(src string) (Program, error) {
	var p Program
	for ln, line := range strings.Split(src, "\n") {
		if i := strings.IndexByte(line, '#'); i >= 0 {
			line = line[:i]
		}
		f := strings.Fields(strings.NewReplacer("(", " ", ")", " ", ",", " ").Replace(line))
		if len(f) == 0 {
			continue
		}
		if n, err := strconv.Atoi(f[0]); err == nil {
			if n != len(p)+1 {
				return nil, fmt.Errorf("line %d: instruction %d, want %d", ln+1, n, len(p)+1)
			}
			f = f[1:]
		}
		args := make([]int, 0, 2)
		for _, s := range f[1:] {
			n, err := strconv.Atoi(s)
			if err != nil || n < 0 {
				return nil, fmt.Errorf("line %d: bad number %q", ln+1, s)
			}
			args = append(args, n)
		}
		switch {
		case len(f) > 0 && f[0] == "inc" && len(args) == 1:
			p = append(p, I(args[0]))
		case len(f) > 0 && f[0] == "dec" && len(args) == 2:
			p = append(p, D(args[0], args[1]))
		case len(f) > 0 && f[0] == "halt" && len(args) == 0:
			p = append(p, H())
		default:
			return nil, fmt.Errorf("line %d: cannot read %q", ln+1, line)
		}
	}
	return p, nil
}

// MustParse is Parse for programs written in the source.
func MustParse(src string) Program {
	p, err := Parse(src)
	if err != nil {
		panic(err)
	}
	return p
}

// Config is a configuration: the number L of the next instruction and the
// contents R[0], R[1], ... of the registers. Registers past the end of R
// hold 0.
type Config struct {
	L int
	R []int
}

// Reg is the content of register r.
func (c Config) Reg(r int) int {
	if r < len(c.R) {
		return c.R[r]
	}
	return 0
}

func (c Config) String() string {
	parts := make([]string, len(c.R))
	for i, v := range c.R {
		parts[i] = strconv.Itoa(v)
	}
	return fmt.Sprintf("(%d; %s)", c.L, strings.Join(parts, ", "))
}

// Equal reports whether two configurations are the same, with missing
// registers read as 0.
func (c Config) Equal(d Config) bool {
	if c.L != d.L {
		return false
	}
	n := max(len(c.R), len(d.R))
	for r := 0; r < n; r++ {
		if c.Reg(r) != d.Reg(r) {
			return false
		}
	}
	return true
}

// Start is the initial configuration on the input x1, ..., xk: instruction 1,
// x_i in register i and 0 in every other register.
func Start(p Program, input ...int) Config {
	n := max(p.MaxReg(), len(input)) + 1
	c := Config{L: 1, R: make([]int, n)}
	copy(c.R[1:], input)
	return c
}

// Halted reports whether c is a halting configuration of p: its instruction
// is halt, or its number is not that of an instruction.
func (p Program) Halted(c Config) bool {
	return c.L < 1 || c.L > len(p) || p[c.L-1].Op == Halt
}

// Step does one step of p from c, in place. It must not be called on a
// halting configuration.
func (p Program) Step(c *Config) {
	// region step
	in := p[c.L-1]
	for in.R >= len(c.R) {
		c.R = append(c.R, 0)
	}
	switch in.Op {
	case Inc:
		c.R[in.R]++
		c.L++
	case Dec:
		if c.R[in.R] > 0 {
			c.R[in.R]--
			c.L++
		} else {
			c.L = in.K
		}
	}
	// endregion step
}

// Result is the outcome of a run with a step limit.
type Result struct {
	Halted bool   // the run reached a halting configuration
	Steps  int    // the number of steps done
	Out    int    // R0 at the end
	Final  Config // the last configuration
}

// ErrLimit reports a run that did not halt within its step limit.
var ErrLimit = errors.New("regm: no halt within the step limit")

// Run runs p on the input for at most limit steps (alg:rgm-run).
func Run(p Program, limit int, input ...int) Result {
	c := Start(p, input...)
	t := 0
	for !p.Halted(c) {
		if t == limit {
			return Result{Steps: t, Out: c.Reg(0), Final: c}
		}
		p.Step(&c)
		t++
	}
	return Result{Halted: true, Steps: t, Out: c.Reg(0), Final: c}
}

// Compute runs p on the input and returns R0, or ErrLimit.
func Compute(p Program, limit int, input ...int) (int, error) {
	r := Run(p, limit, input...)
	if !r.Halted {
		return 0, ErrLimit
	}
	return r.Out, nil
}

// Trace returns the configurations c0, c1, ..., ct of the run of p on the
// input, up to a halting configuration or up to limit steps.
func Trace(p Program, limit int, input ...int) []Config {
	c := Start(p, input...)
	out := []Config{clone(c)}
	for t := 0; t < limit && !p.Halted(c); t++ {
		p.Step(&c)
		out = append(out, clone(c))
	}
	return out
}

func clone(c Config) Config { return Config{L: c.L, R: append([]int(nil), c.R...)} }

// WriteTrace prints a trace as the tables of the text: one row for each
// step t, with the number of the next instruction and registers 0, ..., m.
func WriteTrace(w io.Writer, tr []Config, m int) {
	fmt.Fprintf(w, "%4s %4s", "t", "l")
	for r := 0; r <= m; r++ {
		fmt.Fprintf(w, " %4s", "R"+strconv.Itoa(r))
	}
	fmt.Fprintln(w)
	for t, c := range tr {
		fmt.Fprintf(w, "%4d %4d", t, c.L)
		for r := 0; r <= m; r++ {
			fmt.Fprintf(w, " %4d", c.Reg(r))
		}
		fmt.Fprintln(w)
	}
}

// Cycle runs p from the input and looks for a configuration that comes
// again, storing every configuration. It returns the first step s and the
// least period q with c_{s+q} = c_s, or ok = false if the run halts or does
// not repeat within limit steps. A run that repeats a configuration never
// halts, since each configuration has exactly one next configuration.
func Cycle(p Program, limit int, input ...int) (s, q int, ok bool) {
	tr := Trace(p, limit, input...)
	seen := map[string]int{}
	for t, c := range tr {
		key := fmt.Sprint(c.L, trimmed(c.R))
		if s0, found := seen[key]; found {
			return s0, t - s0, true
		}
		seen[key] = t
	}
	return 0, 0, false
}

func trimmed(r []int) []int {
	n := len(r)
	for n > 0 && r[n-1] == 0 {
		n--
	}
	return r[:n]
}
