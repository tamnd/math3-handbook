// Package terms has the programs of F11 Chapter 1. It builds the closed normal forms of finite types made from
// 0, 1, sums, Π-types and Σ-types over a finite type, counts them, and names the elements of Fin(n) by the numbers
// 0 to n-1 as Section 1.4 does. It also has the natural numbers with addition by recursion on the second argument,
// and the integers with the three constructors zero, pos(n) and neg(n), with succ and pred by the cases of
// Section 1.4.
package terms

import (
	"fmt"
	"strings"
)

// Type is a closed finite type. A family over a type is a Go function from its normal forms to types.
type Type interface{ isType() }

// Zero is the empty type 0.
type Zero struct{}

// One is the unit type 1 with the element Star.
type One struct{}

// Sum is the type L + R.
type Sum struct{ L, R Type }

// Pi is the type Π(x : Dom) Fam(x).
type Pi struct {
	Dom Type
	Fam func(Term) Type
}

// Sigma is the type Σ(x : Dom) Fam(x).
type Sigma struct {
	Dom Type
	Fam func(Term) Type
}

func (Zero) isType()  {}
func (One) isType()   {}
func (Sum) isType()   {}
func (Pi) isType()    {}
func (Sigma) isType() {}

// Term is a closed normal form.
type Term interface{ String() string }

// Star is the element of 1.
type Star struct{}

// Inl and Inr are the two constructors of a sum.
type Inl struct{ T Term }

// Inr is the right constructor of a sum.
type Inr struct{ T Term }

// Pair is an element (A, B) of a Σ-type.
type Pair struct{ A, B Term }

// Table is a function out of a finite type, given by a case analysis: Values[i] is the value at the i-th normal
// form of the domain, in the order of NormalForms.
type Table struct{ Values []Term }

func (Star) String() string   { return "⋆" }
func (t Inl) String() string  { return "inl(" + t.T.String() + ")" }
func (t Inr) String() string  { return "inr(" + t.T.String() + ")" }
func (t Pair) String() string { return "(" + t.A.String() + ", " + t.B.String() + ")" }
func (t Table) String() string {
	parts := make([]string, len(t.Values))
	for i, v := range t.Values {
		parts[i] = v.String()
	}
	return "[" + strings.Join(parts, " | ") + "]"
}

// Fin returns Fin(n), with Fin(0) = 0 and Fin(n+1) = Fin(n) + 1.
func Fin(n int) Type {
	if n == 0 {
		return Zero{}
	}
	return Sum{Fin(n - 1), One{}}
}

// Element returns the element of Fin(n) with the name k, 0 <= k < n: inr(⋆) with n-1-k letters inl in front.
func Element(n, k int) Term {
	if k < 0 || k >= n {
		panic(fmt.Sprintf("terms: no element %d in Fin(%d)", k, n))
	}
	var t Term = Inr{Star{}}
	for j := 0; j < n-1-k; j++ {
		t = Inl{t}
	}
	return t
}

// Name returns the name of an element t of Fin(n): n-1 minus the number of letters inl in front of inr(⋆).
func Name(n int, t Term) int {
	j := 0
	for {
		switch u := t.(type) {
		case Inl:
			j++
			t = u.T
		case Inr:
			if _, ok := u.T.(Star); !ok {
				panic("terms: not an element of a type Fin(n)")
			}
			return n - 1 - j
		default:
			panic("terms: not an element of a type Fin(n)")
		}
	}
}

