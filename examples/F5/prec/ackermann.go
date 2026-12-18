package prec

import (
	"fmt"
	"strings"
)

// Ack returns A(m, n) by the three equations of def:prec-ackermann:
// A(0, n) = n + 1, A(m + 1, 0) = A(m, 1), A(m + 1, n + 1) = A(m, A(m + 1, n)).
// Its recursion is deep, so use it only for small values.
func Ack(m, n int) int {
	switch {
	case m == 0:
		return n + 1
	case n == 0:
		return Ack(m-1, 1)
	default:
		return Ack(m-1, Ack(m, n-1))
	}
}

// AckRow returns A(m, n) for m <= 3 from the closed forms n + 1, n + 2,
// 2n + 3 and 2^(n+3) - 3.
func AckRow(m, n int) int {
	switch m {
	case 0:
		return n + 1
	case 1:
		return n + 2
	case 2:
		return 2*n + 3
	case 3:
		return 1<<(n+3) - 3
	}
	panic("AckRow: m > 3")
}

// region stack
// AckStack computes A(m, n) with an explicit stack (alg:prec-ackermann).
// The stack starts as m, n. Each step pops the top two numbers m', n' and
// pushes n' + 1 when m' = 0, the pair m' - 1, 1 when n' = 0, and the triple
// m' - 1, m', n' - 1 otherwise. The run ends when one number is left. If
// show is not nil, it is called with the stack before each step and at the end.
func AckStack(m, n int, show func([]int)) (value, steps, height int) {
	s := []int{m, n}
	for len(s) > 1 {
		if show != nil {
			show(s)
		}
		height = max(height, len(s))
		a, b := s[len(s)-2], s[len(s)-1]
		s = s[:len(s)-2]
		switch {
		case a == 0:
			s = append(s, b+1)
		case b == 0:
			s = append(s, a-1, 1)
		default:
			s = append(s, a-1, a, b-1)
		}
		steps++
	}
	if show != nil {
		show(s)
	}
	return s[0], steps, height
}

// endregion stack

// AckSteps returns the number of steps of AckStack on m, n by the recursion
// T(0, n) = 1, T(m + 1, 0) = 1 + T(m, 1),
// T(m + 1, n + 1) = 1 + T(m + 1, n) + T(m, A(m + 1, n)),
// with the rows m <= 1 in closed form so that m <= 3, and A(4, 1), stay fast.
func AckSteps(m, n int) int {
	switch {
	case m == 0:
		return 1
	case m == 1:
		return 2*n + 2
	case n == 0:
		return 1 + AckSteps(m-1, 1)
	case m <= 3:
		return 1 + AckSteps(m, n-1) + AckSteps(m-1, AckRow(m, n-1))
	default:
		return 1 + AckSteps(m, n-1) + AckSteps(m-1, Ack(m, n-1))
	}
}

// StackString writes a stack bottom first, as "2 0 1".
func StackString(s []int) string {
	parts := make([]string, len(s))
	for i, v := range s {
		parts[i] = fmt.Sprint(v)
	}
	return strings.Join(parts, " ")
}
