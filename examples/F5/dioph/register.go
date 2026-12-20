package dioph

import (
	"fmt"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/F5/regm"
)

// EvenNormal is HaltsIfEven of Chapter 1 in normal form, with three
// instructions: 1 dec(1, 4), 2 dec(1, 2), 3 dec(2, 1). It reaches line 4
// exactly on the even inputs; on an odd input line 2 jumps to itself.
var EvenNormal = regm.Program{regm.D(1, 4), regm.D(1, 2), regm.D(2, 1)}

// Normal reports whether p is in normal form: no halt, and every jump in
// 1, ..., n + 1, where n is the length of p.
func Normal(p regm.Program) bool {
	for _, in := range p {
		if in.Op == regm.Halt || in.Op == regm.Dec && (in.K < 1 || in.K > len(p)+1) {
			return false
		}
	}
	return true
}

// Normalize returns a program in normal form that halts on the same inputs
// of k arguments, after the same number of steps: a halt becomes dec(z, n + 1)
// for a register z that is never used, and a jump outside 1, ..., n becomes
// a jump to n + 1.
func Normalize(p regm.Program, k int) regm.Program {
	n, z := len(p), max(p.MaxReg(), k)+1
	q := make(regm.Program, n)
	for i, in := range p {
		switch {
		case in.Op == regm.Halt:
			q[i] = regm.D(z, n+1)
		case in.Op == regm.Dec && (in.K < 1 || in.K > n):
			q[i] = regm.D(in.R, n+1)
		default:
			q[i] = in
		}
	}
	return q
}

// Arith holds the numbers of the conditions of prop:mrdp-register for one
// halting run of a program in normal form: each number has the digit of
// step t at the place of B^t, in base B = 2^K.
type Arith struct {
	N, S, K int        // n instructions, s steps, B = 2^K
	B, I    *big.Int   // I = 1 + B + ... + B^s
	R, Z    []*big.Int // R_j and Z_j for the registers j = 0, ..., m
	L       []*big.Int // L_1, ..., L_{n+1}, at the index of the line
	M, X    []*big.Int // M_i and X_i for the lines i of dec instructions
}

func b2i(b bool) int {
	if b {
		return 1
	}
	return 0
}

// Arithmetize runs p on the input for at most limit steps. If the run
// reaches line n + 1, it returns the numbers of the run, with the least K
// such that B/2 > n + 1 and B/2 > x_j + s for every input x_j
// (alg:mrdp-arithmetize).
func Arithmetize(p regm.Program, limit int, input ...int) (*Arith, bool) {
	tr := regm.Trace(p, limit, input...)
	n, s := len(p), len(tr)-1
	if tr[s].L != n+1 {
		return nil, false
	}
	need := n + 1
	for _, x := range append([]int{0}, input...) {
		need = max(need, x+s)
	}
	K := 1
	for 1<<(K-1) <= need {
		K++
	}
	return FromRun(p, tr, K), true
}

// FromRun builds the numbers of prop:mrdp-register in base B = 2^K from a
// list of configurations tr, step 0 first. The list need not be a run of p:
// the tests use this to feed Check numbers that come from no run.
func FromRun(p regm.Program, tr []regm.Config, K int) *Arith {
	n, s := len(p), len(tr)-1
	B := pow(bi(2), K)
	digits := func(f func(c regm.Config) int) *big.Int {
		v := bi(0)
		for t := s; t >= 0; t-- {
			v = add(mul(v, B), bi(int64(f(tr[t]))))
		}
		return v
	}
	m := len(tr[0].R) - 1
	a := &Arith{N: n, S: s, K: K, B: B, R: make([]*big.Int, m+1), Z: make([]*big.Int, m+1),
		L: make([]*big.Int, n+2), M: make([]*big.Int, n+1), X: make([]*big.Int, n+1)}
	// region arithmetize
	a.I = digits(func(regm.Config) int { return 1 })
	for j := 0; j <= m; j++ {
		a.R[j] = digits(func(c regm.Config) int { return c.Reg(j) })
		a.Z[j] = digits(func(c regm.Config) int { return b2i(c.Reg(j) > 0) })
	}
	for i := 1; i <= n+1; i++ {
		a.L[i] = digits(func(c regm.Config) int { return b2i(c.L == i) })
	}
	for i, in := range p {
		if in.Op == regm.Dec {
			a.M[i+1] = digits(func(c regm.Config) int { return b2i(c.L == i+1 && c.Reg(in.R) > 0) })
			a.X[i+1] = sub(add(a.L[i+1], a.Z[in.R]), mul(bi(2), a.M[i+1]))
		}
	}
	// endregion arithmetize
	return a
}

// Masked reports a ≼ b: every binary digit 1 of a is a digit 1 of b.
func Masked(a, b *big.Int) bool {
	return a.Sign() >= 0 && b.Sign() >= 0 && new(big.Int).And(a, b).Cmp(a) == 0
}

