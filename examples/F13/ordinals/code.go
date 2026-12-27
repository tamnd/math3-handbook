// Package ordinals has the codes of Chapter 3 of F13 for the ordinals below epsilon_0: comparison, sums, products, powers
// of 2, the norm, the fundamental sequences and the walks down from a code. The later chapters of F13 import it.
//
// All functions with codes as arguments expect codes in normal form, the ones for which IsCode is true, and they return
// such codes. A code is never changed after it is made, so codes can share parts.
package ordinals

import (
	"cmp"
	"strconv"
	"strings"
)

// Code is a code for an ordinal below epsilon_0 (def:onot-code). It is the list of the exponents a_1, ..., a_k in the
// sum w^(a_1) + ... + w^(a_k), and each exponent is a code again. The empty list is the code 0. It is also a rooted
// tree: the subtrees at the root are the exponents.
type Code []Code

// Zero is the code 0, the empty sum.
var Zero = Code{}

// One is the code 1 = w^0.
var One = Pow(Zero)

// Omega is the code of the ordinal omega = w^1.
var Omega = Pow(One)

// Pow returns the code w^a.
func Pow(a Code) Code { return Code{a} }

// Nat returns the code of the number n, a sum of n terms w^0.
func Nat(n int) Code { return repeat(Zero, n) }

// Tower returns e_k, the tower with e_0 = w and e_(k+1) = w^(e_k).
func Tower(k int) Code {
	t := Omega
	for range k {
		t = Pow(t)
	}
	return t
}

// repeat returns the sum of n terms w^a.
func repeat(a Code, n int) Code {
	c := make(Code, n)
	for i := range c {
		c[i] = a
	}
	return c
}

// region compare

// Compare returns -1, 0 or 1 if a is smaller than b, equal to b or larger than b (alg:onot-compare).
func Compare(a, b Code) int {
	for i := 0; i < len(a) && i < len(b); i++ {
		if c := Compare(a[i], b[i]); c != 0 {
			return c // the first exponents that differ decide
		}
	}
	return cmp.Compare(len(a), len(b)) // one sum continues the other
}

// endregion

// Less tells if a is smaller than b.
func Less(a, b Code) bool { return Compare(a, b) < 0 }

// Equal tells if a and b are the same code.
func Equal(a, b Code) bool { return Compare(a, b) == 0 }

// IsCode tells if the exponents fall weakly from left to right, in the sum and in each exponent.
func IsCode(a Code) bool {
	for i, e := range a {
		if !IsCode(e) || i > 0 && Less(a[i-1], e) {
			return false
		}
	}
	return true
}

// AsNat returns the number that a finite code stands for. The second result is false if the code is not a number.
func (a Code) AsNat() (int, bool) {
	return len(a), len(a) == 0 || len(a[0]) == 0
}

// String writes a code with equal terms collected, as in w^(w^2+1)+w^2*5.
func (a Code) String() string {
	if n, ok := a.AsNat(); ok {
		return strconv.Itoa(n)
	}
	var parts []string
	for i := 0; i < len(a); {
		j := i
		for j < len(a) && Equal(a[i], a[j]) {
			j++
		}
		parts = append(parts, term(a[i], j-i))
		i = j
	}
	return strings.Join(parts, "+")
}

// term writes the sum of n terms w^e.
func term(e Code, n int) string {
	if len(e) == 0 {
		return strconv.Itoa(n)
	}
	s := "w"
	if k, ok := e.AsNat(); ok && k > 1 {
		s += "^" + strconv.Itoa(k)
	} else if !ok {
		if t := e.String(); t == "w" {
			s += "^w"
		} else {
			s += "^(" + t + ")"
		}
	}
	if n > 1 {
		s += "*" + strconv.Itoa(n)
	}
	return s
}
