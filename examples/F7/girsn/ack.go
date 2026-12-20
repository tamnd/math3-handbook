package girsn

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F7/sysf"
)

// region girsn-ack
// Ack is the Ackermann function in System F. The step from row m to row
// m + 1 takes f to the function n ↦ f^(n+1)(1), by an iteration at Nat.
const Ack = "λm:Nat.m [Nat → Nat] (λf:Nat → Nat.λn:Nat.n [Nat] f (f 1)) succ"

// endregion

// AckSpec is the Ackermann function by its recursion: A(0, n) = n + 1,
// A(m + 1, 0) = A(m, 1) and A(m + 1, n + 1) = A(m, A(m + 1, n)).
func AckSpec(m, n int) int {
	switch {
	case m == 0:
		return n + 1
	case n == 0:
		return AckSpec(m-1, 1)
	}
	return AckSpec(m-1, AckSpec(m, n-1))
}

// AckF normalizes Ack m n, erased and in normal order. It gives the value,
// the number of steps, and whether the normal form is a numeral.
func AckF(m, n, limit int) (int, int, bool) {
	t := sysf.MustParse(fmt.Sprintf("(%s) %d %d", Ack, m, n))
	nf, steps, ok := sysf.Normalize(t, limit)
	if !ok {
		return 0, steps, false
	}
	v, ok := sysf.DecodeNat(nf)
	return v, steps, ok
}
