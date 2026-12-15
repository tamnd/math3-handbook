// Package cqr runs the Gram-Schmidt process in C^m: it turns independent
// columns into orthonormal ones and gives the factorization A = QR with
// Q^*Q = I and R upper triangular. It holds the listing of A2 Advanced Linear
// Algebra, Chapter 8 (Complex inner product spaces), Section 8.2.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package cqr

import (
	"errors"

	"github.com/tamnd/math3-handbook/examples/A2/cmat"
)

// ErrDependent says that a column is, to within the tolerance, a
// combination of the columns before it.
var ErrDependent = errors.New("cqr: the columns are dependent")

// GramSchmidt returns Q with orthonormal columns and an upper triangular R
// with a positive real diagonal such that A = QR. The columns of A must be
// independent: a column whose remainder is shorter than tol times its own
// length gives ErrDependent. The coefficient r_jk is <q_j, a_k>, with the
// inner product of Chapter 8, conjugate linear in q_j. It is the modified
// form of the process: each new q_j is removed from all later columns at
// once, which keeps Q closer to orthonormal in floating point.
func GramSchmidt(a cmat.Matrix, tol float64) (q, r cmat.Matrix, err error) {
	m, n := len(a), cmat.Cols(a)
	cols := make([][]complex128, n) // the columns of A, changed in place
	for k := range cols {
		cols[k] = make([]complex128, m)
		for i := 0; i < m; i++ {
			cols[k][i] = a[i][k]
		}
	}
	r = cmat.Zero(n, n)
	qs := make([][]complex128, n)
	// region gram-schmidt
	for j := 0; j < n; j++ {
		v := cols[j] // a_j less its parts along q_0, ..., q_{j-1}
		size := cmat.Norm(v)
		if size <= tol*colNorm(a, j) {
			return nil, nil, ErrDependent
		}
		r[j][j] = complex(size, 0)
		qs[j] = make([]complex128, m)
		for i := range v {
			qs[j][i] = v[i] / complex(size, 0)
		}
		for k := j + 1; k < n; k++ { // remove the part along q_j
			c := cmat.Inner(qs[j], cols[k]) // <q_j, a_k>: q_j in the first slot
			r[j][k] = c
			for i := range cols[k] {
				cols[k][i] -= c * qs[j][i]
			}
		}
	}
	// endregion
	q = cmat.Zero(m, n)
	for k := range qs {
		for i := 0; i < m; i++ {
			q[i][k] = qs[k][i]
		}
	}
	return q, r, nil
}

func colNorm(a cmat.Matrix, j int) float64 {
	c := make([]complex128, len(a))
	for i := range a {
		c[i] = a[i][j]
	}
	return cmat.Norm(c)
}
