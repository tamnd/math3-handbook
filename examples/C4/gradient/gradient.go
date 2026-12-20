// Package gradient has the programs of Chapter 6 of C4: gradient descent with a fixed step and with the Armijo
// backtracking line search, gradient descent with exact line search on a quadratic, the projected gradient method,
// the Frank-Wolfe method over the standard simplex, and cyclic and random coordinate descent on a quadratic. Each
// method keeps a record of f(x_k) and of the norm of the gradient. Later chapters of C4 import this package.
package gradient

import (
	"math"
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/C4/convex"
)

// Problem is a differentiable function f on R^n, given by its values and its gradient.
type Problem struct {
	F    func(x []float64) float64
	Grad func(x []float64) []float64
}

// Trace is the record of a run. F[k] is f(x_k) and G[k] is the norm of the gradient at x_k, for k = 0, 1, ...;
// Steps[k] is the step used to go from x_k to x_{k+1}, and Gap[k] is the Frank-Wolfe gap at x_k. X is the last
// iterate.
type Trace struct {
	X     []float64
	F, G  []float64
	Steps []float64
	Gap   []float64
}

func (tr *Trace) record(p Problem, x, g []float64) {
	tr.F = append(tr.F, p.F(x))
	tr.G = append(tr.G, convex.Norm2(g))
}

// Fixed runs n steps of gradient descent x_{k+1} = x_k − t ∇f(x_k) with the fixed step t from x0.
func Fixed(p Problem, x0 []float64, t float64, n int) Trace {
	x := append([]float64(nil), x0...)
	var tr Trace
	g := p.Grad(x)
	tr.record(p, x, g)
	for k := 0; k < n; k++ {
		// region fixed
		for i := range x {
			x[i] -= t * g[i] // x_{k+1} = x_k − t ∇f(x_k)
		}
		g = p.Grad(x)
		// endregion
		tr.Steps = append(tr.Steps, t)
		tr.record(p, x, g)
	}
	tr.X = x
	return tr
}

// Backtracking runs n steps of gradient descent with the Armijo backtracking line search. Each step starts from the
// trial step t0 and multiplies it by beta in (0, 1) until f(x − t ∇f(x)) ≤ f(x) − c t ‖∇f(x)‖², with c in (0, 1).
func Backtracking(p Problem, x0 []float64, t0, beta, c float64, n int) Trace {
	x := append([]float64(nil), x0...)
	y := make([]float64, len(x))
	var tr Trace
	g := p.Grad(x)
	tr.record(p, x, g)
	for k := 0; k < n; k++ {
		fx, gg := tr.F[len(tr.F)-1], convex.Dot(g, g)
		// region backtracking
		t := t0
		for {
			for i := range x {
				y[i] = x[i] - t*g[i]
			}
			if p.F(y) <= fx-c*t*gg { // the Armijo condition
				break
			}
			t *= beta // the step was too long: shrink it
		}
		// endregion
		copy(x, y)
		g = p.Grad(x)
		tr.Steps = append(tr.Steps, t)
		tr.record(p, x, g)
	}
	tr.X = x
	return tr
}

// Quadratic is the function f(x) = (1/2) x^T A x − b^T x with a symmetric positive definite matrix A.
type Quadratic struct {
	A [][]float64
	B []float64
}

func mulVec(A [][]float64, x []float64) []float64 {
	y := make([]float64, len(A))
	for i, row := range A {
		y[i] = convex.Dot(row, x)
	}
	return y
}

// Problem returns f and its gradient Ax − b.
func (q Quadratic) Problem() Problem {
	return Problem{
		F: func(x []float64) float64 { return 0.5*convex.Dot(x, mulVec(q.A, x)) - convex.Dot(q.B, x) },
		Grad: func(x []float64) []float64 {
			g := mulVec(q.A, x)
			for i := range g {
				g[i] -= q.B[i]
			}
			return g
		},
	}
}

// Exact runs n steps of gradient descent on the quadratic q with exact line search: the step is the minimum of
// t ↦ f(x − t g), which is t = g^T g / g^T A g.
func Exact(q Quadratic, x0 []float64, n int) Trace {
	p := q.Problem()
	x := append([]float64(nil), x0...)
	var tr Trace
	g := p.Grad(x)
	tr.record(p, x, g)
	for k := 0; k < n; k++ {
		gg := convex.Dot(g, g)
		if gg == 0 {
			break // x is the minimizer
		}
		// region exact
		t := gg / convex.Dot(g, mulVec(q.A, g)) // the minimum of the parabola t ↦ f(x − t g)
		// endregion
		for i := range x {
			x[i] -= t * g[i]
		}
		g = p.Grad(x)
		tr.Steps = append(tr.Steps, t)
		tr.record(p, x, g)
	}
	tr.X = x
	return tr
}

