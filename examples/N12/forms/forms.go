// Package forms computes the examples of N12 Chapter 6: the Robin
// eigenvalues of -d^2/dx^2 on (0, 1) from the form by linear finite
// elements, counting pivots and bisecting (alg:qfrm-robin), and the first
// Dirichlet eigenvalue of the L-shape and of the unit square by linear
// finite elements and inverse iteration (alg:qfrm-fem-eigen).
//
// On (0, 1) with N intervals of length l = 1/N the hat functions give the
// stiffness matrix K = (1/l) tridiag(-1, 2, -1) + h (E_00 + E_NN), with the
// corner entries 1/l + h, and the mass matrix M = (l/6) tridiag(1, 4, 1),
// with the corner entries l/3.
//
// In the plane the mesh has the width l, and each square cell is cut into
// two triangles by its diagonal from the lower left to the upper right
// corner. The stiffness matrix of the form int |grad u|^2 is then the
// five-point stencil (4 u_P - u_E - u_W - u_N - u_S), and the mass matrix
// has the diagonal l^2/2 and the entries l^2/12 for the neighbours E, W,
// N, S, NE and SW. The unknowns are the values at the mesh points inside
// the open region; the values on the boundary are 0.
package forms

import "math"

// RobinMatrices returns the diagonals (a, b) of K - sigma M for the Robin
// parameter h, N intervals and the shift sigma: a has N + 1 entries and b
// has N.
func RobinMatrices(h float64, n int, sigma float64) (a, b []float64) {
	l := 1 / float64(n)
	a = make([]float64, n+1)
	b = make([]float64, n)
	for i := 0; i <= n; i++ {
		a[i] = 2/l - sigma*4*l/6
	}
	a[0] = 1/l + h - sigma*2*l/6
	a[n] = 1/l + h - sigma*2*l/6
	for i := 0; i < n; i++ {
		b[i] = -1/l - sigma*l/6
	}
	return a, b
}

// RobinCount returns the number of negative pivots of the LDL^T
// factorization of K - sigma M, the number of discrete Robin eigenvalues
// below sigma.
func RobinCount(h float64, n int, sigma float64) int {
	a, b := RobinMatrices(h, n, sigma)
	count := 0
	d := a[0]
	for i := 0; ; i++ {
		if d == 0 {
			d = 1e-300
		}
		if d < 0 {
			count++
		}
		if i == n {
			break
		}
		d = a[i+1] - b[i]*b[i]/d
	}
	return count
}

// RobinFEM returns the k-th smallest eigenvalue of K x = lambda M x, an
// upper bound for the k-th Robin eigenvalue, to the tolerance tol.
func RobinFEM(h float64, n, k int, tol float64) float64 {
	// The form q_h is at least -32h^2 - 1 for every h: the bound -32h^2
	// holds for |h| >= 1/8 and -4|h| > -1/2 for |h| < 1/8 (Section 6.7).
	// So lo lies below every eigenvalue of K x = lambda M x.
	// region robinfem
	lo, hi := -32*h*h-1, 1.0
	for RobinCount(h, n, hi) < k {
		hi *= 2
	}
	for hi-lo > tol {
		s := (lo + hi) / 2
		if RobinCount(h, n, s) >= k {
			hi = s
		} else {
			lo = s
		}
	}
	return hi
	// endregion
}

// Grid is a uniform mesh of width L on the square (X0, X0 + Size)^2, with
// the mask In of the mesh points inside the open region.
type Grid struct {
	X0, L float64
	M     int // mesh points 0..M in each direction
	In    []bool
}

// LShape returns the mesh of width 1/m of the L-shape
// (-1, 1)^2 minus [0, 1] x [-1, 0].
func LShape(m int) *Grid {
	g := &Grid{X0: -1, L: 1 / float64(m), M: 2 * m}
	g.In = make([]bool, (g.M+1)*(g.M+1))
	for j := 1; j < g.M; j++ {
		for i := 1; i < g.M; i++ {
			// the removed quadrant is i >= m and j <= m
			g.In[j*(g.M+1)+i] = !(i >= m && j <= m)
		}
	}
	return g
}

