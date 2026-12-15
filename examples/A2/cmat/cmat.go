// Package cmat holds small dense complex matrices for A2 Advanced Linear
// Algebra, Part III: the inner product of C^n that is linear in its second
// slot, the conjugate transpose, products, and tests for unitary and
// Hermitian matrices. The packages cqr, fourier, normal and polar use it.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package cmat

import (
	"errors"
	"math"
	"math/cmplx"
)

// Matrix is a dense matrix of complex128, stored by rows.
type Matrix [][]complex128

// ErrShape reports two matrices whose sizes do not fit the operation.
var ErrShape = errors.New("cmat: the sizes of the matrices do not fit")

// Zero returns the m by n zero matrix.
func Zero(m, n int) Matrix {
	a := make(Matrix, m)
	for i := range a {
		a[i] = make([]complex128, n)
	}
	return a
}

// Identity returns the n by n identity matrix.
func Identity(n int) Matrix {
	a := Zero(n, n)
	for i := range a {
		a[i][i] = 1
	}
	return a
}

// Cols returns the number of columns of a.
func Cols(a Matrix) int {
	if len(a) == 0 {
		return 0
	}
	return len(a[0])
}

// Inner returns <u, v> = conj(u_1) v_1 + ... + conj(u_n) v_n. It is
// conjugate linear in u and linear in v, the order of A2, Chapter 8.
func Inner(u, v []complex128) complex128 {
	// region inner
	var s complex128
	for k := range u {
		s += cmplx.Conj(u[k]) * v[k]
	}
	return s
	// endregion
}

// Norm returns the length sqrt(<v, v>) of v.
func Norm(v []complex128) float64 {
	var s float64
	for _, z := range v {
		s += real(z)*real(z) + imag(z)*imag(z)
	}
	return math.Sqrt(s)
}

// ConjTranspose returns A^*, the transpose of a with every entry conjugated.
func ConjTranspose(a Matrix) Matrix {
	// region conjtranspose
	m, n := len(a), Cols(a)
	b := Zero(n, m)
	for i := 0; i < m; i++ {
		for j := 0; j < n; j++ {
			b[j][i] = cmplx.Conj(a[i][j])
		}
	}
	return b
	// endregion
}

// Mul returns the product AB.
func Mul(a, b Matrix) (Matrix, error) {
	if Cols(a) != len(b) {
		return nil, ErrShape
	}
	c := Zero(len(a), Cols(b))
	for i := range a {
		for k, aik := range a[i] {
			if aik == 0 {
				continue
			}
			for j, bkj := range b[k] {
				c[i][j] += aik * bkj
			}
		}
	}
	return c, nil
}

// Apply returns the vector Av.
func Apply(a Matrix, v []complex128) []complex128 {
	w := make([]complex128, len(a))
	for i := range a {
		for j, aij := range a[i] {
			w[i] += aij * v[j]
		}
	}
	return w
}

// Dist returns the Frobenius norm of A - B, the square root of the sum of
// the squared moduli of the entries of A - B. It returns +Inf when the sizes
// differ.
func Dist(a, b Matrix) float64 {
	if len(a) != len(b) || Cols(a) != Cols(b) {
		return math.Inf(1)
	}
	var s float64
	for i := range a {
		for j := range a[i] {
			d := cmplx.Abs(a[i][j] - b[i][j])
			s += d * d
		}
	}
	return math.Sqrt(s)
}

// IsUnitary reports whether U^*U = I to within tol in the Frobenius norm.
func IsUnitary(u Matrix, tol float64) bool {
	if len(u) != Cols(u) {
		return false
	}
	p, _ := Mul(ConjTranspose(u), u)
	return Dist(p, Identity(len(u))) <= tol
}

// IsHermitian reports whether A^* = A to within tol in the Frobenius norm.
func IsHermitian(a Matrix, tol float64) bool {
	return Dist(ConjTranspose(a), a) <= tol
}
