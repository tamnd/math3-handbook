// Package linsys has the programs of Chapter 7 of C1: LU factorization with and without partial pivoting,
// forward and back substitution, the pivot growth factor, iterative refinement with a residual in about twice the
// working precision, Cholesky, the Thomas algorithm for tridiagonal systems, sparse matrices in compressed rows,
// and least squares by Householder QR and by the normal equations.
package linsys

import (
	"errors"
	"math"
)

// ErrSingular is returned when elimination meets a zero pivot.
var ErrSingular = errors.New("linsys: zero pivot")

// ErrNotPositive is returned when Cholesky meets a pivot that is not positive.
var ErrNotPositive = errors.New("linsys: matrix is not positive definite")

// LU holds the factors of PA = LU in one array: the multipliers of L below the diagonal (the unit diagonal of L is
// not stored) and U on and above it. Row i of PA is row P[i] of A.
type LU struct {
	A [][]float64
	P []int
}

// Copy returns a copy of a matrix.
func Copy(A [][]float64) [][]float64 {
	a := make([][]float64, len(A))
	for i := range A {
		a[i] = append([]float64(nil), A[i]...)
	}
	return a
}

// Factor computes PA = LU by Gaussian elimination, with partial pivoting if pivot is true and with P = I
// otherwise. A is not changed.
func Factor(A [][]float64, pivot bool) (*LU, error) {
	n := len(A)
	a := Copy(A)
	p := make([]int, n)
	for i := range p {
		p[i] = i
	}
	// region lu-partial
	for k := 0; k < n; k++ {
		r := k
		if pivot { // the row with the largest |a_ik| in column k
			for i := k + 1; i < n; i++ {
				if math.Abs(a[i][k]) > math.Abs(a[r][k]) {
					r = i
				}
			}
		}
		if a[r][k] == 0 {
			return nil, ErrSingular
		}
		a[k], a[r] = a[r], a[k]
		p[k], p[r] = p[r], p[k]
		for i := k + 1; i < n; i++ {
			l := a[i][k] / a[k][k] // the multiplier l_ik
			a[i][k] = l
			for j := k + 1; j < n; j++ {
				a[i][j] -= l * a[k][j]
			}
		}
	}
	// endregion
	return &LU{A: a, P: p}, nil
}

// ForwardSub solves Lx = b in place for a lower triangular L. If unit is true, the diagonal of L is taken to be 1
// and the entries on and above it are not used.
func ForwardSub(L [][]float64, b []float64, unit bool) {
	n := len(b)
	// region forward-sub
	for i := 0; i < n; i++ {
		s := b[i]
		for j := 0; j < i; j++ {
			s -= L[i][j] * b[j]
		}
		if unit {
			b[i] = s
		} else {
			b[i] = s / L[i][i]
		}
	}
	// endregion
}

// BackSub solves Ux = b in place for an upper triangular U. The entries below the diagonal are not used.
func BackSub(U [][]float64, b []float64) {
	n := len(b)
	// region back-sub
	for i := n - 1; i >= 0; i-- {
		s := b[i]
		for j := i + 1; j < n; j++ {
			s -= U[i][j] * b[j]
		}
		b[i] = s / U[i][i]
	}
	// endregion
}

// Solve returns the solution of Ax = b from the factors of PA = LU.
func (f *LU) Solve(b []float64) []float64 {
	// region solve
	x := make([]float64, len(b))
	for i := range x {
		x[i] = b[f.P[i]] // x = Pb
	}
	ForwardSub(f.A, x, true) // Ly = Pb
	BackSub(f.A, x)          // Ux = y
	return x
	// endregion
}

// L and U return the two factors as full matrices.
func (f *LU) L() [][]float64 {
	n := len(f.A)
	L := make([][]float64, n)
	for i := range L {
		L[i] = make([]float64, n)
		copy(L[i], f.A[i][:i])
		L[i][i] = 1
	}
	return L
}

// U returns the upper triangular factor.
func (f *LU) U() [][]float64 {
	n := len(f.A)
	U := make([][]float64, n)
	for i := range U {
		U[i] = make([]float64, n)
		copy(U[i][i:], f.A[i][i:])
	}
	return U
}

