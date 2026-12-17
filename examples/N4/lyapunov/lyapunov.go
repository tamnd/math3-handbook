// Package lyapunov finds quadratic Lyapunov functions and estimates basins of
// attraction (N4 Chapter 10). Solve finds the matrix P of the Lyapunov
// equation A^T P + P A = -Q (alg:lyap-solve), PosDef tests P for positive
// definiteness, LargestLevel finds the largest sublevel set of a quadratic
// function on which its derivative along a field is negative, and Basin
// marks the points of a grid whose solutions tend to an equilibrium
// (alg:lyap-basin).
package lyapunov

import (
	"errors"
	"math"

	"github.com/tamnd/math3-handbook/examples/N4/rk"
)

// ErrSingular reports that the Lyapunov equation has no unique solution,
// which happens when two eigenvalues of A have the sum 0.
var ErrSingular = errors.New("lyapunov: the equation has no unique solution")

// ErrShape reports matrices of the wrong size.
var ErrShape = errors.New("lyapunov: A and Q must be square of one size")

// Solve returns the matrix P with A^T P + P A = -Q. The n*n entries of P are
// the unknowns of a linear system of n*n equations, which Gaussian
// elimination with partial pivoting solves.
func Solve(A, Q [][]float64) ([][]float64, error) {
	n := len(A)
	if n == 0 || len(Q) != n {
		return nil, ErrShape
	}
	for i := 0; i < n; i++ {
		if len(A[i]) != n || len(Q[i]) != n {
			return nil, ErrShape
		}
	}
	// region lyap-solve
	m := n * n
	M := make([][]float64, m)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			// equation (i, j): sum_k A[k][i] P[k][j] + P[i][k] A[k][j] = -Q[i][j]
			row := make([]float64, m+1)
			for k := 0; k < n; k++ {
				row[k*n+j] += A[k][i]
				row[i*n+k] += A[k][j]
			}
			row[m] = -Q[i][j]
			M[i*n+j] = row
		}
	}
	// endregion
	scale := 0.0
	for _, r := range M {
		for _, v := range r[:m] {
			scale = math.Max(scale, math.Abs(v))
		}
	}
	for c := 0; c < m; c++ {
		p := c
		for r := c + 1; r < m; r++ {
			if math.Abs(M[r][c]) > math.Abs(M[p][c]) {
				p = r
			}
		}
		if math.Abs(M[p][c]) <= 1e-12*scale {
			return nil, ErrSingular
		}
		M[c], M[p] = M[p], M[c]
		for r := c + 1; r < m; r++ {
			f := M[r][c] / M[c][c]
			for k := c; k <= m; k++ {
				M[r][k] -= f * M[c][k]
			}
		}
	}
	x := make([]float64, m)
	for c := m - 1; c >= 0; c-- {
		s := M[c][m]
		for k := c + 1; k < m; k++ {
			s -= M[c][k] * x[k]
		}
		x[c] = s / M[c][c]
	}
	P := make([][]float64, n)
	for i := range P {
		P[i] = make([]float64, n)
		for j := range P[i] {
			P[i][j] = (x[i*n+j] + x[j*n+i]) / 2
		}
	}
	return P, nil
}

// PosDef reports whether the symmetric matrix P is positive definite. It
// tries the factorization P = L L^T of Cholesky, which exists with positive
// pivots exactly when P is positive definite.
func PosDef(P [][]float64) bool {
	n := len(P)
	L := make([][]float64, n)
	for i := range L {
		L[i] = make([]float64, n)
	}
	for j := 0; j < n; j++ {
		d := P[j][j]
		for k := 0; k < j; k++ {
			d -= L[j][k] * L[j][k]
		}
		if d <= 0 {
			return false
		}
		L[j][j] = math.Sqrt(d)
		for i := j + 1; i < n; i++ {
			s := P[i][j]
			for k := 0; k < j; k++ {
				s -= L[i][k] * L[j][k]
			}
			L[i][j] = s / L[j][j]
		}
	}
	return true
}

