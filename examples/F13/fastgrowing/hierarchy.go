// Package fastgrowing has the functions of Chapter 5 of F13: the fast-growing hierarchy, the hierarchy of Hardy, the
// longest controlled descending sequences, and the path of false formulas through the name of an infinite derivation.
//
// Most values are too large for any machine. Each function here has limits, and it answers ErrTooLarge when a value or a
// number of steps goes beyond them. The answer says nothing about the value except that it is above the limit. The
// codes for the ordinals below epsilon_0 are those of package ordinals.
package fastgrowing

import (
	"errors"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/F13/ordinals"
)

// Code is a code for an ordinal below epsilon_0.
type Code = ordinals.Code

// ErrTooLarge says that a value or a number of steps is above the limit of the caller.
var ErrTooLarge = errors.New("too large")

var (
	one     = big.NewInt(1)
	two     = big.NewInt(2)
	codeTwo = ordinals.Nat(2)
)

// region fast

// Fast returns F_a(n) of the fast-growing hierarchy (def:ptot-fast-growing) if this number has at most bits binary
// digits, and ErrTooLarge if it has more.
func Fast(a Code, n *big.Int, bits int) (*big.Int, error) {
	switch {
	case len(a) == 0: // F_0(n) = n + 1
		return fit(new(big.Int).Add(n, one), bits)
	case ordinals.Equal(a, ordinals.One): // F_1(n) = 2n + 1
		return fit(new(big.Int).Add(new(big.Int).Lsh(n, 1), one), bits)
	case ordinals.Equal(a, codeTwo): // F_2(n) = 2^(n+1) (n+1) - 1
		m := new(big.Int).Add(n, one)
		if !m.IsInt64() || m.Int64() >= int64(bits) {
			return nil, ErrTooLarge
		}
		return fit(m.Sub(m.Lsh(m, uint(m.Int64())), one), bits)
	case n.Sign() == 0: // F_a(0) = 1 for each a
		return big.NewInt(1), nil
	case ordinals.Equal(a, ordinals.Omega) && n.Cmp(two) <= 0: // F_ω(n) = F_{n+1}(n)
		return Fast(ordinals.At(a, int(n.Int64())), n, bits)
	case ordinals.Equal(a, ordinals.Nat(3)) && n.Cmp(two) <= 0: // n + 1 repetitions of F_2
		v, err := n, error(nil)
		for i := int64(0); i <= n.Int64() && err == nil; i++ {
			v, err = Fast(codeTwo, v, bits)
		}
		return v, err
	}
	return nil, ErrTooLarge // the value is at least F_3(3), and this has more than 2^69 binary digits
}

// fit returns v if it has at most bits binary digits.
func fit(v *big.Int, bits int) (*big.Int, error) {
	if v.BitLen() > bits {
		return nil, ErrTooLarge
	}
	return v, nil
}

// endregion

// ByDefinition returns F_a(n) by the three equations of def:ptot-fast-growing alone. It uses at most limit equations.
func ByDefinition(a Code, n, limit int) (int, error) {
	left := limit
	return byDefinition(a, n, &left)
}

func byDefinition(a Code, n int, left *int) (int, error) {
	if *left--; *left < len(a) { // each term of a needs one more equation
		return 0, ErrTooLarge
	}
	switch {
	case len(a) == 0:
		return n + 1, nil
	case ordinals.IsLimit(a):
		return byDefinition(ordinals.At(a, n), n, left)
	}
	v, err := n, error(nil)
	for i := 0; i <= n && err == nil; i++ {
		v, err = byDefinition(a[:len(a)-1], v, left)
	}
	return v, err
}

// region hardy

// A State is a pair of a code and a number. The walk of Hardy goes from one state to the next.
type State struct {
	A Code
	N int
}

// Next is one step: from b+1 to b, and the number grows by 1; or from a limit a to a[n] with the same number n.
func (s State) Next() State {
	if ordinals.IsSucc(s.A) {
		return State{s.A[:len(s.A)-1], s.N + 1}
	}
	return State{ordinals.Step(s.A, s.N), s.N}
}

// Hardy returns H_a(n) of the hierarchy of Hardy (def:ptot-hardy) and the number of steps of the walk from (a, n) to the
// code 0. It answers ErrTooLarge if there are more than limit steps.
func Hardy(a Code, n, limit int) (value, steps int, err error) {
	s := State{a, n}
	for len(s.A) > 0 {
		if steps+len(s.A) > limit { // each term needs a step
			return 0, steps, ErrTooLarge
		}
		s = s.Next()
		steps++
	}
	return s.N, steps, nil
}

// endregion

// HardyWalk returns the states of the walk from (a, n) to the code 0, or the first limit+1 of them.
func HardyWalk(a Code, n, limit int) []State {
	w := []State{{a, n}}
	for s := w[0]; len(s.A) > 0 && len(w) <= limit; {
		s = s.Next()
		w = append(w, s)
	}
	return w
}

// Ackermann returns the function A(m, n) of Ackermann and Péter (F5, def:prec-ackermann) by its equations, with a table
// for the values below limit. It answers ErrTooLarge for values from limit on.
func Ackermann(m, n, limit int) (int, error) {
	if m == 0 {
		if n+1 >= limit {
			return 0, ErrTooLarge
		}
		return n + 1, nil
	}
	v, err := Ackermann(m-1, 1, limit)
	for i := 0; i < n && err == nil; i++ {
		v, err = Ackermann(m-1, v, limit)
	}
	return v, err
}
