// Package field does linear algebra over any field: the integers modulo a
// prime p and the rational numbers. It holds the listings of A2 Advanced
// Linear Algebra, Chapter 1 (Vector spaces over a field).
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package field

import (
	"errors"
	"fmt"
	"math/big"
)

// Field is the arithmetic of a field whose elements have the type E. The
// methods return new values and do not change their arguments.
type Field[E any] interface {
	Zero() E
	One() E
	Add(a, b E) E
	Neg(a E) E
	Mul(a, b E) E
	Inv(a E) E // the inverse of a nonzero a; it panics on zero
	IsZero(a E) bool
	String(a E) string
}

// ErrNotInvertible says that a has no inverse modulo n.
var ErrNotInvertible = errors.New("field: no inverse modulo n")

// InverseMod returns the b in [0, n) with a b = 1 modulo n. It uses the
// extended Euclidean algorithm and costs O(log n) divisions. When p is a
// prime, every a that is not a multiple of p has an inverse.
func InverseMod(a, n int64) (int64, error) {
	// region inverse
	r0, r1 := n, ((a%n)+n)%n     // remainders
	s0, s1 := int64(0), int64(1) // r_i = s_i a modulo n
	for r1 != 0 {
		q := r0 / r1
		r0, r1 = r1, r0-q*r1
		s0, s1 = s1, s0-q*s1
	}
	if r0 != 1 { // r0 is gcd(a, n)
		return 0, ErrNotInvertible
	}
	return ((s0 % n) + n) % n, nil
	// endregion
}

// IsPrime says whether n is a prime, by trial division.
func IsPrime(n int64) bool {
	if n < 2 {
		return false
	}
	for d := int64(2); d*d <= n; d++ {
		if n%d == 0 {
			return false
		}
	}
	return true
}

// Fp is the field F_p of the integers modulo a prime p. Its elements are
// the int64 values 0, 1, ..., p - 1.
type Fp struct{ P int64 }

// NewFp returns F_p, or an error when p is not a prime.
func NewFp(p int64) (Fp, error) {
	if !IsPrime(p) {
		return Fp{}, fmt.Errorf("field: %d is not a prime", p)
	}
	return Fp{p}, nil
}

func (f Fp) Zero() int64           { return 0 }
func (f Fp) One() int64            { return 1 }
func (f Fp) Add(a, b int64) int64  { return (a + b) % f.P }
func (f Fp) Neg(a int64) int64     { return (f.P - a) % f.P }
func (f Fp) Mul(a, b int64) int64  { return a * b % f.P }
func (f Fp) IsZero(a int64) bool   { return a == 0 }
func (f Fp) String(a int64) string { return fmt.Sprint(a) }

// Elem reduces an integer to an element of F_p.
func (f Fp) Elem(n int64) int64 { return ((n % f.P) + f.P) % f.P }

// Inv returns the inverse of a nonzero a in F_p.
func (f Fp) Inv(a int64) int64 {
	b, err := InverseMod(a, f.P)
	if err != nil {
		panic("field: inverse of zero")
	}
	return b
}

// Q is the field of rational numbers, with exact arithmetic in big.Rat.
type Q struct{}

func (Q) Zero() *big.Rat             { return new(big.Rat) }
func (Q) One() *big.Rat              { return big.NewRat(1, 1) }
func (Q) Add(a, b *big.Rat) *big.Rat { return new(big.Rat).Add(a, b) }
func (Q) Neg(a *big.Rat) *big.Rat    { return new(big.Rat).Neg(a) }
func (Q) Mul(a, b *big.Rat) *big.Rat { return new(big.Rat).Mul(a, b) }
func (Q) IsZero(a *big.Rat) bool     { return a.Sign() == 0 }
func (Q) String(a *big.Rat) string   { return a.RatString() }
func (Q) Inv(a *big.Rat) *big.Rat {
	if a.Sign() == 0 {
		panic("field: inverse of zero")
	}
	return new(big.Rat).Inv(a)
}

// RREF returns the reduced row echelon form of the matrix a over the field
// f, and the list of its pivot columns. Its length is the rank of a. It does
// not change a. It uses only the field operations, so the same code works
// over F_p and over Q. It costs O(m n min(m, n)) field operations.
func RREF[E any](f Field[E], a [][]E) ([][]E, []int) {
	r := make([][]E, len(a))
	for i := range a {
		r[i] = append([]E(nil), a[i]...)
	}
	// region rref
	var pivots []int
	row := 0
	for col := 0; row < len(r) && col < len(r[0]); col++ {
		k := row // find a nonzero entry at or below row in this column
		for k < len(r) && f.IsZero(r[k][col]) {
			k++
		}
		if k == len(r) {
			continue // no pivot in this column
		}
		r[row], r[k] = r[k], r[row]
		inv := f.Inv(r[row][col])
		for j := range r[row] { // make the pivot 1
			r[row][j] = f.Mul(inv, r[row][j])
		}
		for i := range r { // clear the column above and below
			if i != row && !f.IsZero(r[i][col]) {
				c := f.Neg(r[i][col])
				for j := range r[i] {
					r[i][j] = f.Add(r[i][j], f.Mul(c, r[row][j]))
				}
			}
		}
		pivots = append(pivots, col)
		row++
	}
	// endregion
	return r, pivots
}

// Rank returns the rank of a over f.
func Rank[E any](f Field[E], a [][]E) int {
	_, p := RREF(f, a)
	return len(p)
}

// Format writes a matrix over f with one row on each line.
func Format[E any](f Field[E], a [][]E) string {
	s := ""
	for _, row := range a {
		for j, x := range row {
			if j > 0 {
				s += " "
			}
			s += f.String(x)
		}
		s += "\n"
	}
	return s
}
