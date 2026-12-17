package regm

import "errors"

// T is the triangular number T(d) = d(d+1)/2.
func T(d int) int { return d * (d + 1) / 2 }

// Pair is the pairing of F1 (prop:card-pairing): pi(m, n) = T(m+n) + n.
func Pair(m, n int) int { return T(m+n) + n }

// Unpair is the inverse of Pair (alg:rgm-pair). It finds the diagonal
// d = m + n with T(d) <= z < T(d+1), and then n = z - T(d) and m = d - n.
func Unpair(z int) (m, n int) {
	// region unpair
	d := 0
	for T(d+1) <= z {
		d++
	}
	n = z - T(d)
	return d - n, n
	// endregion unpair
}

// NextPair is the step of the walk through the grid in the order of the
// codes: pi(NextPair(m, n)) = pi(m, n) + 1.
func NextPair(m, n int) (int, int) {
	if m > 0 {
		return m - 1, n + 1
	}
	return n + 1, 0
}

// SeqCode is the code of a finite sequence by iterated pairing: the empty
// sequence has the code 0, and (a1, a2, ..., ak) has the code
// 1 + pi(a1, code(a2, ..., ak)). Every number is the code of exactly one
// sequence (thm:rgm-sequence-coding).
func SeqCode(a ...int) int {
	c := 0
	for i := len(a) - 1; i >= 0; i-- {
		c = 1 + Pair(a[i], c)
	}
	return c
}

// SeqDecode is the inverse of SeqCode.
func SeqDecode(z int) []int {
	var a []int
	for z > 0 {
		h, rest := Unpair(z - 1)
		a = append(a, h)
		z = rest
	}
	return a
}

// Lh is the length of the sequence with the code z.
func Lh(z int) int { return len(SeqDecode(z)) }

// Entry is the i-th entry (i = 1, 2, ...) of the sequence with the code z,
// and 0 when there is no such entry.
func Entry(z, i int) int {
	a := SeqDecode(z)
	if i < 1 || i > len(a) {
		return 0
	}
	return a[i-1]
}

// Primes returns the first n primes 2, 3, 5, ...
func Primes(n int) []int {
	var ps []int
	for x := 2; len(ps) < n; x++ {
		if IsPrime(x) {
			ps = append(ps, x)
		}
	}
	return ps
}

// IsPrime reports whether x is prime, by trial division.
func IsPrime(x int) bool {
	if x < 2 {
		return false
	}
	for d := 2; d*d <= x; d++ {
		if x%d == 0 {
			return false
		}
	}
	return true
}

// PrimeCode is the code of F2 (def:inc-godel-number): the product of
// p_i^(a_i + 1), with 1 for the empty sequence. It may overflow for long
// sequences or large entries.
func PrimeCode(a ...int) int {
	c := 1
	for i, p := range Primes(len(a)) {
		for e := 0; e <= a[i]; e++ {
			c *= p
		}
	}
	return c
}

// ErrNotCode reports a number that is not the code of a sequence.
var ErrNotCode = errors.New("regm: not a code")

// PrimeDecode is the inverse of PrimeCode, on the numbers that are codes.
func PrimeDecode(c int) ([]int, error) {
	if c < 1 {
		return nil, ErrNotCode
	}
	var a []int
	for x := 2; c > 1; x++ {
		if !IsPrime(x) {
			continue
		}
		e := 0
		for c%x == 0 {
			c /= x
			e++
		}
		if e == 0 {
			return nil, ErrNotCode
		}
		a = append(a, e-1)
	}
	return a, nil
}

// StrCode is the code of a string of letters 1, ..., b in bijective base b:
// the string c1 c2 ... ck has the code c1 b^(k-1) + ... + ck b^0, and the
// empty string has the code 0 (prop:rgm-strings).
func StrCode(b int, w []int) int {
	z := 0
	for _, c := range w {
		z = z*b + c
	}
	return z
}

// StrDecode is the inverse of StrCode: the last letter of z > 0 is
// ((z - 1) mod b) + 1, and the rest has the code (z - last)/b.
func StrDecode(b, z int) []int {
	var w []int
	for z > 0 {
		c := (z-1)%b + 1
		w = append([]int{c}, w...)
		z = (z - c) / b
	}
	return w
}

// InstrCode is the number of an instruction: halt is 0, inc(r) is 2r + 1
// and dec(r, k) is 2 pi(r, k) + 2. Every number is the number of exactly one
// instruction.
func InstrCode(in Instr) int {
	switch in.Op {
	case Inc:
		return 2*in.R + 1
	case Dec:
		return 2*Pair(in.R, in.K) + 2
	}
	return 0
}

// InstrOf is the inverse of InstrCode.
func InstrOf(c int) Instr {
	switch {
	case c == 0:
		return H()
	case c%2 == 1:
		return I((c - 1) / 2)
	}
	r, k := Unpair((c - 2) / 2)
	return D(r, k)
}

// ProgramCode is the number of a program: the code by iterated pairing of
// the numbers of its instructions. Every number e is the number of exactly
// one program, P_e = ProgramOf(e).
func ProgramCode(p Program) int {
	a := make([]int, len(p))
	for i, in := range p {
		a[i] = InstrCode(in)
	}
	return SeqCode(a...)
}

// ProgramOf is the program with the number e.
func ProgramOf(e int) Program {
	var p Program
	for _, c := range SeqDecode(e) {
		p = append(p, InstrOf(c))
	}
	return p
}