// Quad returns x^T P x.
func Quad(P [][]float64, x []float64) float64 {
	s := 0.0
	for i := range P {
		for j := range P[i] {
			s += x[i] * P[i][j] * x[j]
		}
	}
	return s
}

// LargestLevel works in the plane with the equilibrium 0 and V(x) = x^T P x
// for a positive definite 2 by 2 matrix P. On nr ellipses V = c, for c up
// to cmax, it samples nt points and evaluates the derivative
// Vdot = 2 x^T P f(x). It returns the largest c such that Vdot < 0 at every
// sample point with V <= c, or cmax if there is no failure.
func LargestLevel(f rk.Field, P [][]float64, cmax float64, nr, nt int) float64 {
	// The ellipse x^T P x = c is x = sqrt(c) L^{-T} (cos s, sin s) with P = L L^T.
	l11 := math.Sqrt(P[0][0])
	l21 := P[1][0] / l11
	l22 := math.Sqrt(P[1][1] - l21*l21)
	for k := 1; k <= nr; k++ {
		c := cmax * float64(k) / float64(nr)
		for j := 0; j < nt; j++ {
			s := 2 * math.Pi * float64(j) / float64(nt)
			u, v := math.Cos(s), math.Sin(s)
			// solve L^T x = sqrt(c) (u, v)
			y := math.Sqrt(c) * v / l22
			x := (math.Sqrt(c)*u - l21*y) / l11
			p := []float64{x, y}
			d := 2 * dot(p, mul(P, f(0, p)))
			if d >= 0 {
				return cmax * float64(k-1) / float64(nr)
			}
		}
	}
	return cmax
}

func mul(P [][]float64, x []float64) []float64 {
	y := make([]float64, len(P))
	for i := range P {
		for j := range x {
			y[i] += P[i][j] * x[j]
		}
	}
	return y
}

func dot(a, b []float64) float64 {
	s := 0.0
	for i := range a {
		s += a[i] * b[i]
	}
	return s
}

// Grid describes the points (X0 + i (X1-X0)/(NX-1), Y0 + j (Y1-Y0)/(NY-1))
// of a rectangle in the plane.
type Grid struct {
	X0, X1, Y0, Y1 float64
	NX, NY         int
}

// Basin returns, for each point of the grid, whether the solution of
// x' = f(x) from it comes within r of the equilibrium eq before the time T.
// It takes RK4 steps of size h and gives up on a solution that leaves the
// disk of radius R around eq or becomes NaN. The result is indexed [j][i],
// with j for y and i for x.
func Basin(f rk.Field, eq []float64, g Grid, T, h, r, R float64) [][]bool {
	in := make([][]bool, g.NY)
	for j := range in {
		in[j] = make([]bool, g.NX)
		for i := range in[j] {
			x := g.X0 + float64(i)*(g.X1-g.X0)/float64(g.NX-1)
			y := g.Y0 + float64(j)*(g.Y1-g.Y0)/float64(g.NY-1)
			in[j][i] = attracted(f, eq, []float64{x, y}, T, h, r, R)
		}
	}
	return in
}

func attracted(f rk.Field, eq, x []float64, T, h, r, R float64) bool {
	// region lyap-basin
	for t := 0.0; t <= T; t += h {
		d := math.Hypot(x[0]-eq[0], x[1]-eq[1])
		switch {
		case d < r:
			return true
		case !(d < R): // also true for NaN
			return false
		}
		x = rk.RK4(f, t, x, h)
	}
	return false
	// endregion
}

// Fraction returns the share of true entries of b.
func Fraction(b [][]bool) float64 {
	k, n := 0, 0
	for _, row := range b {
		for _, v := range row {
			n++
			if v {
				k++
			}
		}
	}
	return float64(k) / float64(n)
}
