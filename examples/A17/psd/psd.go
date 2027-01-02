// Package psd tests positive semidefiniteness exactly, with rational
// arithmetic, and builds the matrices and the maps of Chapter 7.
//
// A17, Chapter 7: Positive semidefinite matrices and the Loewner order. The
// matrices are real symmetric with entries in math/big.Rat. Pivots runs the
// symmetric elimination of Section 7.2: a positive pivot is eliminated, a
// zero pivot needs a zero row, and a negative pivot ends the test. IsPSD and
// IsPD read the answer from the pivots, and Loewner compares two matrices.
// SchurComplement computes C - B^T A^(-1) B, Hadamard the Schur product of
// Section 7.4, Choi the Choi matrix of Section 7.8, and Transpose and
// Reduction two maps of that section. Each region "// region <name>" ends at
// the next line "// endregion".
package psd

import (
	"errors"
	"math/big"
)

// Matrix is a dense rational matrix, stored by rows.
type Matrix [][]*big.Rat

// New returns the zero matrix with m rows and n columns.
func New(m, n int) Matrix {
	a := make(Matrix, m)
	for i := range a {
		a[i] = make([]*big.Rat, n)
		for j := range a[i] {
			a[i][j] = new(big.Rat)
		}
	}
	return a
}

// FromInts returns the matrix with the integer entries of rows.
func FromInts(rows [][]int64) Matrix {
	a := New(len(rows), len(rows[0]))
	for i, r := range rows {
		for j, x := range r {
			a[i][j].SetInt64(x)
		}
	}
	return a
}

// Identity returns the n by n identity matrix.
func Identity(n int) Matrix {
	a := New(n, n)
	for i := range a {
		a[i][i].SetInt64(1)
	}
	return a
}

// Clone returns a copy of a.
func (a Matrix) Clone() Matrix {
	b := New(len(a), len(a[0]))
	for i := range a {
		for j := range a[i] {
			b[i][j].Set(a[i][j])
		}
	}
	return b
}

// Equal reports whether a and b have the same size and entries.
func (a Matrix) Equal(b Matrix) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if len(a[i]) != len(b[i]) {
			return false
		}
		for j := range a[i] {
			if a[i][j].Cmp(b[i][j]) != 0 {
				return false
			}
		}
	}
	return true
}

// T returns the transpose of a.
func (a Matrix) T() Matrix {
	b := New(len(a[0]), len(a))
	for i := range a {
		for j := range a[i] {
			b[j][i].Set(a[i][j])
		}
	}
	return b
}

// Add returns a + b.
func Add(a, b Matrix) Matrix {
	c := New(len(a), len(a[0]))
	for i := range a {
		for j := range a[i] {
			c[i][j].Add(a[i][j], b[i][j])
		}
	}
	return c
}

// Sub returns a - b.
func Sub(a, b Matrix) Matrix {
	c := New(len(a), len(a[0]))
	for i := range a {
		for j := range a[i] {
			c[i][j].Sub(a[i][j], b[i][j])
		}
	}
	return c
}

// Scale returns t a.
func Scale(t *big.Rat, a Matrix) Matrix {
	c := New(len(a), len(a[0]))
	for i := range a {
		for j := range a[i] {
			c[i][j].Mul(t, a[i][j])
		}
	}
	return c
}

// Mul returns the product a b.
func Mul(a, b Matrix) Matrix {
	c := New(len(a), len(b[0]))
	t := new(big.Rat)
	for i := range a {
		for j := range b[0] {
			for k := range b {
				c[i][j].Add(c[i][j], t.Mul(a[i][k], b[k][j]))
			}
		}
	}
	return c
}

// Trace returns the sum of the diagonal entries of a.
func Trace(a Matrix) *big.Rat {
	s := new(big.Rat)
	for i := range a {
		s.Add(s, a[i][i])
	}
	return s
}

// region pivots

// ErrNotPSD says that a symmetric matrix is not positive semidefinite.
var ErrNotPSD = errors.New("psd: the matrix is not positive semidefinite")

// Pivots runs symmetric Gaussian elimination on the symmetric matrix a and
// returns the pivots. At the step k the pivot d is the entry (k, k) of the
// remaining matrix. If d > 0, the step subtracts multiples of the row k from
// the rows below it; the rows and the columns k+1, ... then hold the Schur
// complement of d. If d = 0, the rest of the row k must be zero, and the
// step does nothing. If d < 0, or d = 0 with a nonzero entry in its row,
// the matrix is not positive semidefinite, and Pivots returns ErrNotPSD
// together with the pivots found so far.
func Pivots(a Matrix) ([]*big.Rat, error) {
	m := a.Clone()
	n := len(m)
	piv := make([]*big.Rat, 0, n)
	f, t := new(big.Rat), new(big.Rat)
	for k := 0; k < n; k++ {
		d := new(big.Rat).Set(m[k][k])
		piv = append(piv, d)
		switch d.Sign() {
		case -1:
			return piv, ErrNotPSD
		case 0:
			for j := k + 1; j < n; j++ {
				if m[k][j].Sign() != 0 {
					return piv, ErrNotPSD
				}
			}
			continue
		}
		for i := k + 1; i < n; i++ {
			if m[i][k].Sign() == 0 {
				continue
			}
			f.Quo(m[i][k], d)
			for j := k; j < n; j++ {
				m[i][j].Sub(m[i][j], t.Mul(f, m[k][j]))
			}
		}
	}
	return piv, nil
}

// endregion

// IsPSD reports whether the symmetric matrix a is positive semidefinite.
func IsPSD(a Matrix) bool {
	_, err := Pivots(a)
	return err == nil
}

