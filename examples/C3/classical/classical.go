// Package classical has the programs of Chapter 9 of C3: successive over-relaxation in the natural and the red-black
// order, symmetric SOR, Richardson iteration, the Chebyshev semi-iterative method and line Jacobi, all for a matrix in
// compressed sparse row form, together with the measurements of the chapter on the 5-point matrix of the m by m grid.
//
// The figure programs in figs/C3/_cit.py follow the same rules, so that the counts of steps agree.
package classical

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C3/sparse"
)

// Norm is the Euclidean norm of a vector.
func Norm(x []float64) float64 {
	s := 0.0
	for _, v := range x {
		s += v * v
	}
	return math.Sqrt(s)
}

// Residual returns r = b - Ax.
func Residual(A *sparse.CSR, b, x []float64) []float64 {
	r := A.MatVec(x)
	for i := range r {
		r[i] = b[i] - r[i]
	}
	return r
}

// Natural is the order 0, 1, ..., n - 1.
func Natural(n int) []int {
	o := make([]int, n)
	for i := range o {
		o[i] = i
	}
	return o
}

// RedBlack is the red-black order of the m by m grid, numbered row by row: first the points (i, j) with i + j even,
// then those with i + j odd, each set in the natural order.
func RedBlack(m int) []int {
	var red, black []int
	for v := 0; v < m*m; v++ {
		if (v/m+v%m)%2 == 0 {
			red = append(red, v)
		} else {
			black = append(black, v)
		}
	}
	return append(red, black...)
}

// SOR does one sweep of successive over-relaxation in place, visiting the unknowns in the given order.
// With omega = 1 it is a sweep of Gauss-Seidel.
func SOR(A *sparse.CSR, b, x []float64, omega float64, order []int) {
	// region sor
	for _, i := range order {
		s, d := b[i], 0.0
		for p := A.RowPtr[i]; p < A.RowPtr[i+1]; p++ {
			if j := A.Col[p]; j == i {
				d = A.Val[p]
			} else {
				s -= A.Val[p] * x[j]
			}
		}
		x[i] += omega * (s/d - x[i])
	}
	// endregion
}

// SSOR does one step of symmetric SOR in place: a forward sweep and then a backward sweep.
func SSOR(A *sparse.CSR, b, x []float64, omega float64) {
	// region ssor
	n := A.N
	fwd, bwd := make([]int, n), make([]int, n)
	for i := 0; i < n; i++ {
		fwd[i], bwd[i] = i, n-1-i
	}
	SOR(A, b, x, omega, fwd)
	SOR(A, b, x, omega, bwd)
	// endregion
}

// Jacobi does one step of Jacobi iteration in place.
func Jacobi(A *sparse.CSR, b, x []float64) {
	r := Residual(A, b, x)
	for i := 0; i < A.N; i++ {
		for p := A.RowPtr[i]; p < A.RowPtr[i+1]; p++ {
			if A.Col[p] == i {
				x[i] += r[i] / A.Val[p]
			}
		}
	}
}

// Richardson does one step x <- x + alpha (b - Ax) in place.
func Richardson(A *sparse.CSR, b, x []float64, alpha float64) {
	// region richardson
	r := Residual(A, b, x)
	for i := range x {
		x[i] += alpha * r[i]
	}
	// endregion
}

// Chebyshev runs the Chebyshev semi-iterative method for Ax = b from x0 = 0, for a matrix whose eigenvalues (or
// those of M^-1 A, when prec applies M^-1 to a vector) lie in [lo, hi] with 0 < lo < hi. It stops when the
// relative residual is at most tol or after maxit steps, and returns x, the number of steps and the relative
// residuals. A nil prec means M = I.
func Chebyshev(A *sparse.CSR, b []float64, lo, hi, tol float64, maxit int,
	prec func([]float64) []float64) ([]float64, int, []float64) {
	if prec == nil {
		prec = func(r []float64) []float64 { return r }
	}
	n := A.N
	nb := Norm(b)
	hist := []float64{1}
	// region chebyshev
	gamma := 2 / (lo + hi)
	sigma := (hi + lo) / (hi - lo)
	old, x := make([]float64, n), make([]float64, n)
	omega := 1.0
	for k := 1; k <= maxit; k++ {
		r := Residual(A, b, x)
		if k > 1 {
			hist = append(hist, Norm(r)/nb)
			if hist[len(hist)-1] <= tol {
				return x, k - 1, hist
			}
		}
		z := prec(r)
		switch k {
		case 1:
			omega = 1
		case 2:
			omega = 1 / (1 - 1/(2*sigma*sigma))
		default:
			omega = 1 / (1 - omega/(4*sigma*sigma))
		}
		for i := range x {
			next := omega*(x[i]+gamma*z[i]-old[i]) + old[i]
			old[i], x[i] = x[i], next
		}
	}
	// endregion
	return x, maxit, hist
}

