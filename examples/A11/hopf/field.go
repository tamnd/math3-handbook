// Package hopf computes with commutative Hopf algebras that are given by generators and relations over the field Q of
// the rational numbers or a prime field F_p. All arithmetic is exact. The package checks the Hopf axioms on the
// generators, computes the dimension of the Lie algebra from the linear terms of the relations, the Krull dimension and
// the vector space dimension from a Groebner basis, the Frobenius kernels, and for finite group schemes the grouplike
// and primitive elements, the dual Hopf algebra and the isomorphisms of Cartier duality.
package hopf

// This file serves A11, Chapter 1, "Affine group schemes and Hopf algebras".

import (
	"fmt"
	"math/big"
)

// Field is a field with elements of type E. Char returns 0 for Q and p for F_p.
type Field[E any] interface {
	Char() int64
	Zero() E
	One() E
	Int(n int64) E
	Add(a, b E) E
	Sub(a, b E) E
	Mul(a, b E) E
	Neg(a E) E
	Inv(a E) E
	IsZero(a E) bool
	Format(a E) string
}

// Fp is the prime field with P elements. Its elements are the integers 0, ..., P-1.
type Fp struct{ P int64 }

// NewFp returns the field F_p. It panics when p is not a prime or is too large for exact products in int64.
func NewFp(p int64) Fp {
	if p < 2 || p > 1<<30 {
		panic(fmt.Sprintf("hopf: %d is not a usable prime", p))
	}
	for d := int64(2); d*d <= p; d++ {
		if p%d == 0 {
			panic(fmt.Sprintf("hopf: %d is not a prime", p))
		}
	}
	return Fp{P: p}
}

func (f Fp) Char() int64           { return f.P }
func (f Fp) Zero() int64           { return 0 }
func (f Fp) One() int64            { return 1 }
func (f Fp) Add(a, b int64) int64  { return (a + b) % f.P }
func (f Fp) Sub(a, b int64) int64  { return (a - b + f.P) % f.P }
func (f Fp) Mul(a, b int64) int64  { return a * b % f.P }
func (f Fp) Neg(a int64) int64     { return (f.P - a) % f.P }
func (f Fp) IsZero(a int64) bool   { return a == 0 }
func (f Fp) Format(a int64) string { return fmt.Sprint(a) }

// Int returns the class of n modulo P.
func (f Fp) Int(n int64) int64 {
	n %= f.P
	if n < 0 {
		n += f.P
	}
	return n
}

// Inv returns the inverse a^(P-2) of a nonzero element a.
func (f Fp) Inv(a int64) int64 {
	if a == 0 {
		panic("hopf: inverse of 0")
	}
	r, b, e := int64(1), a, f.P-2
	for e > 0 {
		if e&1 == 1 {
			r = r * b % f.P
		}
		b = b * b % f.P
		e >>= 1
	}
	return r
}

// Rat is the field Q. Its elements are values of type *big.Rat, which the methods never change.
type Rat struct{}

func (Rat) Char() int64                { return 0 }
func (Rat) Zero() *big.Rat             { return new(big.Rat) }
func (Rat) One() *big.Rat              { return big.NewRat(1, 1) }
func (Rat) Int(n int64) *big.Rat       { return big.NewRat(n, 1) }
func (Rat) Add(a, b *big.Rat) *big.Rat { return new(big.Rat).Add(a, b) }
func (Rat) Sub(a, b *big.Rat) *big.Rat { return new(big.Rat).Sub(a, b) }
func (Rat) Mul(a, b *big.Rat) *big.Rat { return new(big.Rat).Mul(a, b) }
func (Rat) Neg(a *big.Rat) *big.Rat    { return new(big.Rat).Neg(a) }
func (Rat) Inv(a *big.Rat) *big.Rat    { return new(big.Rat).Inv(a) }
func (Rat) IsZero(a *big.Rat) bool     { return a.Sign() == 0 }
func (Rat) Format(a *big.Rat) string   { return a.RatString() }
