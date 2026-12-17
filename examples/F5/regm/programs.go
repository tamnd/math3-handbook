package regm

// The programs of F5 Chapter 1, as the text prints them. The input is in
// registers 1, 2, ..., and the value is in register 0. Each program uses one
// register that it never increases, so that a dec on it always jumps.

// Add computes x + y (prop:rgm-add). Register 3 stays 0.
var Add = MustParse(`
1 dec(1, 4)
2 inc(0)
3 dec(3, 1)
4 dec(2, 7)
5 inc(0)
6 dec(3, 4)
7 halt
`)

// Mult computes x * y (prop:rgm-mult): for each unit of x it moves y into
// registers 0 and 3, and moves register 3 back into register 2.
var Mult = MustParse(`
1 dec(1, 9)
2 dec(2, 6)
3 inc(0)
4 inc(3)
5 dec(4, 2)
6 dec(3, 1)
7 inc(2)
8 dec(4, 6)
9 halt
`)

// Monus computes x - y when x >= y, and 0 otherwise.
var Monus = MustParse(`
1 dec(2, 4)
2 dec(1, 7)
3 dec(3, 1)
4 dec(1, 7)
5 inc(0)
6 dec(3, 4)
7 halt
`)

// Div computes the quotient of x by y for y > 0 and runs forever for y = 0
// (prop:rgm-div). Each round moves y from register 2 to register 3 while it
// takes one from x for each unit; a full round adds 1 to the quotient and
// moves register 3 back. When x runs out, register 3 holds the remainder.
var Div = MustParse(`
1 dec(2, 5)
2 dec(1, 9)
3 inc(3)
4 dec(4, 1)
5 inc(0)
6 dec(3, 1)
7 inc(2)
8 dec(4, 6)
9 halt
`)

// Rem computes the remainder of x divided by y for y > 0: Div, then
// register 0 is emptied and register 3 moved into it.
var Rem = MustParse(`
1 dec(2, 5)
2 dec(1, 9)
3 inc(3)
4 dec(4, 1)
5 inc(0)
6 dec(3, 1)
7 inc(2)
8 dec(4, 6)
9 dec(0, 11)
10 dec(4, 9)
11 dec(3, 14)
12 inc(0)
13 dec(4, 11)
14 halt
`)

// Loop never halts on any input: register 0 starts at 0.
var Loop = MustParse(`1 dec(0, 1)`)

// PingPong moves register 1 into register 2 and back for ever. On the input
// 1 its run comes back to its first configuration after 8 steps.
var PingPong = MustParse(`
1 dec(1, 4)
2 inc(2)
3 dec(3, 1)
4 dec(2, 1)
5 inc(1)
6 dec(3, 4)
`)

// UnpairFst walks the grid z steps from (0, 0), with m in register 0 and n
// in register 2 (thm:rgm-pairing-computable). It computes the first
// component of the inverse of the pairing.
var UnpairFst = MustParse(`
1 dec(1, 9)
2 dec(0, 5)
3 inc(2)
4 dec(3, 1)
5 inc(2)
6 dec(2, 1)
7 inc(0)
8 dec(3, 6)
9 halt
`)

// UnpairSnd is UnpairFst followed by moving register 2 into register 0.
var UnpairSnd = MustParse(`
1 dec(1, 9)
2 dec(0, 5)
3 inc(2)
4 dec(3, 1)
5 inc(2)
6 dec(2, 1)
7 inc(0)
8 dec(3, 6)
9 dec(0, 11)
10 dec(3, 9)
11 dec(2, 14)
12 inc(0)
13 dec(3, 11)
14 halt
`)

// PairMacro computes pi(m, n) = T(m + n) + n: it puts n in register 0 and
// m + n in register 3, and adds 3, then 3 - 1, ..., then 1 to register 0.
var PairMacro = MacroProgram{
	CopyL(2, 0),
	CallL(3, Add, 1, 2),
	CallL(0, Add, 0, 3),
	L(D(3, 6)),
	GotoL(3),
	L(H()),
}

// LhMacro computes the length of the sequence with the code z.
var LhMacro = MacroProgram{
	L(D(1, 5)),
	L(I(0)),
	CallL(1, UnpairSnd, 1),
	GotoL(1),
	L(H()),
}

// EntryMacro computes the i-th entry of the sequence with the code z, with
// z in register 1 and i in register 2, and 0 when there is no such entry.
var EntryMacro = MacroProgram{
	L(D(1, 8)),
	L(D(2, 8)),
	L(D(2, 7)),
	L(I(2)),
	CallL(1, UnpairSnd, 1),
	GotoL(1),
	CallL(0, UnpairFst, 1),
	L(H()),
}

// IsPrimeMacro computes the indicator of the primes: it tries the divisors
// d = 2, ..., x - 1 with Rem.
var IsPrimeMacro = MacroProgram{
	CopyL(1, 5),
	L(D(5, 14)),
	L(D(5, 14)),
	L(I(3)),
	L(I(3)),
	L(D(5, 12)),
	CallL(4, Rem, 1, 3),
	L(D(4, 14)),
	ClearL(4),
	L(I(3)),
	GotoL(6),
	L(I(0)),
	L(H()),
	L(H()),
}

// NthPrimeMacro computes p_n, the n-th prime (p_1 = 2), and 0 for n = 0.
func NthPrimeMacro() MacroProgram {
	isPrime := Expand(IsPrimeMacro)
	return MacroProgram{
		L(D(1, 6)),
		L(I(2)),
		CallL(3, isPrime, 2),
		L(D(3, 2)),
		GotoL(1),
		CopyL(2, 0),
		L(H()),
	}
}

// The programs of the exercises.

// Double computes 2x.
var Double = MustParse(`
1 dec(1, 5)
2 inc(0)
3 inc(0)
4 dec(2, 1)
5 halt
`)

// Max computes the larger of x and y: it takes one from each until one of
// them is empty, and then moves the rest of the other.
var Max = MustParse(`
1 dec(1, 5)
2 inc(0)
3 dec(2, 8)
4 dec(3, 1)
5 dec(2, 11)
6 inc(0)
7 dec(3, 5)
8 dec(1, 11)
9 inc(0)
10 dec(3, 8)
11 halt
`)

// IsEven computes the indicator of the even numbers: register 0 flips
// between 1 and 0 once for each unit of x.
var IsEven = MustParse(`
1 inc(0)
2 dec(1, 7)
3 dec(0, 5)
4 dec(2, 2)
5 inc(0)
6 dec(2, 2)
7 halt
`)

// HaltsIfEven halts exactly on the even numbers.
var HaltsIfEven = MustParse(`
1 dec(1, 4)
2 dec(1, 5)
3 dec(2, 1)
4 halt
5 dec(2, 5)
`)