// NormalForms lists the closed normal forms of a type: none for 0, ⋆ for 1, the left forms and then the right forms
// for a sum, the pairs for a Σ-type, and the case tables for a Π-type.
func NormalForms(t Type) []Term {
	switch u := t.(type) {
	case Zero:
		return nil
	case One:
		return []Term{Star{}}
	case Sum:
		var out []Term
		for _, a := range NormalForms(u.L) {
			out = append(out, Inl{a})
		}
		for _, b := range NormalForms(u.R) {
			out = append(out, Inr{b})
		}
		return out
	case Sigma:
		var out []Term
		for _, a := range NormalForms(u.Dom) {
			for _, b := range NormalForms(u.Fam(a)) {
				out = append(out, Pair{a, b})
			}
		}
		return out
	case Pi:
		dom := NormalForms(u.Dom)
		out := []Term{Table{nil}}
		for _, a := range dom {
			vals := NormalForms(u.Fam(a))
			var next []Term
			for _, f := range out {
				for _, v := range vals {
					row := append(append([]Term(nil), f.(Table).Values...), v)
					next = append(next, Table{row})
				}
			}
			out = next
		}
		return out
	}
	panic("terms: unknown type")
}

// Count returns the number of closed normal forms by the rules 0, 1, a sum adds, Σ adds over the base, and Π
// multiplies over the base, without listing them.
func Count(t Type) int {
	switch u := t.(type) {
	case Zero:
		return 0
	case One:
		return 1
	case Sum:
		return Count(u.L) + Count(u.R)
	case Sigma:
		n := 0
		for _, a := range NormalForms(u.Dom) {
			n += Count(u.Fam(a))
		}
		return n
	case Pi:
		n := 1
		for _, a := range NormalForms(u.Dom) {
			n *= Count(u.Fam(a))
		}
		return n
	}
	panic("terms: unknown type")
}

// Apply evaluates a case table f of the type Π(x : dom) B(x) at a normal form x of dom.
func Apply(dom Type, f Table, x Term) Term {
	for i, a := range NormalForms(dom) {
		if a.String() == x.String() {
			return f.Values[i]
		}
	}
	panic("terms: the argument is not a normal form of the domain")
}

// Nat is a natural number, the numeral succ(...succ(0)).
type Nat uint

// Add is addition by recursion on the second argument: m + 0 = m and m + succ(n) = succ(m + n). It also returns
// the number of uses of the second line.
func Add(m, n Nat) (Nat, int) {
	if n == 0 {
		return m, 0
	}
	r, k := Add(m, n-1)
	return r + 1, k + 1
}

// Kind is the constructor of an integer.
type Kind int

// The three constructors of the integers.
const (
	KZero Kind = iota
	KPos
	KNeg
)

// Int is an integer: zero, pos(N) for N + 1, or neg(N) for -(N + 1).
type Int struct {
	K Kind
	N Nat
}

func (z Int) String() string {
	switch z.K {
	case KZero:
		return "zero"
	case KPos:
		return fmt.Sprintf("pos(%d)", z.N)
	}
	return fmt.Sprintf("neg(%d)", z.N)
}

// Value reads an integer as a Go integer.
func (z Int) Value() int {
	switch z.K {
	case KZero:
		return 0
	case KPos:
		return int(z.N) + 1
	}
	return -(int(z.N) + 1)
}

// FromInt returns the integer with the value v.
func FromInt(v int) Int {
	switch {
	case v == 0:
		return Int{KZero, 0}
	case v > 0:
		return Int{KPos, Nat(v - 1)}
	}
	return Int{KNeg, Nat(-v - 1)}
}

// Succ is the successor, by the four cases of Section 1.4.
func Succ(z Int) Int {
	switch {
	case z.K == KZero:
		return Int{KPos, 0}
	case z.K == KPos:
		return Int{KPos, z.N + 1}
	case z.N == 0:
		return Int{KZero, 0}
	}
	return Int{KNeg, z.N - 1}
}

// Pred is the predecessor, by the four cases of Section 1.4.
func Pred(z Int) Int {
	switch {
	case z.K == KZero:
		return Int{KNeg, 0}
	case z.K == KNeg:
		return Int{KNeg, z.N + 1}
	case z.N == 0:
		return Int{KZero, 0}
	}
	return Int{KPos, z.N - 1}
}