// IsPD reports whether the symmetric matrix a is positive definite: all
// its pivots are positive.
func IsPD(a Matrix) bool {
	piv, err := Pivots(a)
	if err != nil {
		return false
	}
	for _, d := range piv {
		if d.Sign() <= 0 {
			return false
		}
	}
	return true
}

// Loewner reports whether a is below b in the Loewner order, that is,
// whether b - a is positive semidefinite.
func Loewner(a, b Matrix) bool {
	return IsPSD(Sub(b, a))
}

// Det returns the determinant of the square matrix a, by Gaussian
// elimination with row exchanges.
func Det(a Matrix) *big.Rat {
	m := a.Clone()
	n := len(m)
	det := big.NewRat(1, 1)
	f, t := new(big.Rat), new(big.Rat)
	for k := 0; k < n; k++ {
		p := k
		for p < n && m[p][k].Sign() == 0 {
			p++
		}
		if p == n {
			return new(big.Rat)
		}
		if p != k {
			m[p], m[k] = m[k], m[p]
			det.Neg(det)
		}
		det.Mul(det, m[k][k])
		for i := k + 1; i < n; i++ {
			f.Quo(m[i][k], m[k][k])
			for j := k; j < n; j++ {
				m[i][j].Sub(m[i][j], t.Mul(f, m[k][j]))
			}
		}
	}
	return det
}

// Inverse returns the inverse of the square matrix a, by Gauss-Jordan
// elimination, or an error if a is singular.
func Inverse(a Matrix) (Matrix, error) {
	n := len(a)
	m := a.Clone()
	inv := Identity(n)
	f, t := new(big.Rat), new(big.Rat)
	for k := 0; k < n; k++ {
		p := k
		for p < n && m[p][k].Sign() == 0 {
			p++
		}
		if p == n {
			return nil, errors.New("psd: the matrix is singular")
		}
		m[p], m[k] = m[k], m[p]
		inv[p], inv[k] = inv[k], inv[p]
		d := new(big.Rat).Set(m[k][k])
		for j := 0; j < n; j++ {
			m[k][j].Quo(m[k][j], d)
			inv[k][j].Quo(inv[k][j], d)
		}
		for i := 0; i < n; i++ {
			if i == k || m[i][k].Sign() == 0 {
				continue
			}
			f.Set(m[i][k])
			for j := 0; j < n; j++ {
				m[i][j].Sub(m[i][j], t.Mul(f, m[k][j]))
				inv[i][j].Sub(inv[i][j], t.Mul(f, inv[k][j]))
			}
		}
	}
	return inv, nil
}

// block returns the rows r0 <= i < r1 and the columns c0 <= j < c1 of a.
func block(a Matrix, r0, r1, c0, c1 int) Matrix {
	b := New(r1-r0, c1-c0)
	for i := r0; i < r1; i++ {
		for j := c0; j < c1; j++ {
			b[i-r0][j-c0].Set(a[i][j])
		}
	}
	return b
}

// region schur

// SchurComplement returns S = C - B^T A^(-1) B for the symmetric matrix
// m = [[A, B], [B^T, C]] whose corner A has size p, or an error if A is
// singular.
func SchurComplement(m Matrix, p int) (Matrix, error) {
	n := len(m)
	A, B, C := block(m, 0, p, 0, p), block(m, 0, p, p, n), block(m, p, n, p, n)
	Ai, err := Inverse(A)
	if err != nil {
		return nil, err
	}
	return Sub(C, Mul(B.T(), Mul(Ai, B))), nil
}

// endregion

// Hadamard returns the Schur product of a and b, the matrix of the
// products of the entries.
func Hadamard(a, b Matrix) Matrix {
	c := New(len(a), len(a[0]))
	for i := range a {
		for j := range a[i] {
			c[i][j].Mul(a[i][j], b[i][j])
		}
	}
	return c
}

// Unit returns the n by n matrix E_ij with the entry 1 in the place (i, j)
// and zeros elsewhere, with indices from 0.
func Unit(n, i, j int) Matrix {
	e := New(n, n)
	e[i][j].SetInt64(1)
	return e
}

// region choi

// Map is a linear map from n by n matrices to m by m matrices.
type Map func(Matrix) Matrix

// Choi returns the Choi matrix of the map psi on n by n matrices: the
// block matrix whose block (i, j) is psi(E_ij).
func Choi(psi Map, n int) Matrix {
	var c Matrix
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			b := psi(Unit(n, i, j))
			m := len(b)
			if c == nil {
				c = New(n*m, n*m)
			}
			for k := 0; k < m; k++ {
				for l := 0; l < m; l++ {
					c[i*m+k][j*m+l].Set(b[k][l])
				}
			}
		}
	}
	return c
}

// Transpose is the map X -> X^T.
func Transpose(x Matrix) Matrix { return x.T() }

// Reduction returns the map X -> tr(X) I - c X of Exercise psdm-reduction.
func Reduction(c *big.Rat) Map {
	return func(x Matrix) Matrix {
		n := len(x)
		return Sub(Scale(Trace(x), Identity(n)), Scale(c, x))
	}
}

// endregion

// Hilbert returns the n by n Hilbert matrix with the entries 1/(i + j + 1),
// with indices from 0.
func Hilbert(n int) Matrix {
	h := New(n, n)
	for i := range h {
		for j := range h[i] {
			h[i][j].SetFrac64(1, int64(i+j+1))
		}
	}
	return h
}

// GCD returns the n by n matrix with the entries gcd(i, j), for
// 1 <= i, j <= n.
func GCD(n int) Matrix {
	g := New(n, n)
	for i := 1; i <= n; i++ {
		for j := 1; j <= n; j++ {
			a, b := i, j
			for b != 0 {
				a, b = b, a%b
			}
			g[i-1][j-1].SetInt64(int64(a))
		}
	}
	return g
}
