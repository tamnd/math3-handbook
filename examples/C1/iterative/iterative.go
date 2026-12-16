// Package iterative has the programs of Chapter 8 of C1: the two-dimensional model problem as a matrix-free
// operator, the Jacobi, Gauss-Seidel and SOR sweeps on its grid, steepest descent, conjugate gradients, and
// preconditioned conjugate gradients with the Jacobi and the incomplete Cholesky preconditioner.
package iterative

import "math"

// Operator computes y = Ax for a fixed matrix A. It must not change x.
type Operator func(x, y []float64)

// Result is the outcome of an iterative solve that starts from x_0 = 0. Res[k] is the relative residual
// norm ||b - A x_k||_2 / ||b||_2 after k steps, so Res[0] = 1, and Steps = len(Res) - 1.
type Result struct {
	X     []float64
	Steps int
	Res   []float64
}

// Grid is the model problem of Section 8.1: the discrete Laplacian on the unit square with M interior points on
// each side, mesh width h = 1/(M+1) and zero boundary values. The unknown u_ij at the point (jh, ih) has the
// index i*M + j, so the unknowns are numbered row by row.
type Grid struct{ M int }

// N returns the number of unknowns M^2.
func (g Grid) N() int { return g.M * g.M }

// H returns the mesh width.
func (g Grid) H() float64 { return 1 / float64(g.M+1) }

// Apply sets y = Ax for the five-point Laplacian, without storing A.
func (g Grid) Apply(x, y []float64) {
	m := g.M
	s := 1 / (g.H() * g.H())
	// region laplacian-2d
	for i := 0; i < m; i++ {
		for j := 0; j < m; j++ {
			k := i*m + j
			v := 4 * x[k]
			if i > 0 {
				v -= x[k-m] // the neighbour below
			}
			if i < m-1 {
				v -= x[k+m] // the neighbour above
			}
			if j > 0 {
				v -= x[k-1] // the neighbour on the left
			}
			if j < m-1 {
				v -= x[k+1] // the neighbour on the right
			}
			y[k] = s * v
		}
	}
	// endregion
}

// Op returns g.Apply as an Operator.
func (g Grid) Op() Operator { return g.Apply }

// Dense returns the Operator of a dense matrix.
func Dense(A [][]float64) Operator {
	return func(x, y []float64) {
		for i := range A {
			y[i] = dot(A[i], x)
		}
	}
}

func dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

func norm(x []float64) float64 { return math.Sqrt(dot(x, x)) }

// relres returns ||b - Ax|| / ||b||, using r as work space.
func relres(A Operator, x, b, r []float64, nb float64) float64 {
	A(x, r)
	for i := range r {
		r[i] = b[i] - r[i]
	}
	return norm(r) / nb
}

// sweep runs a stationary method on the grid: step(x) does one step in place, and the residual is checked after
// each step.
func (g Grid) sweep(b []float64, tol float64, maxSteps int, step func(x []float64)) Result {
	n := g.N()
	x := make([]float64, n)
	r := make([]float64, n)
	nb := norm(b)
	res := []float64{1}
	for k := 1; k <= maxSteps && res[len(res)-1] > tol; k++ {
		step(x)
		res = append(res, relres(g.Apply, x, b, r, nb))
	}
	return Result{X: x, Steps: len(res) - 1, Res: res}
}

// Jacobi solves Ax = b on the grid by the Jacobi iteration: every unknown is replaced by the value that makes its
// own equation hold, with the neighbours taken from the previous step.
func (g Grid) Jacobi(b []float64, tol float64, maxSteps int) Result {
	m := g.M
	h2 := g.H() * g.H()
	old := make([]float64, g.N())
	return g.sweep(b, tol, maxSteps, func(x []float64) {
		copy(old, x)
		// region jacobi
		for i := 0; i < m; i++ {
			for j := 0; j < m; j++ {
				k := i*m + j
				s := h2 * b[k]
				if i > 0 {
					s += old[k-m]
				}
				if i < m-1 {
					s += old[k+m]
				}
				if j > 0 {
					s += old[k-1]
				}
				if j < m-1 {
					s += old[k+1]
				}
				x[k] = s / 4 // all four neighbours from the previous step
			}
		}
		// endregion
	})
}

// GaussSeidel solves Ax = b on the grid by the Gauss-Seidel iteration in the row by row order: the new values are
// used as soon as they are computed.
func (g Grid) GaussSeidel(b []float64, tol float64, maxSteps int) Result {
	return g.SOR(b, 1, tol, maxSteps)
}

// SOR solves Ax = b on the grid by successive over-relaxation with parameter omega in the row by row order.
// For omega = 1 it is the Gauss-Seidel iteration.
func (g Grid) SOR(b []float64, omega, tol float64, maxSteps int) Result {
	m := g.M
	h2 := g.H() * g.H()
	return g.sweep(b, tol, maxSteps, func(x []float64) {
		// region sor
		for i := 0; i < m; i++ {
			for j := 0; j < m; j++ {
				k := i*m + j
				s := h2 * b[k]
				if i > 0 {
					s += x[k-m] // already new
				}
				if i < m-1 {
					s += x[k+m] // still old
				}
				if j > 0 {
					s += x[k-1] // already new
				}
				if j < m-1 {
					s += x[k+1] // still old
				}
				x[k] += omega * (s/4 - x[k]) // omega = 1 is Gauss-Seidel
			}
		}
		// endregion
	})
}

