package mu

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/F5/regm"
)

// The codes of computations are too large for int, so this file repeats
// the pairing and the codes of sequences of Chapter 1 on big integers.

var one = big.NewInt(1)

// Pair is pi(m, n) = T(m + n) + n on big integers.
func Pair(m, n *big.Int) *big.Int {
	d := new(big.Int).Add(m, n)
	t := new(big.Int).Mul(d, new(big.Int).Add(d, one))
	t.Rsh(t, 1)
	return t.Add(t, n)
}

// Unpair is the inverse of Pair: d is the largest number with T(d) <= z,
// found as the floor of (sqrt(8z + 1) - 1)/2.
func Unpair(z *big.Int) (m, n *big.Int) {
	r := new(big.Int).Lsh(z, 3)
	r.Add(r, one)
	r.Sqrt(r)
	r.Sub(r, one)
	d := r.Rsh(r, 1)
	t := new(big.Int).Mul(d, new(big.Int).Add(d, one))
	t.Rsh(t, 1)
	n = new(big.Int).Sub(z, t)
	m = new(big.Int).Sub(d, n)
	return m, n
}

// SeqCode is the code 1 + pi(a1, code(a2, ..., ak)) of Chapter 1, with 0
// for the empty sequence.
func SeqCode(a ...*big.Int) *big.Int {
	c := new(big.Int)
	for i := len(a) - 1; i >= 0; i-- {
		c = Pair(a[i], c)
		c.Add(c, one)
	}
	return c
}

// SeqDecode is the inverse of SeqCode.
func SeqDecode(z *big.Int) []*big.Int {
	var a []*big.Int
	z = new(big.Int).Set(z)
	for z.Sign() > 0 {
		h, rest := Unpair(new(big.Int).Sub(z, one))
		a = append(a, h)
		z = rest
	}
	return a
}

// ConfigCode is the code of a configuration: the code of the sequence
// l, R0, R1, ..., Rm (def:murec-t-predicate).
func ConfigCode(c regm.Config) *big.Int {
	a := []*big.Int{big.NewInt(int64(c.L))}
	for _, r := range c.R {
		a = append(a, big.NewInt(int64(r)))
	}
	return SeqCode(a...)
}

// ConfigOf is the configuration with the code z, and false when z codes an
// empty sequence or an entry does not fit in an int.
func ConfigOf(z *big.Int) (regm.Config, bool) {
	a := SeqDecode(z)
	if len(a) == 0 {
		return regm.Config{}, false
	}
	for _, v := range a {
		if !v.IsInt64() {
			return regm.Config{}, false
		}
	}
	c := regm.Config{L: int(a[0].Int64())}
	for _, v := range a[1:] {
		c.R = append(c.R, int(v.Int64()))
	}
	return c, true
}

// ProgramCode is the number of a program of Chapter 1 (prop:rgm-numbering)
// on big integers: the code of the sequence of the numbers of its
// instructions.
func ProgramCode(p regm.Program) *big.Int {
	a := make([]*big.Int, len(p))
	for i, in := range p {
		a[i] = big.NewInt(int64(regm.InstrCode(in)))
	}
	return SeqCode(a...)
}

// ProgramOf is the program P_e with the number e.
func ProgramOf(e *big.Int) regm.Program {
	var p regm.Program
	for _, c := range SeqDecode(e) {
		p = append(p, regm.InstrOf(int(c.Int64())))
	}
	return p
}

// region kleene
// History returns the code s of the computation of the program P_e on x:
// the code of the sequence of the codes of c_0, c_1, ..., c_t, where c_t is
// the first halting configuration. It returns false when the run does not
// halt within limit steps.
func History(e *big.Int, limit int, x ...int) (*big.Int, bool) {
	p := ProgramOf(e)
	tr := regm.Trace(p, limit, x...)
	if !p.Halted(tr[len(tr)-1]) {
		return nil, false
	}
	codes := make([]*big.Int, len(tr))
	for i, c := range tr {
		codes[i] = ConfigCode(c)
	}
	return SeqCode(codes...), true
}

// T is Kleene's predicate: s is the code of a halting computation of P_e
// on the input x. It checks the first configuration, each step, and that
// the last configuration halts and is the only one that does.
func T(e *big.Int, x []int, s *big.Int) bool {
	p := ProgramOf(e)
	cs := SeqDecode(s)
	if len(cs) == 0 {
		return false
	}
	want := ConfigCode(regm.Start(p, x...))
	for i, z := range cs {
		if z.Cmp(want) != 0 {
			return false
		}
		c, _ := ConfigOf(z)
		if p.Halted(c) {
			return i == len(cs)-1
		}
		p.Step(&c)
		want = ConfigCode(c)
	}
	return false
}

// U is the output of a computation: R0 in its last configuration.
func U(s *big.Int) int {
	cs := SeqDecode(s)
	c, _ := ConfigOf(cs[len(cs)-1])
	return c.Reg(0)
}

// endregion kleene
