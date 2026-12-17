package tm

import (
	"fmt"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F5/regm"
)

// FromRegm compiles a register program for functions of k arguments into a
// Turing machine that computes the same partial function on unary inputs
// (thm:turm-simulates-regm, alg:turm-from-regm). The machine keeps the
// registers R_0, ..., R_m on its tape as
//
//	$ 1^{r_0} # 1^{r_1} # ... # 1^{r_m} #
//
// and starts each instruction with its head on the first cell of the block
// of R_0, just right of $.
//
//   - Set-up: on the input 1^{x_1} _ ... _ 1^{x_k} it replaces each blank
//     between the inputs and the blank after them by #, adds # for the
//     registers R_{k+1}, ..., R_m, walks back, and writes # and $ on the
//     left for the empty register R_0.
//   - inc(r): pass r of the # to the first cell of the block of R_r, write 1
//     there and shift the rest of the tape one cell to the right, carrying
//     one symbol in the state; walk back to $.
//   - dec(r, k): pass r of the #; on a # the register is 0, so walk back
//     and go to instruction k; on a 1, mark it X, walk back to $ and shift
//     the tape from $ to the mark one cell to the right, which deletes the 1.
//   - halt, or an instruction number outside 1, ..., n: erase every block
//     but that of R_0, erase $, and halt on the first 1 of R_0.
func FromRegm(p regm.Program, k int) *Machine {
	n := len(p)
	m := max(p.MaxReg(), k)
	var rows []string
	row := func(q string, a byte, b byte, d string, next string) {
		rows = append(rows, fmt.Sprintf("%s %c %c %s %s", q, a, b, d, next))
	}
	entry := func(j int) string {
		if j < 1 || j > n || p[j-1].Op == regm.Halt {
			return "c0"
		}
		return fmt.Sprintf("%d:%d", j, p[j-1].R)
	}
	// Set-up.
	for i := 1; i <= k; i++ {
		s := fmt.Sprintf("s%d", i)
		next := fmt.Sprintf("s%d", i+1)
		if i == k {
			next = fmt.Sprintf("t%d", k+1)
		}
		row(s, '1', '1', "R", s)
		row(s, Blank, '#', "R", next)
	}
	for i := k + 1; i <= m; i++ {
		row(fmt.Sprintf("t%d", i), Blank, '#', "R", fmt.Sprintf("t%d", i+1))
	}
	last := fmt.Sprintf("t%d", m+1)
	row(last, Blank, Blank, "L", "u")
	row("u", '1', '1', "L", "u")
	row("u", '#', '#', "L", "u")
	row("u", Blank, '#', "L", "v")
	row("v", Blank, '$', "R", entry(1))
	start := "s1"
	if k == 0 {
		start = "t1"
	}
	// The instructions.
	for j := 1; j <= n; j++ {
		in := p[j-1]
		if in.Op == regm.Halt {
			continue
		}
		ret := fmt.Sprintf("%d/ret", j)
		row(ret, '1', '1', "L", ret)
		row(ret, '#', '#', "L", ret)
		row(ret, '$', '$', "R", entry(j+1))
		for c := in.R; c > 0; c-- {
			q := fmt.Sprintf("%d:%d", j, c)
			row(q, '1', '1', "R", q)
			row(q, '#', '#', "R", fmt.Sprintf("%d:%d", j, c-1))
		}
		at := fmt.Sprintf("%d:0", j)
		switch in.Op {
		case regm.Inc:
			// Write 1 and carry the old symbol to the right.
			row(at, '1', '1', "R", fmt.Sprintf("%d/c1", j))
			row(at, '#', '1', "R", fmt.Sprintf("%d/c#", j))
			for _, c := range []byte{'1', '#'} {
				q := fmt.Sprintf("%d/c%c", j, c)
				row(q, '1', c, "R", fmt.Sprintf("%d/c1", j))
				row(q, '#', c, "R", fmt.Sprintf("%d/c#", j))
				row(q, Blank, c, "L", ret)
			}
		case regm.Dec:
			zero := fmt.Sprintf("%d/z", j)
			row(at, '#', '#', "L", zero)
			row(zero, '1', '1', "L", zero)
			row(zero, '#', '#', "L", zero)
			row(zero, '$', '$', "R", entry(in.K))
			// Mark the 1, walk back, and shift from $ to the mark.
			del := fmt.Sprintf("%d/d", j)
			row(at, '1', 'X', "L", del)
			row(del, '1', '1', "L", del)
			row(del, '#', '#', "L", del)
			row(del, '$', Blank, "R", fmt.Sprintf("%d/s$", j))
			for _, c := range []byte{'$', '1', '#'} {
				q := fmt.Sprintf("%d/s%c", j, c)
				row(q, '1', c, "R", fmt.Sprintf("%d/s1", j))
				row(q, '#', c, "R", fmt.Sprintf("%d/s#", j))
				if c == '$' { // the 1 was right of $: the shift is done
					row(q, 'X', c, "R", entry(j+1))
				} else {
					row(q, 'X', c, "L", ret)
				}
			}
		}
	}
	// Clean-up: keep R_0 only.
	row("c0", '1', '1', "R", "c0")
	row("c0", '#', Blank, "R", "c1")
	row("c1", '1', Blank, "R", "c1")
	row("c1", '#', Blank, "R", "c1")
	row("c1", Blank, Blank, "L", "c2")
	row("c2", Blank, Blank, "L", "c2")
	row("c2", '1', '1', "L", "c3")
	row("c2", '$', Blank, "R", "h")
	row("c3", '1', '1', "L", "c3")
	row("c3", '$', Blank, "R", "h")
	return New("FromRegm", start, "h", dedup(rows)...)
}

// dedup drops rows that are the same as an earlier row; two different rows
// for one state and symbol make New panic.
func dedup(rows []string) []string {
	seen := map[string]bool{}
	var out []string
	for _, r := range rows {
		if !seen[r] {
			seen[r] = true
			out = append(out, r)
		}
	}
	return out
}

// Unary writes the inputs x_1, ..., x_k as 1^{x_1} _ ... _ 1^{x_k}.
func Unary(xs ...int) string {
	parts := make([]string, len(xs))
	for i, x := range xs {
		parts[i] = strings.Repeat("1", x)
	}
	return strings.Join(parts, string(Blank))
}
