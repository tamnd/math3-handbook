package cond

// A2, Chapter 13: Matrix analysis. This file estimates the condition
// number kappa_1(A) = ||A||_1 ||A^{-1}||_1 of Section 13.3 without
// forming A^{-1}. It factors PA = LU once and then uses Hager's
// method, which needs a few solves with A and with its transpose.

import (
	"errors"
	"math"
)

// ErrSingular reports a matrix with a zero pivot in elimination.
var ErrSingular = errors.New("cond: the matrix is singular")

// ErrShape reports a matrix that is not square or a vector of the
// wrong length.
var ErrShape = errors.New("cond: the sizes do not fit")

// LU holds the factors of PA = LU in one array: the strict lower part
// is L (with ones on the diagonal), the upper part is U, and Perm[i] is
// the row of A that became row i.
type LU struct {
	N    int
	F    [][]float64
	Perm []int
}

// Factor computes PA = LU by elimination with partial pivoting.
func Factor(a [][]float64) (*LU, error) {
	n := len(a)
	f := make([][]float64, n)
	for i := range a {
		if len(a[i]) != n {
			return nil, ErrShape
		}
		f[i] = append([]float64(nil), a[i]...)
	}
	perm := make([]int, n)
	for i := range perm {
		perm[i] = i
	}
	for k := 0; k < n; k++ {
		p := k
		for i := k + 1; i < n; i++ {
			if math.Abs(f[i][k]) > math.Abs(f[p][k]) {
				p = i
			}
		}
		if f[p][k] == 0 {
			return nil, ErrSingular
		}
		f[k], f[p] = f[p], f[k]
		perm[k], perm[p] = perm[p], perm[k]
		for i := k + 1; i < n; i++ {
			m := f[i][k] / f[k][k]
			f[i][k] = m
			for j := k + 1; j < n; j++ {
				f[i][j] -= m * f[k][j]
			}
		}
	}
	return &LU{N: n, F: f, Perm: perm}, nil
}

// Solve returns x with Ax = b.
func (lu *LU) Solve(b []float64) ([]float64, error) {
	n := lu.N
	if len(b) != n {
		return nil, ErrShape
	}
	x := make([]float64, n)
	for i := 0; i < n; i++ {
		s := b[lu.Perm[i]]
		for j := 0; j < i; j++ {
			s -= lu.F[i][j] * x[j]
		}
		x[i] = s
	}
	for i := n - 1; i >= 0; i-- {
		s := x[i]
		for j := i + 1; j < n; j++ {
			s -= lu.F[i][j] * x[j]
		}
		x[i] = s / lu.F[i][i]
	}
	return x, nil
}

// SolveT returns x with A^T x = b. From PA = LU we get
// A^T = U^T L^T P, so we solve U^T y = b, then L^T z = y, and x = P^T z.
func (lu *LU) SolveT(b []float64) ([]float64, error) {
	n := lu.N
	if len(b) != n {
		return nil, ErrShape
	}
	y := make([]float64, n)
	for i := 0; i < n; i++ {
		s := b[i]
		for j := 0; j < i; j++ {
			s -= lu.F[j][i] * y[j]
		}
		y[i] = s / lu.F[i][i]
	}
	for i := n - 1; i >= 0; i-- {
		s := y[i]
		for j := i + 1; j < n; j++ {
			s -= lu.F[j][i] * y[j]
		}
		y[i] = s
	}
	x := make([]float64, n)
	for i := 0; i < n; i++ {
		x[lu.Perm[i]] = y[i]
	}
	return x, nil
}

// Norm1 returns ||a||_1, the largest sum of the absolute values in a
// column.
func Norm1(a [][]float64) float64 {
	best := 0.0
	for j := range a {
		s := 0.0
		for i := range a {
			s += math.Abs(a[i][j])
		}
		best = math.Max(best, s)
	}
	return best
}

// NormInf returns ||a||_inf, the largest sum of the absolute values in
// a row.
func NormInf(a [][]float64) float64 {
	best := 0.0
	for i := range a {
		s := 0.0
		for _, x := range a[i] {
			s += math.Abs(x)
		}
		best = math.Max(best, s)
	}
	return best
}

// InvNorm1 estimates ||A^{-1}||_1 by Hager's method. The estimate is a
// lower bound, and it is exact for most matrices. It returns the
// estimate and the number of solves with A or A^T.
func (lu *LU) InvNorm1() (float64, int, error) {
	n := lu.N
	// region hager
	x := make([]float64, n)
	for i := range x {
		x[i] = 1 / float64(n)
	}
	est, solves := 0.0, 0
	for iter := 0; iter < 5; iter++ {
		y, err := lu.Solve(x) // y = A^{-1} x
		if err != nil {
			return 0, solves, err
		}
		solves++
		norm := 0.0
		xi := make([]float64, n)
		for i, v := range y {
			norm += math.Abs(v)
			xi[i] = 1
			if v < 0 {
				xi[i] = -1
			}
		}
		if norm <= est { // no progress: keep the last estimate
			break
		}
		est = norm
		z, err := lu.SolveT(xi) // z = A^{-T} sign(y)
		if err != nil {
			return 0, solves, err
		}
		solves++
		j, zx := 0, 0.0
		for i := range z {
			zx += z[i] * x[i]
			if math.Abs(z[i]) > math.Abs(z[j]) {
				j = i
			}
		}
		if math.Abs(z[j]) <= zx { // x is a local maximum
			break
		}
		for i := range x {
			x[i] = 0
		}
		x[j] = 1
	}
	// endregion
	return est, solves, nil
}

// Cond1Estimate returns ||a||_1 times the estimate of ||a^{-1}||_1.
func Cond1Estimate(a [][]float64) (float64, error) {
	lu, err := Factor(a)
	if err != nil {
		return 0, err
	}
	inv, _, err := lu.InvNorm1()
	if err != nil {
		return 0, err
	}
	return Norm1(a) * inv, nil
}

// Inverse returns a^{-1}, one column at a time. It costs n solves, so
// it is for checks on small matrices only.
func Inverse(a [][]float64) ([][]float64, error) {
	lu, err := Factor(a)
	if err != nil {
		return nil, err
	}
	n := lu.N
	inv := make([][]float64, n)
	for i := range inv {
		inv[i] = make([]float64, n)
	}
	e := make([]float64, n)
	for j := 0; j < n; j++ {
		for i := range e {
			e[i] = 0
		}
		e[j] = 1
		col, err := lu.Solve(e)
		if err != nil {
			return nil, err
		}
		for i := 0; i < n; i++ {
			inv[i][j] = col[i]
		}
	}
	return inv, nil
}

// Hilbert returns the n by n Hilbert matrix with the entries
// 1/(i+j+1), i, j = 0, ..., n-1.
func Hilbert(n int) [][]float64 {
	h := make([][]float64, n)
	for i := range h {
		h[i] = make([]float64, n)
		for j := range h[i] {
			h[i][j] = 1 / float64(i+j+1)
		}
	}
	return h
}