// OptimalOmega returns the optimal SOR parameter 2/(1 + sin(pi h)) of the model problem.
func (g Grid) OptimalOmega() float64 { return 2 / (1 + math.Sin(math.Pi*g.H())) }

// Steepest solves Ax = b for a symmetric positive definite A by steepest descent with exact line search.
func Steepest(A Operator, b []float64, tol float64, maxSteps int) Result {
	n := len(b)
	x := make([]float64, n)
	r := append([]float64(nil), b...)
	ar := make([]float64, n)
	nb := norm(b)
	res := []float64{1}
	// region steepest
	for k := 1; k <= maxSteps && res[k-1] > tol; k++ {
		A(r, ar)
		alpha := dot(r, r) / dot(r, ar) // the minimum of the quadratic along r
		for i := range x {
			x[i] += alpha * r[i]
			r[i] -= alpha * ar[i] // the new residual b - Ax
		}
		res = append(res, norm(r)/nb)
	}
	// endregion
	return Result{X: x, Steps: len(res) - 1, Res: res}
}

// CG solves Ax = b for a symmetric positive definite A by the conjugate gradient method.
func CG(A Operator, b []float64, tol float64, maxSteps int) Result {
	n := len(b)
	x := make([]float64, n)
	r := append([]float64(nil), b...)
	p := append([]float64(nil), b...)
	ap := make([]float64, n)
	rr := dot(r, r)
	nb := math.Sqrt(rr)
	res := []float64{1}
	// region cg
	for k := 1; k <= maxSteps && res[k-1] > tol; k++ {
		A(p, ap)
		alpha := rr / dot(p, ap)
		for i := range x {
			x[i] += alpha * p[i]
			r[i] -= alpha * ap[i]
		}
		rrNew := dot(r, r)
		beta := rrNew / rr
		for i := range p {
			p[i] = r[i] + beta*p[i] // the next direction, A-orthogonal to the earlier ones
		}
		rr = rrNew
		res = append(res, math.Sqrt(rr)/nb)
	}
	// endregion
	return Result{X: x, Steps: len(res) - 1, Res: res}
}

// PCG solves Ax = b for a symmetric positive definite A by conjugate gradients preconditioned with a symmetric
// positive definite M: Minv(r, z) must set z = M^{-1} r.
func PCG(A, Minv Operator, b []float64, tol float64, maxSteps int) Result {
	n := len(b)
	x := make([]float64, n)
	r := append([]float64(nil), b...)
	z := make([]float64, n)
	Minv(r, z)
	p := append([]float64(nil), z...)
	ap := make([]float64, n)
	rz := dot(r, z)
	nb := norm(b)
	res := []float64{1}
	// region pcg
	for k := 1; k <= maxSteps && res[k-1] > tol; k++ {
		A(p, ap)
		alpha := rz / dot(p, ap)
		for i := range x {
			x[i] += alpha * p[i]
			r[i] -= alpha * ap[i]
		}
		Minv(r, z) // the preconditioned residual z = M^{-1} r
		rzNew := dot(r, z)
		beta := rzNew / rz
		for i := range p {
			p[i] = z[i] + beta*p[i]
		}
		rz = rzNew
		res = append(res, norm(r)/nb)
	}
	// endregion
	return Result{X: x, Steps: len(res) - 1, Res: res}
}

// JacobiPrecond returns the Jacobi preconditioner M = diag(d).
func JacobiPrecond(d []float64) Operator {
	return func(r, z []float64) {
		for i := range r {
			z[i] = r[i] / d[i]
		}
	}
}

// IC0 returns the incomplete Cholesky preconditioner of the grid: M = LL^T, where L has the pattern of the lower
// triangle of A and LL^T agrees with A on that pattern. For the five-point matrix (scaled by h^2) the factor has
// the diagonal d_k = sqrt(4 - 1/d_{k-1}^2 - 1/d_{k-m}^2) and the entries -1/d of the left and lower neighbours.
func (g Grid) IC0() Operator {
	m, n := g.M, g.N()
	h2 := g.H() * g.H()
	d := make([]float64, n)
	for i := 0; i < m; i++ {
		for j := 0; j < m; j++ {
			k := i*m + j
			s := 4.0
			if j > 0 {
				s -= 1 / (d[k-1] * d[k-1])
			}
			if i > 0 {
				s -= 1 / (d[k-m] * d[k-m])
			}
			d[k] = math.Sqrt(s)
		}
	}
	return func(r, z []float64) {
		for k := 0; k < n; k++ { // Ly = h^2 r
			s := h2 * r[k]
			if k%m > 0 {
				s += z[k-1] / d[k-1]
			}
			if k >= m {
				s += z[k-m] / d[k-m]
			}
			z[k] = s / d[k]
		}
		for k := n - 1; k >= 0; k-- { // L^T z = y
			s := z[k]
			if k%m < m-1 {
				s += z[k+1] / d[k]
			}
			if k+m < n {
				s += z[k+m] / d[k]
			}
			z[k] = s / d[k]
		}
	}
}
