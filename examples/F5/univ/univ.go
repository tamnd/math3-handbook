// Package univ is the universal program of F5 Chapter 6. Universal runs a
// register program from its number, with the registers of the program
// held in one number G = 2^R0 3^R1 5^R2 ... (alg:halt-universal);
// UniversalMacro writes the same interpreter as a macro program of
// Chapter 1, which regm.Expand turns into a plain register program; Smn
// is the program transformer of the s-m-n theorem (alg:halt-smn); Pad
// adds a halt at the end of a program (prop:halt-padding); and Dovetail
// runs a program on all its inputs in turns (alg:halt-dovetail). The numbers of
// programs are those of Chapter 1, on big integers as in the package mu.
package univ

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/F5/mu"
	"github.com/tamnd/math3-handbook/examples/F5/regm"
)

var (
	one = big.NewInt(1)
	two = big.NewInt(2)
)

var primes []int

// Prime returns p_i, the i-th prime, with p_1 = 2.
func Prime(i int) int {
	if len(primes) < i {
		primes = regm.Primes(2 * i)
	}
	return primes[i-1]
}

// Entry is the i-th entry of the sequence with the code e, and 0 when
// there is no such entry (i = 0 or i > lh(e)).
func Entry(e *big.Int, i int) *big.Int {
	a := mu.SeqDecode(e)
	if i < 1 || i > len(a) {
		return new(big.Int)
	}
	return a[i-1]
}

// Row is one cycle of the interpreter: the number L of the instruction it
// fetches, the number C of that instruction, and the code G of the
// registers before the instruction is carried out.
type Row struct {
	L int
	C *big.Int
	G *big.Int
}

// Universal runs the program with the number e on x, at most limit
// cycles of the interpreter, and returns the output, the cycles, and
// whether the run halted. Each cycle but the last carries out one step of
// P_e; the last one fetches the number 0 and stops.
func Universal(e *big.Int, limit int, x ...int) (out, cycles int, halted bool) {
	rows, halted := UniversalTrace(e, limit, x...)
	if !halted {
		return 0, len(rows), false
	}
	g := new(big.Int).Set(rows[len(rows)-1].G)
	m := new(big.Int)
	for {
		q, r := new(big.Int).QuoRem(g, two, m)
		if r.Sign() != 0 {
			break
		}
		g = q
		out++
	}
	return out, len(rows), true
}

// UniversalTrace returns the cycles of the interpreter on e and x, up to
// the cycle that fetches 0, or limit cycles.
func UniversalTrace(e *big.Int, limit int, x ...int) ([]Row, bool) {
	// region universal
	g := big.NewInt(1)
	for i, xi := range x {
		p := big.NewInt(int64(Prime(i + 2)))
		g.Mul(g, new(big.Int).Exp(p, big.NewInt(int64(xi)), nil))
	}
	var rows []Row
	l := 1
	for len(rows) < limit {
		c := Entry(e, l)
		rows = append(rows, Row{L: l, C: c, G: new(big.Int).Set(g)})
		if c.Sign() == 0 { // halt, or l is not an instruction
			return rows, true
		}
		if c.Bit(0) == 1 { // inc(r): c = 2r + 1
			r := new(big.Int).Rsh(c, 1).Int64()
			g.Mul(g, big.NewInt(int64(Prime(int(r)+1))))
			l++
			continue
		}
		// dec(r, j): c = 2 pi(r, j) + 2
		r, j := mu.Unpair(new(big.Int).Rsh(new(big.Int).Sub(c, two), 1))
		p := big.NewInt(int64(Prime(int(r.Int64()) + 1)))
		if q, m := new(big.Int).QuoRem(g, p, new(big.Int)); m.Sign() == 0 {
			g = q // R_r > 0: take one away
			l++
		} else {
			l = int(j.Int64()) // R_r = 0: jump
		}
	}
	return rows, false
	// endregion universal
}

