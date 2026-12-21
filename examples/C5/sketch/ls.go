package sketch

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C3/mat"
	"github.com/tamnd/math3-handbook/examples/C3/qr"
	"github.com/tamnd/math3-handbook/examples/C5/cluster"
)

// Mul returns the product A B of two matrices stored by rows.
func Mul(A, B [][]float64) [][]float64 {
	C := make([][]float64, len(A))
	for i, a := range A {
		c := make([]float64, len(B[0]))
		for l, v := range a {
			if v == 0 {
				continue
			}
			for j, w := range B[l][:len(c)] {
				c[j] += v * w
			}
		}
		C[i] = c
	}
	return C
}

// Solve returns the least squares coefficients b that make ||X b - y|| smallest, by Householder QR.
func Solve(X [][]float64, y []float64) []float64 { return qr.LSQR(mat.FromRows(X), y) }

// Residual returns ||X b - y||.
func Residual(X [][]float64, b, y []float64) float64 {
	s := 0.0
	for i, x := range X {
		t := -y[i]
		for l, v := range x {
			t += v * b[l]
		}
		s += t * t
	}
	return math.Sqrt(s)
}

// Augment returns the rows of [X y], the matrix whose column space holds every residual X b - y.
func Augment(X [][]float64, y []float64) [][]float64 {
	A := make([][]float64, len(X))
	for i, x := range X {
		A[i] = append(append([]float64(nil), x...), y[i])
	}
	return A
}

// region jll-sketch-ls
// SketchRatios draws a sign matrix S with the largest size in ms as its number of rows, and for each m in ms solves
// the least squares problem on the first m rows of S X and S y. It returns ||X b_m - y|| / ||X b - y|| for each m,
// where b is the exact solution. The factor 1/sqrt(m) of S changes no solution and is left out.
func SketchRatios(r *cluster.Rng, X [][]float64, y []float64, ms []int) []float64 {
	best := Residual(X, Solve(X, y), y)
	S := Signs(r, ms[len(ms)-1], len(X))
	SA := Mul(S, Augment(X, y))
	d := len(X[0])
	out := make([]float64, len(ms))
	for c, m := range ms {
		SX, Sy := make([][]float64, m), make([]float64, m)
		for i := range m {
			SX[i], Sy[i] = SA[i][:d], SA[i][d]
		}
		out[c] = Residual(X, Solve(SX, Sy), y) / best
	}
	return out
}

// endregion

// Tall returns the simulated problem of the chapter: n rows of d independent standard normal numbers, and
// y = (sum of the row) + a standard normal noise. Each row takes its d numbers and then its noise.
func Tall(r *cluster.Rng, n, d int) ([][]float64, []float64) {
	X, y := make([][]float64, n), make([]float64, n)
	for i := range X {
		X[i] = make([]float64, d)
		s := 0.0
		for l := range X[i] {
			X[i][l] = r.Normal()
			s += X[i][l]
		}
		y[i] = s + r.Normal()
	}
	return X, y
}

// Orth returns an orthonormal basis of the columns of A as the rows of the result, by classical Gram-Schmidt run
// twice.
func Orth(A [][]float64) [][]float64 {
	Q, _ := qr.CGS2(mat.FromRows(A))
	T := Q.T()
	out := make([][]float64, T.Rows)
	for i := range out {
		out[i] = append([]float64(nil), T.Row(i)...)
	}
	return out
}

// SingularValues returns the singular values of A in decreasing order, as the square roots of the eigenvalues of
// A^T A.
func SingularValues(A [][]float64) []float64 {
	vals, _ := SymEig(Scatter(A))
	for i, v := range vals {
		vals[i] = math.Sqrt(math.Max(v, 0))
	}
	return vals
}

// region jll-randomized
// RangeErrors draws an n by lmax matrix Omega of independent standard normal numbers, row by row, for the m by n
// matrix A. For each l = 1, ..., lmax it returns ||A - Q Q^T A||_F^2, where the columns of Q are an orthonormal
// basis of the first l columns of A Omega. Gram-Schmidt treats the columns in order, so the basis for l columns is
// the first l columns of the basis for lmax, and ||A - Q Q^T A||_F^2 = ||A||_F^2 - ||Q^T A||_F^2.
func RangeErrors(r *cluster.Rng, A [][]float64, lmax int) []float64 {
	Omega := Gaussian(r, len(A[0]), lmax)
	Q := Orth(Mul(A, Omega))
	total := 0.0
	for _, a := range A {
		for _, v := range a {
			total += v * v
		}
	}
	out := make([]float64, lmax)
	for l, q := range Q {
		row := make([]float64, len(A[0]))
		for i, a := range A {
			if q[i] == 0 {
				continue
			}
			for j, v := range a {
				row[j] += q[i] * v
			}
		}
		for _, v := range row {
			total -= v * v
		}
		out[l] = math.Max(total, 0)
	}
	return out
}

// endregion