// Growth returns the growth factor of elimination with partial pivoting on A: the largest |a_ij| over all the
// intermediate matrices divided by the largest |a_ij| of A.
func Growth(A [][]float64) float64 {
	n := len(A)
	a := Copy(A)
	amax := 0.0
	for i := range a {
		for _, v := range a[i] {
			amax = math.Max(amax, math.Abs(v))
		}
	}
	big := amax
	for k := 0; k < n-1; k++ {
		r := k
		for i := k + 1; i < n; i++ {
			if math.Abs(a[i][k]) > math.Abs(a[r][k]) {
				r = i
			}
		}
		if a[r][k] == 0 {
			continue
		}
		a[k], a[r] = a[r], a[k]
		for i := k + 1; i < n; i++ {
			l := a[i][k] / a[k][k]
			// region growth
			for j := k + 1; j < n; j++ {
				a[i][j] -= l * a[k][j]
				big = math.Max(big, math.Abs(a[i][j])) // the largest entry so far
			}
			// endregion
		}
	}
	return big / amax
}

// Wilkinson returns the n by n matrix with 1 on the diagonal and in the last column and -1 below the diagonal,
// whose growth factor under partial pivoting is 2^(n-1).
func Wilkinson(n int) [][]float64 {
	W := make([][]float64, n)
	for i := range W {
		W[i] = make([]float64, n)
		for j := 0; j < i; j++ {
			W[i][j] = -1
		}
		W[i][i] = 1
		W[i][n-1] = 1
	}
	return W
}

// Residual2 returns b - a.x computed with error-free transformations (math.FMA for the products and Knuth's
// two-sum for the sums), so that the result is about as accurate as if it had been computed in twice the working
// precision and then rounded.
func Residual2(a, x []float64, b float64) float64 {
	s, c := b, 0.0
	for j := range a {
		p := -a[j] * x[j]
		e := math.FMA(-a[j], x[j], -p) // the exact error of the product
		t := s + p
		z := t - s
		c += (s - (t - z)) + (p - z) + e // the exact error of the sum, plus e
		s = t
	}
	return s + c
}

// Residual returns b - a.x in the working precision.
func Residual(a, x []float64, b float64) float64 {
	s := b
	for j := range a {
		s -= a[j] * x[j]
	}
	return s
}

// Refine runs steps of iterative refinement on x, with the factors f of A. If extra is true, the residual is
// computed by Residual2. It returns x after each step, starting with the given x.
func Refine(A [][]float64, f *LU, b, x []float64, steps int, extra bool) [][]float64 {
	n := len(b)
	x = append([]float64(nil), x...)
	hist := [][]float64{append([]float64(nil), x...)}
	r := make([]float64, n)
	for s := 0; s < steps; s++ {
		// region refine
		for i := 0; i < n; i++ { // r = b - Ax
			if extra {
				r[i] = Residual2(A[i], x, b[i])
			} else {
				r[i] = Residual(A[i], x, b[i])
			}
		}
		d := f.Solve(r) // solve Ad = r with the old factors
		for i := range x {
			x[i] += d[i]
		}
		// endregion
		hist = append(hist, append([]float64(nil), x...))
	}
	return hist
}

// Cholesky returns the lower triangular L with A = LL^T for a symmetric positive definite A. Only the lower
// triangle of A is used.
func Cholesky(A [][]float64) ([][]float64, error) {
	n := len(A)
	L := make([][]float64, n)
	for i := range L {
		L[i] = make([]float64, n)
	}
	// region cholesky
	for j := 0; j < n; j++ {
		s := A[j][j]
		for k := 0; k < j; k++ {
			s -= L[j][k] * L[j][k]
		}
		if s <= 0 {
			return nil, ErrNotPositive
		}
		L[j][j] = math.Sqrt(s)
		for i := j + 1; i < n; i++ {
			t := A[i][j]
			for k := 0; k < j; k++ {
				t -= L[i][k] * L[j][k]
			}
			L[i][j] = t / L[j][j]
		}
	}
	// endregion
	return L, nil
}