// MaskedLucas reports whether C(b, a) is odd, which by Lucas's theorem is
// the same as a ≼ b.
func MaskedLucas(a, b int64) bool {
	return new(big.Int).Binomial(b, a).Bit(0) == 1
}

// Check returns the conditions (1) to (9) of prop:mrdp-register that fail
// on the numbers of a, for the program p in normal form and the input. An
// empty list means that all hold.
func (a *Arith) Check(p regm.Program, input ...int) []string {
	var bad []string
	need := func(ok bool, format string, args ...any) {
		if !ok {
			bad = append(bad, fmt.Sprintf(format, args...))
		}
	}
	n, B, I := len(p), a.B, a.I
	h := new(big.Int).Rsh(B, 1)
	h1 := sub(h, bi(1))
	Bs := pow(B, a.S)
	Bs1 := mul(Bs, B)
	need(B.Cmp(pow(bi(2), a.K)) == 0 && h.Cmp(bi(int64(n+1))) > 0, "(1) base")
	for j, x := range input {
		need(h.Cmp(bi(int64(x))) > 0, "(1) x_%d < B/2", j+1)
	}
	need(add(bi(1), mul(sub(B, bi(1)), I)).Cmp(Bs1) == 0, "(2) I")
	for j := range a.R {
		need(Masked(a.R[j], mul(h1, I)), "(3) R_%d", j)
		need(Masked(a.Z[j], I), "(4) Z_%d", j)
		top := add(a.R[j], mul(h1, I))
		need(Masked(mul(h, a.Z[j]), top) && Masked(top, add(mul(h, a.Z[j]), mul(h1, I))), "(7) Z_%d", j)
	}
	sum := bi(0)
	for i := 1; i <= n+1; i++ {
		need(Masked(a.L[i], I), "(4) L_%d", i)
		sum = add(sum, a.L[i])
	}
	need(sum.Cmp(I) == 0 && a.L[n+1].Cmp(Bs) == 0, "(5) lines")
	S := make([]*big.Int, n+2)
	for j := range S {
		S[j] = bi(0)
	}
	inc, dec := map[int]*big.Int{}, map[int]*big.Int{}
	acc := func(m map[int]*big.Int, r int, v *big.Int) {
		if m[r] == nil {
			m[r] = bi(0)
		}
		m[r] = add(m[r], v)
	}
	for i, in := range p {
		l := i + 1
		switch in.Op {
		case regm.Inc:
			S[l+1] = add(S[l+1], a.L[l])
			acc(inc, in.R, a.L[l])
		case regm.Dec:
			need(Masked(a.M[l], I) && Masked(a.X[l], I), "(4) M_%d, X_%d", l, l)
			need(add(a.L[l], a.Z[in.R]).Cmp(add(mul(bi(2), a.M[l]), a.X[l])) == 0, "(6) line %d", l)
			S[l+1] = add(S[l+1], a.M[l])
			S[in.K] = add(S[in.K], sub(a.L[l], a.M[l]))
			acc(dec, in.R, a.M[l])
		}
	}
	for j := 1; j <= n+1; j++ {
		want := add(bi(int64(b2i(j == 1))), mul(B, S[j]))
		need(a.L[j].Cmp(want) == 0, "(8) L_%d", j)
	}
	for j := range a.R {
		x := 0
		if j >= 1 && j <= len(input) {
			x = input[j-1]
		}
		acc(inc, j, bi(0))
		acc(dec, j, bi(0))
		lhs := add(a.R[j], mul(B, dec[j]))
		rhs := add(bi(int64(x)), mul(B, add(a.R[j], inc[j])))
		need(congruent(lhs, rhs, Bs1), "(9) R_%d", j)
	}
	return bad
}

// Decode reads the run back from the digits: the line of step t is the i
// with digit t of L_i equal to 1, and the registers are the digits t of the
// R_j. This is the "if" half of the proof of prop:mrdp-register.
func (a *Arith) Decode() []regm.Config {
	digit := func(v *big.Int, t int) int {
		q := new(big.Int).Quo(v, pow(a.B, t))
		return int(q.Mod(q, a.B).Int64())
	}
	var out []regm.Config
	for t := 0; t <= a.S; t++ {
		c := regm.Config{R: make([]int, len(a.R))}
		for i := 1; i <= a.N+1; i++ {
			if digit(a.L[i], t) == 1 {
				c.L = i
			}
		}
		for j := range a.R {
			c.R[j] = digit(a.R[j], t)
		}
		out = append(out, c)
	}
	return out
}

// Digits returns the digits of v in base B at the places 0, ..., s.
func (a *Arith) Digits(v *big.Int) []int {
	out := make([]int, a.S+1)
	q := new(big.Int).Set(v)
	for t := range out {
		r := new(big.Int)
		q.QuoRem(q, a.B, r)
		out[t] = int(r.Int64())
	}
	return out
}
