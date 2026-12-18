// Package projective computes with projective modules, as in Chapter 3 of A6
// Modules. A finitely generated projective module is the image of an
// idempotent matrix, and the package tests whether a matrix over Z, Q or
// Z[sqrt(-5)] is idempotent and returns its trace and its rank. It also
// builds a free resolution of a module over a Euclidean domain from a
// presentation, with the Smith normal form of the package smith of A4.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package projective

import (
	"errors"
	"fmt"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A4/smith"
)

// Ring is a commutative ring whose elements have the type T. The functions
// do not change their arguments.
type Ring[T any] interface {
	Zero() T
	One() T
	Add(a, b T) T
	Mul(a, b T) T
	Equal(a, b T) bool
	String(a T) string
}

// Rat is the field Q, with the elements *big.Rat.
type Rat struct{}

func (Rat) Zero() *big.Rat             { return new(big.Rat) }
func (Rat) One() *big.Rat              { return big.NewRat(1, 1) }
func (Rat) Add(a, b *big.Rat) *big.Rat { return new(big.Rat).Add(a, b) }
func (Rat) Mul(a, b *big.Rat) *big.Rat { return new(big.Rat).Mul(a, b) }
func (Rat) Equal(a, b *big.Rat) bool   { return a.Cmp(b) == 0 }
func (Rat) String(a *big.Rat) string   { return a.RatString() }

// Z5 is the element A + B sqrt(-5) of Z[sqrt(-5)].
type Z5 struct{ A, B int64 }

// Sqrt5 is the ring Z[sqrt(-5)], with the elements Z5.
type Sqrt5 struct{}

func (Sqrt5) Zero() Z5               { return Z5{} }
func (Sqrt5) One() Z5                { return Z5{1, 0} }
func (Sqrt5) Add(a, b Z5) Z5         { return Z5{a.A + b.A, a.B + b.B} }
func (Sqrt5) Equal(a, b Z5) bool     { return a == b }
func (Sqrt5) String(a Z5) string     { return fmt.Sprintf("%d%+d√-5", a.A, a.B) }
func (Sqrt5) Mul(a, b Z5) Z5         { return Z5{a.A*b.A - 5*a.B*b.B, a.A*b.B + a.B*b.A} }
func (Sqrt5) Norm(a Z5) int64        { return a.A*a.A + 5*a.B*a.B }
func (Sqrt5) Conj(a Z5) Z5           { return Z5{a.A, -a.B} }
func (Sqrt5) Int(n int64) Z5         { return Z5{n, 0} }
func (Sqrt5) Neg(a Z5) Z5            { return Z5{-a.A, -a.B} }
func (Sqrt5) Sub(a, b Z5) Z5         { return Z5{a.A - b.A, a.B - b.B} }
func (Sqrt5) IsZero(a Z5) bool       { return a == Z5{} }
func (Sqrt5) Scale(n int64, a Z5) Z5 { return Z5{n * a.A, n * a.B} }

// MatMul returns the product a b of square or rectangular matrices.
func MatMul[T any](R Ring[T], a, b [][]T) [][]T {
	c := make([][]T, len(a))
	for i := range a {
		c[i] = make([]T, len(b[0]))
		for j := range b[0] {
			s := R.Zero()
			for t := range b {
				s = R.Add(s, R.Mul(a[i][t], b[t][j]))
			}
			c[i][j] = s
		}
	}
	return c
}

// IsIdempotent reports whether the square matrix e has e e = e.
func IsIdempotent[T any](R Ring[T], e [][]T) bool {
	ee := MatMul(R, e, e)
	for i := range e {
		for j := range e[i] {
			if !R.Equal(ee[i][j], e[i][j]) {
				return false
			}
		}
	}
	return true
}

// Trace returns the sum of the diagonal entries of e.
func Trace[T any](R Ring[T], e [][]T) T {
	s := R.Zero()
	for i := range e {
		s = R.Add(s, e[i][i])
	}
	return s
}