// Decode returns the registers R0, ..., Rm coded in G.
func Decode(g *big.Int, m int) []int {
	regs := make([]int, m+1)
	g = new(big.Int).Set(g)
	for r := 0; r <= m; r++ {
		p := big.NewInt(int64(Prime(r + 1)))
		for {
			q, rem := new(big.Int).QuoRem(g, p, new(big.Int))
			if rem.Sign() != 0 {
				break
			}
			g = q
			regs[r]++
		}
	}
	return regs
}

// asm writes a macro program with named targets.
type asm struct {
	lines  regm.MacroProgram
	fix    map[int]string
	labels map[string]int
}

func (a *asm) emit(l regm.Line) { a.lines = append(a.lines, l) }
func (a *asm) label(s string)   { a.labels[s] = len(a.lines) + 1 }
func (a *asm) dec(r int, to string) {
	a.fix[len(a.lines)] = to
	a.emit(regm.L(regm.D(r, 0)))
}
func (a *asm) jump(to string) {
	a.fix[len(a.lines)] = to
	a.emit(regm.GotoL(0))
}

// The registers of the universal program, after e in R1 and the inputs.
const (
	regG = iota
	regL
	regC
	regP
	regA
	regTwo
	regW
	regR
	regJ
	numRegs
)

// UniversalMacro returns the universal program for programs of k inputs
// as a macro program of Chapter 1: e in R1, x_1, ..., x_k in R2, ...,
// R(k+1), and phi^(k)_e(x) in R0 when it halts. Its calls run the
// programs Entry, NthPrime, Mult, Div, Rem, UnpairFst and UnpairSnd of
// the package regm.
func UniversalMacro(k int) regm.MacroProgram {
	entry := regm.Expand(regm.EntryMacro)
	nth := regm.Expand(regm.NthPrimeMacro())
	b := k + 2
	G, L, C, P, A, Two, W, R, J := b+regG, b+regL, b+regC, b+regP, b+regA, b+regTwo, b+regW, b+regR, b+regJ
	a := &asm{fix: map[int]string{}, labels: map[string]int{}}
	a.emit(regm.L(regm.I(G))) // G = 1
	for i := 1; i <= k; i++ { // G = G * p_(i+1)^(x_i)
		for range i + 1 {
			a.emit(regm.L(regm.I(A)))
		}
		a.emit(regm.CallL(P, nth, A))
		a.emit(regm.ClearL(A))
		loop, end := "in"+string(rune('0'+i)), "end"+string(rune('0'+i))
		a.label(loop)
		a.dec(i+1, end)
		a.emit(regm.CallL(G, regm.Mult, G, P))
		a.jump(loop)
		a.label(end)
	}
	a.emit(regm.L(regm.I(Two)))
	a.emit(regm.L(regm.I(Two)))
	a.emit(regm.L(regm.I(L)))
	a.label("fetch")
	a.emit(regm.CallL(C, entry, 1, L)) // C = entry(e, L)
	a.dec(C, "out")                    // 0: halt; else C = c - 1
	a.emit(regm.CallL(A, regm.Rem, C, Two))
	a.dec(A, "inc") // c - 1 even: c = 2r + 1
	// c = 2 pi(r, j) + 2, and C = c - 1 = 2 pi(r, j) + 1
	a.emit(regm.CallL(W, regm.Div, C, Two))
	a.emit(regm.CallL(R, regm.UnpairFst, W))
	a.emit(regm.CallL(J, regm.UnpairSnd, W))
	a.emit(regm.L(regm.I(R)))
	a.emit(regm.CallL(P, nth, R))
	a.emit(regm.CallL(A, regm.Rem, G, P))
	a.dec(A, "sub") // p_(r+1) divides G: R_r > 0
	a.emit(regm.ClearL(A))
	a.emit(regm.CopyL(J, L))
	a.jump("fetch")
	a.label("sub")
	a.emit(regm.CallL(G, regm.Div, G, P))
	a.emit(regm.L(regm.I(L)))
	a.jump("fetch")
	a.label("inc")
	a.emit(regm.CallL(R, regm.Div, C, Two))
	a.emit(regm.L(regm.I(R)))
	a.emit(regm.CallL(P, nth, R))
	a.emit(regm.CallL(G, regm.Mult, G, P))
	a.emit(regm.L(regm.I(L)))
	a.jump("fetch")
	a.label("out") // R0 = the exponent of 2 in G
	a.emit(regm.CallL(A, regm.Rem, G, Two))
	a.dec(A, "half")
	a.emit(regm.L(regm.H()))
	a.label("half")
	a.emit(regm.CallL(G, regm.Div, G, Two))
	a.emit(regm.L(regm.I(0)))
	a.jump("out")
	for i, to := range a.fix {
		n := a.labels[to]
		if a.lines[i].Kind == regm.Goto {
			a.lines[i].K = n
		} else {
			a.lines[i].In.K = n
		}
	}
	return a.lines
}

