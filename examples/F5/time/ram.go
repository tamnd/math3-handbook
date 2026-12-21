package time

import "math/big"

// Op is the kind of an instruction of a register program with arithmetic:
// the instructions inc, dec and halt of Chapter 1, and add, sub, half and
// mul of Section 14.1.
type Op int

const (
	Inc  Op = iota // inc(i): R_i <- R_i + 1
	Dec            // dec(i, k): if R_i > 0 then R_i <- R_i - 1, else go to k
	Add            // add(i, j, k): R_i <- R_j + R_k
	Sub            // sub(i, j, k): R_i <- R_j monus R_k
	Half           // half(i, j): R_i <- floor(R_j / 2)
	Mul            // mul(i, j, k): R_i <- R_j * R_k
	Halt           // halt
)

// Instr is an instruction. For Dec, K is the place to go to when R_I = 0;
// places are numbered from 1, as in Chapter 1.
type Instr struct {
	Op      Op
	I, J, K int
}

// Cost is the cost of a run: Unit counts the instructions carried out, other
// than halt; Log adds, for each of them, 1 and the binary length of each
// register that it names, before the instruction. MaxLen is the largest
// binary length of a register during the run.
type Cost struct{ Unit, Log, MaxLen int }

// names lists the registers that an instruction names, with repetition.
func (in Instr) names() []int {
	switch in.Op {
	case Inc, Dec:
		return []int{in.I}
	case Half:
		return []int{in.I, in.J}
	case Add, Sub, Mul:
		return []int{in.I, in.J, in.K}
	}
	return nil
}

// Run runs the program p on the inputs xs in R_1, R_2, ..., for at most limit
// instructions, and returns R_0, the cost and whether the run halted. A jump
// to a place outside the program halts, as in Chapter 1.
func Run(p []Instr, limit int, xs ...*big.Int) (*big.Int, Cost, bool) {
	// region ram
	r := map[int]*big.Int{}
	get := func(i int) *big.Int {
		if r[i] == nil {
			r[i] = new(big.Int)
		}
		return r[i]
	}
	for i, x := range xs {
		get(i + 1).Set(x)
	}
	var c Cost
	for pc := 1; pc >= 1 && pc <= len(p) && p[pc-1].Op != Halt; c.Unit++ {
		if c.Unit == limit {
			return get(0), c, false
		}
		in := p[pc-1]
		c.Log++
		for _, i := range in.names() {
			c.Log += get(i).BitLen()
		}
		pc++
		switch in.Op {
		case Inc:
			get(in.I).Add(get(in.I), big.NewInt(1))
		case Dec:
			if get(in.I).Sign() > 0 {
				get(in.I).Sub(get(in.I), big.NewInt(1))
			} else {
				pc = in.K
			}
		case Add:
			get(in.I).Add(get(in.J), get(in.K))
		case Sub:
			d := new(big.Int).Sub(get(in.J), get(in.K))
			if d.Sign() < 0 {
				d.SetInt64(0)
			}
			get(in.I).Set(d)
		case Half:
			get(in.I).Rsh(get(in.J), 1)
		case Mul:
			get(in.I).Mul(get(in.J), get(in.K))
		}
		for _, x := range r {
			c.MaxLen = max(c.MaxLen, x.BitLen())
		}
	}
	// endregion ram
	return get(0), c, true
}

// Square is the program of prop:pnp-unit-cost. On the input n it sets R_2 to
// 2 and squares it n times, so that it halts with 2^(2^n) in R_0. R_3 stays
// 0, so dec(3, 3) is "go to 3".
func Square() []Instr {
	return []Instr{
		{Inc, 2, 0, 0},  // 1 inc(2)
		{Inc, 2, 0, 0},  // 2 inc(2)
		{Dec, 1, 0, 6},  // 3 dec(1, 6)
		{Mul, 2, 2, 2},  // 4 mul(2, 2, 2)
		{Dec, 3, 0, 3},  // 5 dec(3, 3)
		{Add, 0, 2, 3},  // 6 add(0, 2, 3)
		{Halt, 0, 0, 0}, // 7 halt
	}
}