// RankQ returns the rank of a matrix over Q, by Gaussian elimination.
func RankQ(a [][]*big.Rat) int {
	m := make([][]*big.Rat, len(a))
	for i := range a {
		m[i] = make([]*big.Rat, len(a[i]))
		for j := range a[i] {
			m[i][j] = new(big.Rat).Set(a[i][j])
		}
	}
	rank := 0
	for col := 0; len(m) > 0 && col < len(m[0]) && rank < len(m); col++ {
		piv := -1
		for i := rank; i < len(m); i++ {
			if m[i][col].Sign() != 0 {
				piv = i
				break
			}
		}
		if piv < 0 {
			continue
		}
		m[rank], m[piv] = m[piv], m[rank]
		for i := range m {
			if i == rank || m[i][col].Sign() == 0 {
				continue
			}
			c := new(big.Rat).Quo(m[i][col], m[rank][col])
			for j := col; j < len(m[i]); j++ {
				m[i][j].Sub(m[i][j], new(big.Rat).Mul(c, m[rank][j]))
			}
		}
		rank++
	}
	return rank
}

// RealForm replaces each entry a + b sqrt(-5) of e by the 2 by 2 block
// (a, -5b; b, a), the matrix of multiplication by a + b sqrt(-5) on Q(sqrt(-5))
// in the basis 1, sqrt(-5). The rank of the result over Q is twice the rank
// of e over Q(sqrt(-5)).
func RealForm(e [][]Z5) [][]*big.Rat {
	n, k := len(e), 0
	if n > 0 {
		k = len(e[0])
	}
	r := make([][]*big.Rat, 2*n)
	for i := range r {
		r[i] = make([]*big.Rat, 2*k)
	}
	for i := 0; i < n; i++ {
		for j := 0; j < k; j++ {
			a, b := e[i][j].A, e[i][j].B
			r[2*i][2*j] = big.NewRat(a, 1)
			r[2*i][2*j+1] = big.NewRat(-5*b, 1)
			r[2*i+1][2*j] = big.NewRat(b, 1)
			r[2*i+1][2*j+1] = big.NewRat(a, 1)
		}
	}
	return r
}

// Idempotent describes an idempotent matrix: its trace and its rank.
type Idempotent[T any] struct {
	Trace T
	Rank  int
}

// ErrNotIdempotent says that a matrix is not idempotent.
var ErrNotIdempotent = errors.New("projective: the matrix is not idempotent")

// CheckQ tests an idempotent matrix over Q.
func CheckQ(e [][]*big.Rat) (Idempotent[*big.Rat], error) {
	if !IsIdempotent[*big.Rat](Rat{}, e) {
		return Idempotent[*big.Rat]{}, ErrNotIdempotent
	}
	return Idempotent[*big.Rat]{Trace(Rat{}, e), RankQ(e)}, nil
}

// CheckZ5 tests an idempotent matrix over Z[sqrt(-5)]. Its rank is the rank
// over the field Q(sqrt(-5)).
func CheckZ5(e [][]Z5) (Idempotent[Z5], error) {
	// region idempotent
	if !IsIdempotent[Z5](Sqrt5{}, e) {
		return Idempotent[Z5]{}, ErrNotIdempotent
	}
	tr := Trace[Z5](Sqrt5{}, e)
	rank := RankQ(RealForm(e)) / 2
	// endregion
	return Idempotent[Z5]{tr, rank}, nil
}

// Resolution returns a free resolution 0 -> R^r -> R^n -> M -> 0 of the
// module M = R^n / A R^k presented by the n by k matrix a over a Euclidean
// domain R. The matrix d1 of the map R^r -> R^n has independent columns
// that span the image of a. From the Smith form D = P a Q, the columns of
// a Q are a Q e_j = P^{-1} D e_j, which is zero for j > r; so the first r
// columns of a Q span the image of a, and they are independent since P^{-1} D
// has rank r on them. The kernel of d1 is 0, so the resolution stops there.
func Resolution[T any](R smith.Domain[T], a [][]T) ([][]T, error) {
	// region resolution
	s := smith.Smith(R, a)
	aq := smith.MatMul(R, a, s.Q)
	d1 := make([][]T, len(a))
	for i := range a {
		for j := range aq[i] {
			if j >= s.Rank && !R.IsZero(aq[i][j]) {
				return nil, errors.New("projective: a Q has a nonzero column after the rank")
			}
		}
		d1[i] = aq[i][:s.Rank]
	}
	// endregion
	return d1, nil
}