// Smn returns the program that, on y_1, ..., y_n, does what p does on
// a_1, ..., a_m, y_1, ..., y_n (alg:halt-smn). It moves R_n, ..., R_1 up
// to R_(n+m), ..., R_(m+1), puts a_j into R_j with a_j instructions
// inc(j), and then runs p with its jumps moved by the length of this
// prefix.
func Smn(p regm.Program, n int, a ...int) regm.Program {
	// region smn
	m := len(a)
	z := max(p.MaxReg(), m+n) + 1 // a register that stays 0
	var q regm.Program
	for i := n; i >= 1; i-- { // move R_i into R_(i+m)
		s := len(q) + 1
		q = append(q, regm.D(i, s+3), regm.I(i+m), regm.D(z, s))
	}
	for j, aj := range a {
		for range aj {
			q = append(q, regm.I(j+1))
		}
	}
	h := len(q)
	for _, in := range p {
		if in.Op == regm.Dec && in.K >= 1 {
			in.K += h
		}
		q = append(q, in)
	}
	return q
	// endregion smn
}

// SmnIndex is s^m_n(e, a): the number of Smn(P_e, n, a...).
func SmnIndex(e *big.Int, n int, a ...int) *big.Int {
	return mu.ProgramCode(Smn(mu.ProgramOf(e), n, a...))
}

// Pad returns the number of P_e followed by one halt: a larger number
// with the same function (prop:halt-padding).
func Pad(e *big.Int) *big.Int {
	return mu.ProgramCode(append(mu.ProgramOf(e), regm.H()))
}

// Found is a halting run found by Dovetail: the run on X halts after
// Steps steps, and it was seen at stage Stage = X + Steps.
type Found struct{ X, Steps, Stage int }

// Dovetail carries out the stages 0, 1, ..., stages of alg:halt-dovetail
// for a program with one input: at stage s it runs the program on x for
// s - x steps, for x = 0, 1, ..., s, and reports each x whose run halts,
// the first time it does. So it visits the pairs (x, t) diagonal by
// diagonal, in the order of the numbers pi(t, x) of Chapter 1.
func Dovetail(p regm.Program, stages int) []Found {
	return dovetail(stages, func(x, t int) (int, bool) {
		r := regm.Run(p, t, x)
		return r.Steps, r.Halted
	})
}

// DovetailK is Dovetail for the runs of P_x on x, which lists K.
func DovetailK(stages int) []Found {
	return dovetail(stages, func(x, t int) (int, bool) {
		r := regm.Run(regm.ProgramOf(x), t, x)
		return r.Steps, r.Halted
	})
}

func dovetail(stages int, run func(x, t int) (int, bool)) []Found {
	// region dovetail
	var out []Found
	seen := map[int]bool{}
	for s := 0; s <= stages; s++ {
		for x := 0; x <= s; x++ {
			if seen[x] {
				continue
			}
			if steps, ok := run(x, s-x); ok {
				seen[x] = true
				out = append(out, Found{X: x, Steps: steps, Stage: s})
			}
		}
	}
	return out
	// endregion dovetail
}
