package ellcurve

import (
	"errors"
	"fmt"
	"math/big"
)

// Field is the arithmetic that the curve code needs from the field of the
// coefficients. The values of type E are never changed in place: each method
// returns a new value, so a caller may keep and share them.
type Field[E any] interface {
	// Zero and One are the neutral elements of addition and multiplication.
	Zero() E
	One() E
	// Int is the image of the integer n in the field.
	Int(n int64) E
	Add(a, b E) E
	Sub(a, b E) E
	Mul(a, b E) E
	Neg(a E) E
	// Inv is the inverse of a. It returns an error when a has no inverse:
	// ErrZeroDivision over Q, and a *NotInvertibleError over Z/nZ.
	Inv(a E) (E, error)
	Equal(a, b E) bool
	String(a E) string
}

// Finite is a field whose elements can be listed, as F_p for a small p.
type Finite[E any] interface {
	Field[E]
	// Elements lists all the elements of the field.
	Elements() []E
}

// ErrZeroDivision is returned by the inverse of zero in Q.
var ErrZeroDivision = errors.New("ellcurve: division by zero")

// ErrNotInvertible is the error that every *NotInvertibleError wraps.
var ErrNotInvertible = errors.New("ellcurve: the element is not invertible")

// NotInvertibleError says that a residue a modulo n has no inverse. Factor is
// gcd(a, n). For a prime n this happens only for a = 0, with Factor = n; for a
// composite n a Factor strictly between 1 and n splits n, which is the event
// that Lenstra's factoring method waits for.
type NotInvertibleError struct {
	Modulus, Value, Factor *big.Int
}

func (e *NotInvertibleError) Error() string {
	return fmt.Sprintf("ellcurve: %v has no inverse modulo %v (gcd %v)", e.Value, e.Modulus, e.Factor)
}

// Unwrap lets errors.Is(err, ErrNotInvertible) find the error.
func (e *NotInvertibleError) Unwrap() error { return ErrNotInvertible }

// Rationals is the field Q, with exact elements of type *big.Rat.
type Rationals struct{}

// Q is the field of rational numbers.
var Q Rationals

func (Rationals) Zero() *big.Rat             { return new(big.Rat) }
func (Rationals) One() *big.Rat              { return big.NewRat(1, 1) }
func (Rationals) Int(n int64) *big.Rat       { return big.NewRat(n, 1) }
func (Rationals) Add(a, b *big.Rat) *big.Rat { return new(big.Rat).Add(a, b) }
func (Rationals) Sub(a, b *big.Rat) *big.Rat { return new(big.Rat).Sub(a, b) }
func (Rationals) Mul(a, b *big.Rat) *big.Rat { return new(big.Rat).Mul(a, b) }
func (Rationals) Neg(a *big.Rat) *big.Rat    { return new(big.Rat).Neg(a) }
func (Rationals) Equal(a, b *big.Rat) bool   { return a.Cmp(b) == 0 }
func (Rationals) String(a *big.Rat) string   { return a.RatString() }

func (Rationals) Inv(a *big.Rat) (*big.Rat, error) {
	if a.Sign() == 0 {
		return nil, ErrZeroDivision
	}
	return new(big.Rat).Inv(a), nil
}

// Rat is the rational number num/den, a short form for big.NewRat.
func Rat(num, den int64) *big.Rat { return big.NewRat(num, den) }

// Mod is the ring Z/nZ with elements of type *big.Int in [0, n). For a prime
// n it is the field F_p. For a composite n the curve formulas still run, and
// an inverse that does not exist shows up as a *NotInvertibleError.
type Mod struct {
	N *big.Int
}

// Fp is the ring Z/pZ for a small modulus p, which is the field F_p when p is
// prime. The package does not test p for primality.
func Fp(p int64) Mod { return Mod{N: big.NewInt(p)} }

// ModBig is the ring Z/nZ for a modulus of any size.
func ModBig(n *big.Int) Mod { return Mod{N: new(big.Int).Set(n)} }

func (m Mod) reduce(a *big.Int) *big.Int { return a.Mod(a, m.N) }

func (m Mod) Zero() *big.Int       { return new(big.Int) }
func (m Mod) One() *big.Int        { return m.reduce(big.NewInt(1)) }
func (m Mod) Int(n int64) *big.Int { return m.reduce(big.NewInt(n)) }
func (m Mod) Add(a, b *big.Int) *big.Int {
	return m.reduce(new(big.Int).Add(a, b))
}
func (m Mod) Sub(a, b *big.Int) *big.Int {
	return m.reduce(new(big.Int).Sub(a, b))
}
func (m Mod) Mul(a, b *big.Int) *big.Int {
	return m.reduce(new(big.Int).Mul(a, b))
}
func (m Mod) Neg(a *big.Int) *big.Int  { return m.reduce(new(big.Int).Neg(a)) }
func (m Mod) Equal(a, b *big.Int) bool { return m.Sub(a, b).Sign() == 0 }
func (m Mod) String(a *big.Int) string { return m.reduce(new(big.Int).Set(a)).String() }

func (m Mod) Inv(a *big.Int) (*big.Int, error) {
	r := m.reduce(new(big.Int).Set(a))
	g := new(big.Int).GCD(nil, nil, r, m.N)
	if g.Cmp(big.NewInt(1)) != 0 {
		return nil, &NotInvertibleError{Modulus: new(big.Int).Set(m.N), Value: r, Factor: g}
	}
	return r.ModInverse(r, m.N), nil
}

// Elements lists 0, 1, ..., n - 1. It is meant for a small modulus.
func (m Mod) Elements() []*big.Int {
	n := m.N.Int64()
	out := make([]*big.Int, n)
	for i := range n {
		out[i] = big.NewInt(i)
	}
	return out
}
