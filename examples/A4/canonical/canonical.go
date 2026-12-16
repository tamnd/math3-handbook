// Package canonical computes the rational canonical form and the Jordan form
// of a square matrix over Q, as in Chapter 10 of A4. The rational form comes
// from the Smith normal form of x I - A over Q[x], computed by the package
// smith of Chapter 9: the invariant factors of A are the diagonal entries of
// degree at least 1, and the form is the block diagonal matrix of their
// companion matrices. The Jordan form comes from the ranks of the powers of
// A - lambda I at the rational roots of the minimal polynomial.
package canonical

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A4/smith"
)

// Matrix is a square matrix with rational entries.
type Matrix [][]*big.Rat

// FromInts turns a matrix of int64 into a Matrix.
func FromInts(a [][]int64) Matrix {
	m := make(Matrix, len(a))
	for i, row := range a {
		m[i] = make([]*big.Rat, len(row))
		for j, v := range row {
			m[i][j] = new(big.Rat).SetInt64(v)
		}
	}
	return m
}

// Zero returns the n x n zero matrix.
func Zero(n int) Matrix {
	m := make(Matrix, n)
	for i := range m {
		m[i] = make([]*big.Rat, n)
		for j := range m[i] {
			m[i][j] = new(big.Rat)
		}
	}
	return m
}

// Equal reports whether a and b are equal.
func Equal(a, b Matrix) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		for j := range a[i] {
			if a[i][j].Cmp(b[i][j]) != 0 {
				return false
			}
		}
	}
	return true
}

// Mul returns the product a b.
func Mul(a, b Matrix) Matrix {
	n := len(a)
	m := Zero(n)
	t := new(big.Rat)
	for i := range n {
		for j := range n {
			for l := range n {
				m[i][j].Add(m[i][j], t.Mul(a[i][l], b[l][j]))
			}
		}
	}
	return m
}

// CharMatrix returns x I - a as a matrix over Q[x].
func CharMatrix(a Matrix) [][]smith.Poly {
	n := len(a)
	m := make([][]smith.Poly, n)
	for i := range m {
		m[i] = make([]smith.Poly, n)
		for j := range m[i] {
			c := new(big.Rat).Neg(a[i][j])
			if i == j {
				m[i][j] = trim(smith.Poly{c, big.NewRat(1, 1)})
			} else {
				m[i][j] = trim(smith.Poly{c})
			}
		}
	}
	return m
}

func trim(p smith.Poly) smith.Poly {
	n := len(p)
	for n > 0 && p[n-1].Sign() == 0 {
		n--
	}
	return p[:n]
}

// region rational
// InvariantFactors returns the invariant factors d_1 | d_2 | ... | d_s of a:
// the monic diagonal entries of degree at least 1 of the Smith normal form
// of x I - a over Q[x].
func InvariantFactors(a Matrix) []smith.Poly {
	var ds []smith.Poly
	for _, d := range smith.Smith[smith.Poly](smith.QX{}, CharMatrix(a)).Diagonal() {
		if d.Deg() >= 1 {
			ds = append(ds, d)
		}
	}
	return ds
}

// Companion returns the companion matrix of a monic polynomial p of degree
// d >= 1: ones below the diagonal and -a_0, ..., -a_{d-1} in the last column.
func Companion(p smith.Poly) Matrix {
	d := p.Deg()
	c := Zero(d)
	for i := 1; i < d; i++ {
		c[i][i-1].SetInt64(1)
	}
	for i := range d {
		c[i][d-1].Neg(p[i])
	}
	return c
}

// BlockDiagonal returns the block diagonal matrix with the given blocks.
func BlockDiagonal(blocks []Matrix) Matrix {
	n := 0
	for _, b := range blocks {
		n += len(b)
	}
	m := Zero(n)
	at := 0
	for _, b := range blocks {
		for i := range b {
			for j := range b {
				m[at+i][at+j].Set(b[i][j])
			}
		}
		at += len(b)
	}
	return m
}

// Rational returns the rational canonical form of a, the block diagonal
// matrix C(d_1) + ... + C(d_s) of the companion matrices of its invariant
// factors.
func Rational(a Matrix) Matrix {
	var blocks []Matrix
	for _, d := range InvariantFactors(a) {
		blocks = append(blocks, Companion(d))
	}
	return BlockDiagonal(blocks)
}

// endregion

// Similar reports whether a and b are similar over Q: whether they have the
// same size and the same invariant factors.
func Similar(a, b Matrix) bool {
	if len(a) != len(b) {
		return false
	}
	fa, fb := InvariantFactors(a), InvariantFactors(b)
	if len(fa) != len(fb) {
		return false
	}
	R := smith.QX{}
	for i := range fa {
		if !R.Equal(fa[i], fb[i]) {
			return false
		}
	}
	return true
}
