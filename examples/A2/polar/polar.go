// Package polar computes the polar decomposition T = UP of an invertible
// complex square matrix, with U unitary and P positive, by the Newton
// iteration X <- (X + X^{-*})/2 of Higham (1986). It holds the listing of A2
// Advanced Linear Algebra, Chapter 9 (Normal operators and the spectral
// theorem), Section 9.7.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package polar

import (
	"errors"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/A2/cmat"
)

var (
	// ErrNotSquare reports a matrix that is not square.
	ErrNotSquare = errors.New("polar: the matrix is not square")
	// ErrSingular reports a matrix that is not invertible.
	ErrSingular = errors.New("polar: the matrix is singular")
	// ErrNoConvergence reports that the iteration did not converge.
	ErrNoConvergence = errors.New("polar: the Newton iteration did not converge")
)

const maxSteps = 100

func frobenius(a cmat.Matrix) float64 {
	return cmat.Dist(a, cmat.Zero(len(a), cmat.Cols(a)))
}

// Inverse returns the inverse of the square matrix a, by Gauss-Jordan
// elimination with partial pivoting.
func Inverse(a cmat.Matrix) (cmat.Matrix, error) {
	n := len(a)
	if cmat.Cols(a) != n {
		return nil, ErrNotSquare
	}
	m := cmat.Zero(n, 2*n) // [a | I]
	for i := range a {
		copy(m[i], a[i])
		m[i][n+i] = 1
	}
	scale := frobenius(a)
	for j := 0; j < n; j++ {
		p := j
		for i := j + 1; i < n; i++ {
			if cmplx.Abs(m[i][j]) > cmplx.Abs(m[p][j]) {
				p = i
			}
		}
		if cmplx.Abs(m[p][j]) <= 1e-14*scale {
			return nil, ErrSingular
		}
		m[j], m[p] = m[p], m[j]
		piv := m[j][j]
		for k := range m[j] {
			m[j][k] /= piv
		}
		for i := 0; i < n; i++ {
			if i != j && m[i][j] != 0 {
				f := m[i][j]
				for k := range m[i] {
					m[i][k] -= f * m[j][k]
				}
			}
		}
	}
	inv := cmat.Zero(n, n)
	for i := range inv {
		copy(inv[i], m[i][n:])
	}
	return inv, nil
}

// Decompose returns a unitary u and a positive p with t = up, and the number
// of Newton steps. It stops when a step changes X by at most tol times the
// Frobenius norm of X.
func Decompose(t cmat.Matrix, tol float64) (u, p cmat.Matrix, steps int, err error) {
	n := len(t)
	if cmat.Cols(t) != n {
		return nil, nil, 0, ErrNotSquare
	}
	x := t
	// region newton
	for done := false; !done; {
		if steps == maxSteps {
			return nil, nil, steps, ErrNoConvergence
		}
		y, err := Inverse(x)
		if err != nil {
			return nil, nil, steps, err
		}
		yh := cmat.ConjTranspose(y) // X^{-*}
		next := cmat.Zero(n, n)
		for i := range next {
			for j := range next[i] {
				next[i][j] = (x[i][j] + yh[i][j]) / 2
			}
		}
		done = cmat.Dist(next, x) <= tol*frobenius(next)
		x = next
		steps++
	}
	// endregion
	u = x
	q, _ := cmat.Mul(cmat.ConjTranspose(u), t) // P = U^* T
	p = cmat.Zero(n, n)
	for i := range p { // make P exactly Hermitian
		for j := range p[i] {
			p[i][j] = (q[i][j] + cmplx.Conj(q[j][i])) / 2
		}
	}
	return u, p, steps, nil
}