// Square returns the mesh of width 1/m of the unit square (0, 1)^2.
func Square(m int) *Grid {
	g := &Grid{X0: 0, L: 1 / float64(m), M: m}
	g.In = make([]bool, (g.M+1)*(g.M+1))
	for j := 1; j < g.M; j++ {
		for i := 1; i < g.M; i++ {
			g.In[j*(g.M+1)+i] = true
		}
	}
	return g
}

// Unknowns returns the number of mesh points inside the region.
func (g *Grid) Unknowns() int {
	n := 0
	for _, b := range g.In {
		if b {
			n++
		}
	}
	return n
}

// neighbour offsets: E, W, N, S, NE, SW
func (g *Grid) offsets() [6]int {
	w := g.M + 1
	return [6]int{1, -1, w, -w, w + 1, -w - 1}
}

// Stiff sets y = K x, with x and y indexed by all mesh points and 0
// outside the region.
func (g *Grid) Stiff(x, y []float64) {
	o := g.offsets()
	for p, in := range g.In {
		if !in {
			y[p] = 0
			continue
		}
		y[p] = 4*x[p] - x[p+o[0]] - x[p+o[1]] - x[p+o[2]] - x[p+o[3]]
	}
}

// Mass sets y = M x.
func (g *Grid) Mass(x, y []float64) {
	o := g.offsets()
	l2 := g.L * g.L
	for p, in := range g.In {
		if !in {
			y[p] = 0
			continue
		}
		s := 0.0
		for _, d := range o {
			s += x[p+d]
		}
		y[p] = l2/2*x[p] + l2/12*s
	}
}

func dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

// CG solves K x = b by the conjugate gradient method, starting from x, to
// the relative residual tol. It returns the number of steps.
func (g *Grid) CG(b, x []float64, tol float64) int {
	n := len(b)
	r := make([]float64, n)
	p := make([]float64, n)
	kp := make([]float64, n)
	g.Stiff(x, kp)
	for i := range r {
		r[i] = b[i] - kp[i]
	}
	copy(p, r)
	rr := dot(r, r)
	bb := dot(b, b)
	steps := 0
	for rr > tol*tol*bb && steps < n {
		g.Stiff(p, kp)
		alpha := rr / dot(p, kp)
		for i := range x {
			x[i] += alpha * p[i]
			r[i] -= alpha * kp[i]
		}
		rr1 := dot(r, r)
		beta := rr1 / rr
		rr = rr1
		for i := range p {
			p[i] = r[i] + beta*p[i]
		}
		steps++
	}
	return steps
}

// FirstEigenvalue returns the smallest eigenvalue of K x = lambda M x by
// inverse iteration, with the Rayleigh quotient as the estimate, and the
// eigenvector, normalized by x^T M x = 1. It stops when the estimate
// changes by less than tol relative to itself.
func (g *Grid) FirstEigenvalue(tol float64) (float64, []float64) {
	n := len(g.In)
	x := make([]float64, n)
	for p, in := range g.In {
		if in {
			x[p] = 1
		}
	}
	mx := make([]float64, n)
	kx := make([]float64, n)
	lambda := math.Inf(1)
	// region inverse
	for it := 0; it < 500; it++ {
		g.Mass(x, mx)
		s := math.Sqrt(dot(x, mx))
		for i := range x {
			x[i] /= s
			mx[i] /= s
		}
		g.Stiff(x, kx)
		rq := dot(x, kx) // x^T M x = 1
		if math.Abs(lambda-rq) < tol*rq {
			return rq, x
		}
		lambda = rq
		// solve K y = M x, starting from x / lambda
		y := make([]float64, n)
		for i := range y {
			y[i] = x[i] / lambda
		}
		g.CG(mx, y, 1e-10)
		x = y
	}
	// endregion
	return lambda, x
}
