// Package cnf computes with the ordinals below ε₀ in Cantor normal form, for F3, Chapter 5.
//
// An ordinal α > 0 below ε₀ is written in one way only as ω^β₁·c₁ + ⋯ + ω^βₖ·cₖ with β₁ > ⋯ > βₖ and natural
// numbers cᵢ > 0. Each exponent βᵢ is again below ε₀ and smaller than α, so it has a normal form too, and an
// ordinal is a finite tree. The package compares, adds and multiplies such trees, and runs Goodstein sequences,
// whose terms are hereditary base-b notations: the same trees, with the base b in place of ω.
package cnf

import (
	"math/big"
	"strings"
)

// A Term is ω^Exp · Coef, with Coef > 0.
type Term struct {
	Exp  Ord
	Coef uint64
}

// An Ord is an ordinal below ε₀: its terms in Cantor normal form, with strictly decreasing exponents. The empty
// Ord is 0. The coefficients are uint64, so the package assumes that sums and products of coefficients fit.
type Ord []Term

// Nat is the natural number n as an ordinal: ω^0 · n.
func Nat(n uint64) Ord {
	if n == 0 {
		return nil
	}
	return Ord{{Exp: nil, Coef: n}}
}

// Omega is ω = ω^1.
func Omega() Ord { return OmegaPow(Nat(1)) }

// OmegaPow is ω^a.
func OmegaPow(a Ord) Ord { return Ord{{Exp: a, Coef: 1}} }

// IsZero says whether a is 0.
func (a Ord) IsZero() bool { return len(a) == 0 }

// IsSucc says whether a is a successor ordinal: its last term is finite.
func (a Ord) IsSucc() bool { return len(a) > 0 && a[len(a)-1].Exp.IsZero() }

// IsLimit says whether a is a limit ordinal: not 0 and not a successor.
func (a Ord) IsLimit() bool { return len(a) > 0 && !a.IsSucc() }

// Valid checks that a is in normal form: coefficients are positive and exponents strictly decrease, at each level.
func (a Ord) Valid() bool {
	for i, t := range a {
		if t.Coef == 0 || !t.Exp.Valid() {
			return false
		}
		if i > 0 && Compare(a[i-1].Exp, t.Exp) <= 0 {
			return false
		}
	}
	return true
}

// Compare returns -1, 0 or +1 as a < b, a = b or a > b.
func Compare(a, b Ord) int {
	// region compare
	for i := 0; i < len(a) && i < len(b); i++ {
		if c := Compare(a[i].Exp, b[i].Exp); c != 0 {
			return c // the larger leading exponent wins
		}
		if a[i].Coef != b[i].Coef {
			if a[i].Coef < b[i].Coef {
				return -1
			}
			return +1
		}
	}
	switch {
	case len(a) < len(b):
		return -1 // a is an initial part of b
	case len(a) > len(b):
		return +1
	}
	return 0
	// endregion
}

// Add returns a + b.
func Add(a, b Ord) Ord {
	// region add
	if b.IsZero() {
		return a
	}
	e := b[0].Exp
	var s Ord
	for _, t := range a {
		switch c := Compare(t.Exp, e); {
		case c > 0:
			s = append(s, t) // a term above the head of b survives
		case c == 0:
			s = append(s, Term{Exp: e, Coef: t.Coef + b[0].Coef})
			return append(s, b[1:]...)
		default:
			return append(s, b...) // the rest of a is absorbed by b
		}
	}
	return append(s, b...)
	// endregion
}