// Thomas solves the tridiagonal system with the subdiagonal a[1..n-1], the diagonal b[0..n-1] and the
// superdiagonal c[0..n-2], without pivoting. The values a[0] and c[n-1] are not used.
func Thomas(a, b, c, d []float64) []float64 {
	n := len(b)
	u := make([]float64, n) // the diagonal of U
	x := append([]float64(nil), d...)
	// region thomas
	u[0] = b[0]
	for i := 1; i < n; i++ {
		m := a[i] / u[i-1] // the multiplier l_i
		u[i] = b[i] - m*c[i-1]
		x[i] -= m * x[i-1] // forward substitution, Ly = d
	}
	x[n-1] /= u[n-1]
	for i := n - 2; i >= 0; i-- { // back substitution, Ux = y
		x[i] = (x[i] - c[i]*x[i+1]) / u[i]
	}
	// endregion
	return x
}

// CSR is a sparse matrix in compressed rows: the nonzero entries of row i are Val[RowPtr[i]:RowPtr[i+1]], in the
// columns Col[RowPtr[i]:RowPtr[i+1]].
type CSR struct {
	N      int
	RowPtr []int
	Col    []int
	Val    []float64
}

// NewCSR stores the nonzero entries of a square matrix in compressed rows.
func NewCSR(A [][]float64) *CSR {
	m := &CSR{N: len(A), RowPtr: []int{0}}
	for i := range A {
		for j, v := range A[i] {
			if v != 0 {
				m.Col = append(m.Col, j)
				m.Val = append(m.Val, v)
			}
		}
		m.RowPtr = append(m.RowPtr, len(m.Val))
	}
	return m
}

// MulVec returns the product of the sparse matrix with x.
func (m *CSR) MulVec(x []float64) []float64 {
	// region csr
	y := make([]float64, m.N)
	for i := 0; i < m.N; i++ {
		s := 0.0
		for k := m.RowPtr[i]; k < m.RowPtr[i+1]; k++ {
			s += m.Val[k] * x[m.Col[k]]
		}
		y[i] = s
	}
	return y
	// endregion
}

// LeastSquares returns the x that minimizes ||Ax - b||_2 for an m by n matrix A with m >= n and full rank, by
// Householder QR. A and b are not changed.
func LeastSquares(A [][]float64, b []float64) []float64 {
	m, n := len(A), len(A[0])
	a := make([][]float64, m) // the matrix [A b]
	for i := range a {
		a[i] = append(append([]float64(nil), A[i]...), b[i])
	}
	v := make([]float64, m)
	// region householder-ls
	for k := 0; k < n; k++ {
		norm := 0.0
		for i := k; i < m; i++ {
			norm = math.Hypot(norm, a[i][k])
		}
		if a[k][k] > 0 { // map column k to -sign(a_kk)||x|| e_k: no cancellation in v_k
			norm = -norm
		}
		vv := 0.0
		for i := k; i < m; i++ {
			v[i] = a[i][k]
			vv += v[i] * v[i]
		}
		vv += -2*v[k]*norm + norm*norm
		v[k] -= norm
		for j := k; j <= n; j++ { // apply I - 2vv^T/(v^Tv) to column j of [A b]
			s := 0.0
			for i := k; i < m; i++ {
				s += v[i] * a[i][j]
			}
			s *= 2 / vv
			for i := k; i < m; i++ {
				a[i][j] -= s * v[i]
			}
		}
	}
	x := make([]float64, n)
	for i := range x {
		x[i] = a[i][n] // the first n entries of Q^T b
	}
	BackSub(a[:n], x) // Rx = (Q^T b)_{1..n}
	// endregion
	return x
}

// NormalEquations returns the least squares solution from A^T A x = A^T b, solved by Cholesky.
func NormalEquations(A [][]float64, b []float64) ([]float64, error) {
	m, n := len(A), len(A[0])
	G := make([][]float64, n)
	c := make([]float64, n)
	for i := 0; i < n; i++ {
		G[i] = make([]float64, n)
		for j := 0; j < n; j++ {
			for k := 0; k < m; k++ {
				G[i][j] += A[k][i] * A[k][j]
			}
		}
		for k := 0; k < m; k++ {
			c[i] += A[k][i] * b[k]
		}
	}
	L, err := Cholesky(G)
	if err != nil {
		return nil, err
	}
	ForwardSub(L, c, false)
	U := make([][]float64, n)
	for i := range U {
		U[i] = make([]float64, n)
		for j := i; j < n; j++ {
			U[i][j] = L[j][i]
		}
	}
	BackSub(U, c)
	return c, nil
}