// LineJacobi does one step of line Jacobi on the 5-point matrix of the m by m grid in place: the unknowns of each
// grid row are found together from the tridiagonal system tridiag(-1, 4, -1), with the values of the rows above
// and below taken from the old x.
func LineJacobi(m int, b, x []float64) {
	old := append([]float64(nil), x...)
	c, d := make([]float64, m), make([]float64, m)
	// region line-jacobi
	for i := 0; i < m; i++ {
		for j := 0; j < m; j++ {
			v := i*m + j
			d[j] = b[v]
			if i > 0 {
				d[j] += old[v-m]
			}
			if i < m-1 {
				d[j] += old[v+m]
			}
		}
		// Thomas algorithm for tridiag(-1, 4, -1) y = d.
		c[0], d[0] = -0.25, d[0]/4
		for j := 1; j < m; j++ {
			p := 4 + c[j-1]
			c[j], d[j] = -1/p, (d[j]+d[j-1])/p
		}
		x[i*m+m-1] = d[m-1]
		for j := m - 2; j >= 0; j-- {
			x[i*m+j] = d[j] - c[j]*x[i*m+j+1]
		}
	}
	// endregion
}

// Run applies a step from x0 = 0 until the relative residual is at most tol, or maxit steps. It returns x, the
// number of steps and the relative residuals, starting with 1 at step 0.
func Run(A *sparse.CSR, b []float64, step func(x []float64), tol float64, maxit int) ([]float64, int, []float64) {
	x := make([]float64, A.N)
	nb := Norm(b)
	hist := []float64{1}
	for k := 1; k <= maxit; k++ {
		step(x)
		hist = append(hist, Norm(Residual(A, b, x))/nb)
		if hist[k] <= tol {
			return x, k, hist
		}
	}
	return x, maxit, hist
}

// OptimalOmega is 2/(1 + sqrt(1 - rho^2)), the best SOR parameter for a consistently ordered matrix whose Jacobi
// matrix has real eigenvalues and the spectral radius rho < 1.
func OptimalOmega(rho float64) float64 { return 2 / (1 + math.Sqrt(1-rho*rho)) }

// Rate measures the asymptotic rate of a linear iteration for Ax = 0: it starts from the vector of ones, does
// k0 steps and returns (|e_{k0+k}| / |e_{k0}|)^(1/k).
func Rate(n int, step func(x []float64), k0, k int) float64 {
	x := make([]float64, n)
	for i := range x {
		x[i] = 1
	}
	for s := 0; s < k0; s++ {
		step(x)
	}
	e0 := Norm(x)
	for s := 0; s < k; s++ {
		step(x)
	}
	return math.Pow(Norm(x)/e0, 1/float64(k))
}

// Ones is the vector of n ones.
func Ones(n int) []float64 {
	x := make([]float64, n)
	for i := range x {
		x[i] = 1
	}
	return x
}

// SSORSolve returns z = M^-1 r for the SSOR splitting: one SSOR step for Az = r from z = 0.
func SSORSolve(A *sparse.CSR, omega float64) func([]float64) []float64 {
	return func(r []float64) []float64 {
		z := make([]float64, A.N)
		SSOR(A, r, z, omega)
		return z
	}
}

// Opening returns the numbers of steps that Jacobi, Gauss-Seidel, SOR with the best omega and Chebyshev
// acceleration of Jacobi need on the 5-point matrix of the m by m grid with b the vector of ones, to make the
// relative residual at most tol.
func Opening(m int, tol float64) (jac, gs, sor, cheb int) {
	A := sparse.Grid(m)
	b := Ones(A.N)
	nat := Natural(A.N)
	rho := math.Cos(math.Pi / float64(m+1))
	w := OptimalOmega(rho)
	_, jac, _ = Run(A, b, func(x []float64) { Jacobi(A, b, x) }, tol, 100000)
	_, gs, _ = Run(A, b, func(x []float64) { SOR(A, b, x, 1, nat) }, tol, 100000)
	_, sor, _ = Run(A, b, func(x []float64) { SOR(A, b, x, w, nat) }, tol, 100000)
	_, cheb, _ = Chebyshev(A, b, 4*(1-rho), 4*(1+rho), tol, 100000, nil)
	return
}