// LeastSquares returns f(x) = (1/2)‖Ax − b‖² and its gradient A^T (Ax − b).
func LeastSquares(A [][]float64, b []float64) Problem {
	res := func(x []float64) []float64 {
		r := mulVec(A, x)
		for i := range r {
			r[i] -= b[i]
		}
		return r
	}
	return Problem{
		F: func(x []float64) float64 { r := res(x); return 0.5 * convex.Dot(r, r) },
		Grad: func(x []float64) []float64 {
			r := res(x)
			g := make([]float64, len(x))
			for i, row := range A {
				for j := range g {
					g[j] += row[j] * r[i] // g = A^T r
				}
			}
			return g
		},
	}
}

// Projected runs n steps of the projected gradient method x_{k+1} = P_C(x_k − t ∇f(x_k)), where proj is the
// projection onto a closed convex set C, as the projections of package convex. G[k] records the norm of the
// gradient mapping (x_k − x_{k+1})/t in place of the gradient, and its last entry is 0.
func Projected(p Problem, proj func([]float64) []float64, x0 []float64, t float64, n int) Trace {
	x := proj(x0)
	y := make([]float64, len(x))
	var tr Trace
	for k := 0; k < n; k++ {
		g := p.Grad(x)
		// region projected
		for i := range x {
			y[i] = x[i] - t*g[i] // a step of gradient descent
		}
		xn := proj(y) // back to the nearest point of C
		// endregion
		for i := range y {
			y[i] = (x[i] - xn[i]) / t // the gradient mapping
		}
		tr.F = append(tr.F, p.F(x))
		tr.G = append(tr.G, convex.Norm2(y))
		tr.Steps = append(tr.Steps, t)
		x = xn
	}
	tr.F = append(tr.F, p.F(x))
	tr.G = append(tr.G, 0)
	tr.X = x
	return tr
}

// ProjectTriangle is the projection onto the set x ≥ 0, x₁ + ... + xₙ ≤ 1, the convex hull of 0 and the standard
// basis vectors. If the projection onto x ≥ 0 has a sum above 1, the constraint on the sum is active, and the answer
// is the projection onto the standard simplex.
func ProjectTriangle(y []float64) []float64 {
	x := make([]float64, len(y))
	s := 0.0
	for i, v := range y {
		x[i] = math.Max(v, 0)
		s += x[i]
	}
	if s <= 1 {
		return x
	}
	return convex.ProjectSimplex(y)
}

// FrankWolfe runs n steps of the Frank-Wolfe method over the standard simplex from a point x0 of the simplex, with the
// steps 2/(k + 2). The linear problem "minimize <g, s> over the simplex" is solved by the vertex e_j with the least
// entry g_j. Gap[k] is <∇f(x_k), x_k − s_k>, an upper bound for f(x_k) − f*.
func FrankWolfe(p Problem, x0 []float64, n int) Trace {
	x := append([]float64(nil), x0...)
	var tr Trace
	for k := 0; k < n; k++ {
		g := p.Grad(x)
		tr.record(p, x, g)
		// region frank-wolfe
		j := 0
		for i := range g {
			if g[i] < g[j] {
				j = i // the vertex e_j minimizes <g, s> over the simplex
			}
		}
		gamma := 2 / float64(k+2)
		gap := convex.Dot(g, x) - g[j] // <g, x − e_j>
		for i := range x {
			x[i] *= 1 - gamma // x_{k+1} = (1 − γ) x_k + γ e_j
		}
		x[j] += gamma
		// endregion
		tr.Gap = append(tr.Gap, gap)
		tr.Steps = append(tr.Steps, gamma)
	}
	tr.record(p, x, p.Grad(x))
	tr.X = x
	return tr
}

// Coordinate runs n steps of coordinate descent on the quadratic q. Each step minimizes f exactly along one
// coordinate i, which is the step 1/A_ii along −∂f/∂x_i. With rng == nil the coordinates are taken in cyclic order
// 0, 1, ..., n−1, 0, 1, ...; otherwise each is drawn uniformly at random. Path holds x_0, x_1, ..., x_n.
func Coordinate(q Quadratic, x0 []float64, n int, rng *rand.Rand) (tr Trace, path [][]float64) {
	p := q.Problem()
	x := append([]float64(nil), x0...)
	tr.record(p, x, p.Grad(x))
	path = append(path, append([]float64(nil), x...))
	for k := 0; k < n; k++ {
		i := k % len(x)
		if rng != nil {
			i = rng.IntN(len(x))
		}
		// region coordinate
		gi := convex.Dot(q.A[i], x) - q.B[i] // the partial derivative of f in x_i
		x[i] -= gi / q.A[i][i]               // the minimum of f along the coordinate i
		// endregion
		tr.Steps = append(tr.Steps, 1/q.A[i][i])
		tr.record(p, x, p.Grad(x))
		path = append(path, append([]float64(nil), x...))
	}
	tr.X = x
	return tr, path
}

// FirstBelow returns the first k with v[k] < eps, or −1 if there is none.
func FirstBelow(v []float64, eps float64) int {
	for k, a := range v {
		if a < eps {
			return k
		}
	}
	return -1
}
