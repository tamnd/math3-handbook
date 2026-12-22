// Package flatness decides whether a finitely presented module over Z or Q[t]
// is flat, and finds the fibres of a monomial map over rational points, for
// Chapter 12 of volume A7.
package flatness

import (
	"fmt"
	"math/big"
	"math/bits"
	"strings"

	"github.com/tamnd/math3-handbook/examples/A4/smith"
)

// Verdict is the answer of Flat. Rank is the rank of the free part. When the
// module is not flat, Torsion is an element d, neither zero nor a unit, for
// which A/(d) is a direct summand.
type Verdict[T any] struct {
	Flat    bool
	Rank    int
	Torsion T
}

// region pid

// Flat decides whether the module with the presentation matrix a is flat.
// The rows of a are the generators and its columns the relations.
func Flat[T any](R smith.Domain[T], a [][]T) Verdict[T] {
	s := smith.Smith(R, a)
	v := Verdict[T]{Flat: true, Rank: len(a) - s.Rank}
	for _, d := range s.Diagonal() {
		if !R.IsZero(d) && !R.Equal(d, R.One()) {
			v.Flat, v.Torsion = false, d // A/(d) is a summand
			break
		}
	}
	return v
}

// endregion

// Fibre holds the equations of a fibre and its dimension over an algebraic
// closure of Q, which is -1 for the empty fibre.
type Fibre struct {
	Equations []string
	Dim       int
}

// region fibres

// FibreOf returns the fibre over the point c of the map given by the monomials
// with the exponents e[j] in m variables. It panics when a relation between the
// monomials needs a power c[j]^n with c[j] not 1 and |n| > 1000.
func FibreOf(m int, e [][]int64, c []*big.Rat) Fibre {
	f := Fibre{Equations: equations(e, c), Dim: -1}
	for z := range 1 << m { // the variables in the set z are 0, the others not
		if !zerosFit(e, c, z) {
			continue // some monomial is 0 and c[j] is not, or the other way
		}
		if rank, ok := solvable(e, c); ok {
			f.Dim = max(f.Dim, m-bits.OnesCount(uint(z))-rank)
		}
	}
	return f
}

// solvable looks at the equations with c[j] not 0, in nonzero variables. It
// returns the rank of their exponents, and whether each relation between the
// monomials also holds between the numbers c[j].
func solvable(e [][]int64, c []*big.Rat) (int, bool) {
	var rows [][]int64
	var values []*big.Rat
	for j := range e {
		if c[j].Sign() != 0 {
			rows, values = append(rows, e[j]), append(values, c[j])
		}
	}
	s := smith.Smith(smith.Int{}, smith.Ints(rows))
	for _, relation := range s.P[s.Rank:] { // these rows of P kill the exponents
		product := big.NewRat(1, 1)
		for j, n := range relation {
			product.Mul(product, power(values[j], n)) // panics if n is too large
		}
		if product.Cmp(big.NewRat(1, 1)) != 0 {
			return s.Rank, false
		}
	}
	return s.Rank, true
}

// endregion

// zerosFit reports whether, with the variables in z equal to 0 and the others
// not, the j-th monomial is 0 exactly when c[j] is 0.
func zerosFit(e [][]int64, c []*big.Rat, z int) bool {
	for j := range e {
		zero := false
		for i, n := range e[j] {
			zero = zero || n > 0 && z>>i&1 == 1
		}
		if zero != (c[j].Sign() == 0) {
			return false
		}
	}
	return true
}

// maxPower bounds the exponents of power. The entries of the matrix P of the
// Smith form can be much larger than the exponents of the monomials, even too
// large for an int64, and power multiplies that many factors.
const maxPower = 1000

// power returns q^n for q not 0. It panics when q is not 1 and |n| > maxPower.
func power(q *big.Rat, n *big.Int) *big.Rat {
	r := big.NewRat(1, 1)
	if q.Cmp(r) == 0 {
		return r
	}
	if n.CmpAbs(big.NewInt(maxPower)) > 0 {
		panic(fmt.Sprintf("flatness: the power (%s)^%v is too large, the bound for the exponent is %d", q.RatString(), n, maxPower))
	}
	if n.Sign() < 0 {
		q = new(big.Rat).Inv(q)
	}
	for range new(big.Int).Abs(n).Int64() {
		r.Mul(r, q)
	}
	return r
}

func equations(e [][]int64, c []*big.Rat) []string {
	var out []string
	for j := range e {
		var factors []string
		for i, n := range e[j] {
			switch {
			case n == 1:
				factors = append(factors, fmt.Sprintf("x%d", i+1))
			case n > 1:
				factors = append(factors, fmt.Sprintf("x%d^%d", i+1, n))
			}
		}
		if len(factors) == 0 {
			factors = []string{"1"}
		}
		out = append(out, strings.Join(factors, " ")+" = "+c[j].RatString())
	}
	return out
}