// Mul returns a · b.
func Mul(a, b Ord) Ord {
	// region mul
	if a.IsZero() || b.IsZero() {
		return nil
	}
	var p Ord
	for _, t := range b { // a · (ω^β₁·c₁ + ⋯) = a·ω^β₁·c₁ + ⋯, by left distributivity
		if t.Exp.IsZero() {
			// a · c = ω^α₁·(a₁·c) + the rest of a, for a natural c > 0
			q := append(Ord{{Exp: a[0].Exp, Coef: a[0].Coef * t.Coef}}, a[1:]...)
			p = Add(p, q)
		} else {
			// a · ω^β = ω^(α₁ + β): the lower terms of a are absorbed
			p = Add(p, Ord{{Exp: Add(a[0].Exp, t.Exp), Coef: t.Coef}})
		}
	}
	return p
	// endregion
}

// PowNat returns a^n for a natural number n.
func PowNat(a Ord, n uint64) Ord {
	p := Nat(1)
	for i := uint64(0); i < n; i++ {
		p = Mul(p, a)
	}
	return p
}

// String writes a in normal form, as in ω^(ω+1)·2 + ω^3 + 5.
func (a Ord) String() string {
	if a.IsZero() {
		return "0"
	}
	parts := make([]string, len(a))
	for i, t := range a {
		var s string
		switch {
		case t.Exp.IsZero():
			s = big.NewInt(0).SetUint64(t.Coef).String()
		case Compare(t.Exp, Nat(1)) == 0:
			s = "ω"
		case len(t.Exp) == 1 && t.Exp[0].Exp.IsZero(), Compare(t.Exp, Omega()) == 0:
			s = "ω^" + t.Exp.String() // a natural number or ω as exponent needs no parentheses
		default:
			s = "ω^(" + t.Exp.String() + ")"
		}
		if !t.Exp.IsZero() && t.Coef > 1 {
			s += "·" + big.NewInt(0).SetUint64(t.Coef).String()
		}
		parts[i] = s
	}
	return strings.Join(parts, " + ")
}

// Hereditary writes n > 0 in hereditary base b: n = b^e₁·c₁ + ⋯ with digits 0 < cᵢ < b, and each exponent eᵢ
// written in hereditary base b again. The result is the tree of that notation, with ω in place of b, which is the
// ordinal of n in the proof of Goodstein's theorem.
func Hereditary(n *big.Int, b int64) Ord {
	base := big.NewInt(b)
	var digits []Term // from the lowest power up
	m := new(big.Int).Set(n)
	for e := int64(0); m.Sign() > 0; e++ {
		d := new(big.Int)
		m.DivMod(m, base, d)
		if d.Sign() > 0 {
			digits = append(digits, Term{Exp: Hereditary(big.NewInt(e), b), Coef: d.Uint64()})
		}
	}
	o := make(Ord, len(digits))
	for i := range digits {
		o[i] = digits[len(digits)-1-i]
	}
	return o
}

// Eval puts the number b in place of ω in a and computes the value.
func Eval(a Ord, b *big.Int) *big.Int {
	v := new(big.Int)
	for _, t := range a {
		e := Eval(t.Exp, b)
		p := new(big.Int).Exp(b, e, nil)
		v.Add(v, p.Mul(p, new(big.Int).SetUint64(t.Coef)))
	}
	return v
}

// GoodsteinStep takes the term n, written in hereditary base b, to the next term: it replaces b by b + 1
// everywhere and subtracts 1. It returns 0 for n = 0.
func GoodsteinStep(n *big.Int, b int64) *big.Int {
	// region goodstein
	if n.Sign() == 0 {
		return new(big.Int)
	}
	bumped := Eval(Hereditary(n, b), big.NewInt(b+1))
	return bumped.Sub(bumped, big.NewInt(1))
	// endregion
}

// Goodstein returns the first terms of the Goodstein sequence of n, starting in base 2: at most max terms, and
// fewer if it reaches 0. Term i is written in base i + 2.
func Goodstein(n int64, max int) []*big.Int {
	seq := []*big.Int{big.NewInt(n)}
	for b := int64(2); len(seq) < max && seq[len(seq)-1].Sign() > 0; b++ {
		seq = append(seq, GoodsteinStep(seq[len(seq)-1], b))
	}
	return seq
}
