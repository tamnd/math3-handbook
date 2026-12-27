package ordinals

// Boxes is a state of the game with boxes: Boxes[i] is the number of boxes of level i.
type Boxes []int

// Code returns the ordinal of a state, with one term w^i for each box of level i.
func (s Boxes) Code() Code {
	var a Code
	for i := len(s) - 1; i >= 0; i-- {
		a = join(a, repeat(Nat(i), s[i]))
	}
	return a
}

// Move takes away one box of level i and puts b new boxes of level i-1 in its place. If i is 0, nothing comes back.
func (s Boxes) Move(i, b int) Boxes {
	t := append(Boxes{}, s...)
	t[i]--
	if i > 0 {
		t[i-1] += b
	}
	return t
}

// Moves returns the number of moves that one box of the given level takes, if each move puts b boxes of the next lower
// level in the place of a box: 1 for the box and b times the number for the next lower level.
func Moves(level, b int) int {
	if level == 0 {
		return 1
	}
	return 1 + b*Moves(level-1, b)
}

// Call is a call A(M, N) of the function of Ackermann that waits on the stack.
type Call struct{ M, N int }

// Code returns the ordinal w*M + N of a call. The order of these ordinals is the order of the pairs by M first.
func (c Call) Code() Code { return Add(Mul(Omega, Nat(c.M)), Nat(c.N)) }

// StackCode returns the ordinal of a stack of the program for the function of Ackermann. The stack s_1, ..., s_k, n
// stands for the multiset of the pairs (s_1 + 1, 0), ..., (s_(k-1) + 1, 0) and (s_k, n), and its ordinal is the natural
// sum of the terms w^p for these pairs p.
func StackCode(s []int) Code {
	a, k := Code{}, len(s)-1 // k waiting numbers below the top
	for i := range k {
		c := Call{s[i] + 1, 0}
		if i == k-1 {
			c = Call{s[i], s[k]}
		}
		a = Oplus(a, Pow(c.Code()))
	}
	return a
}

// AckStep carries out one step of the program for the function of Ackermann (F5, alg:prec-ackermann).
func AckStep(s []int) []int {
	k := len(s) - 2
	m, n, t := s[k], s[k+1], append([]int{}, s[:k]...)
	switch {
	case m == 0:
		return append(t, n+1)
	case n == 0:
		return append(t, m-1, 1)
	}
	return append(t, m-1, m, n-1)
}
