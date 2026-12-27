// Package goodstein has the sequences of Goodstein of Chapter 6 of F13, with the codes below epsilon_0 that go with
// their terms, and the comparison with the hierarchy of Hardy.
//
// The sequences grow too fast for any machine. Each function here has limits on the size of the numbers and on the
// number of steps, and it answers ErrTooLarge when it meets one of them.
package goodstein

import (
	"errors"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/F13/ordinals"
)

// Code is a code for an ordinal below epsilon_0.
type Code = ordinals.Code

// ErrTooLarge says that a number or a number of steps is above the limit of the caller.
var ErrTooLarge = errors.New("too large")

// region ordinal

// Ordinal returns o_b(m): the hereditary form of m in base b with omega in the place of b.
func Ordinal(b int, m *big.Int) Code {
	base, left := big.NewInt(int64(b)), new(big.Int).Set(m)
	var digits []int // digits[e] is the coefficient of b^e
	for left.Sign() > 0 {
		d := new(big.Int)
		left.QuoRem(left, base, d)
		digits = append(digits, int(d.Int64()))
	}
	out := Code{}
	for e := len(digits) - 1; e >= 0; e-- {
		for range digits[e] {
			out = append(out, Ordinal(b, big.NewInt(int64(e))))
		}
	}
	return out
}

// Value returns the number that the code a gives with b in the place of omega, if it has at most bits binary digits.
func Value(b int, a Code, bits int) (*big.Int, error) {
	sum := new(big.Int)
	for _, e := range a {
		x, err := Value(b, e, 31)
		if err != nil || int(x.Int64())*(big.NewInt(int64(b)).BitLen()-1) > bits {
			return nil, ErrTooLarge
		}
		sum.Add(sum, new(big.Int).Exp(big.NewInt(int64(b)), x, nil))
		if sum.BitLen() > bits {
			return nil, ErrTooLarge
		}
	}
	return sum, nil
}

// endregion

// Coefficient returns the largest coefficient that occurs in the code a or in one of its exponents, at any depth.
func Coefficient(a Code) int {
	most := 0
	for i := 0; i < len(a); {
		n := 1
		for i+n < len(a) && ordinals.Equal(a[i], a[i+n]) {
			n++
		}
		most = max(most, n, Coefficient(a[i]))
		i += n
	}
	return most
}

// Term is one term of a sequence: the number, the base in which it is written, and its code.
type Term struct {
	Base  int
	Value *big.Int
	Code  Code
}

// region sequence

// Sequence returns the terms of the sequence that starts with m in base b. It stops after the term 0. If more than
// steps steps are needed, or a number has more than bits binary digits, it returns the terms so far and ErrTooLarge.
func Sequence(b int, m *big.Int, steps, bits int) ([]Term, error) {
	out := []Term{{b, m, Ordinal(b, m)}}
	for i := 0; ; i++ {
		t := out[i]
		if t.Value.Sign() == 0 {
			return out, nil
		}
		if i == steps {
			return out, ErrTooLarge
		}
		v, err := Value(t.Base+1, t.Code, bits) // the base b becomes b + 1
		if err != nil {
			return out, err
		}
		v.Sub(v, big.NewInt(1))
		out = append(out, Term{t.Base + 1, v, Ordinal(t.Base+1, v)})
	}
}

// endregion

// Next returns the code of the next term from the code of a term in base b, without the numbers: the walk from a makes
// limit steps with the number b, and then one successor step.
func Next(b int, a Code) Code {
	for ordinals.IsLimit(a) {
		a = ordinals.At(a, b)
	}
	return ordinals.Step(a, b)
}
