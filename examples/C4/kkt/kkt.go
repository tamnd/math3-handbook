// Package kkt has the programs of Chapter 3 of C4: the residuals of the KKT conditions at a candidate point, a small
// active-set method for a convex quadratic problem with linear constraints that tries the active sets one by one,
// water-filling by bisection on the water level, and the efficient frontier of the Markowitz portfolio problem.
package kkt

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C1/linsys"
)

// Problem is "minimize f(x) subject to g_i(x) ≤ 0 and h_j(x) = 0", given by the gradient of f and by the values
// and gradients of the constraints.
type Problem struct {
	GradF func(x []float64) []float64
	G     []func(x []float64) float64
	GradG []func(x []float64) []float64
	H     []func(x []float64) float64
	GradH []func(x []float64) []float64
}

// Residuals are the four parts of the KKT conditions at a point x with multipliers lambda and nu: the largest
// entry of the gradient of the Lagrange function, the largest violation of a constraint, the largest negative
// multiplier, and the largest product lambda_i g_i(x).
type Residuals struct {
	Stationarity, Feasibility, Sign, Slackness float64
}

// Max is the largest of the four residuals.
func (r Residuals) Max() float64 {
	return math.Max(math.Max(r.Stationarity, r.Feasibility), math.Max(r.Sign, r.Slackness))
}

// Check returns the residuals of the KKT conditions of p at x with the multipliers lambda (one for each g_i) and
// nu (one for each h_j). The point is a KKT point up to tol when Max() ≤ tol.
func Check(p Problem, x, lambda, nu []float64) Residuals {
	var r Residuals
	// region kkt-check
	grad := append([]float64(nil), p.GradF(x)...) // the gradient of the Lagrange function in x
	for i, g := range p.G {
		gi := g(x)
		addScaled(grad, lambda[i], p.GradG[i](x))
		r.Feasibility = math.Max(r.Feasibility, gi)                 // g_i(x) ≤ 0
		r.Sign = math.Max(r.Sign, -lambda[i])                       // λ_i ≥ 0
		r.Slackness = math.Max(r.Slackness, math.Abs(lambda[i]*gi)) // λ_i g_i(x) = 0
	}
	for j, h := range p.H {
		addScaled(grad, nu[j], p.GradH[j](x))
		r.Feasibility = math.Max(r.Feasibility, math.Abs(h(x))) // h_j(x) = 0
	}
	for _, v := range grad {
		r.Stationarity = math.Max(r.Stationarity, math.Abs(v))
	}
	// endregion
	return r
}

func addScaled(y []float64, a float64, x []float64) {
	for i := range y {
		y[i] += a * x[i]
	}
}

// QP is "minimize ½ xᵀQx + cᵀx subject to Ax ≤ b and Ex = d" with a symmetric positive semidefinite Q.
type QP struct {
	Q [][]float64
	C []float64
	A [][]float64
	B []float64
	E [][]float64
	D []float64
}

// Solution is a KKT point of a QP: the point, the multipliers of the inequalities and of the equations, and the
// indices of the inequalities that were taken as active.
type Solution struct {
	X, Lambda, Nu []float64
	Active        []int
}

// ActiveSet tries the subsets W of the inequalities, in the order of their size, as the active set. For each W it
// solves the linear KKT system with the rows of W as equations, and it returns the first solution that is feasible
// and has nonnegative multipliers, up to tol. Since Q is positive semidefinite, that point is a minimizer. It
// returns false when no subset works. When Q is positive definite and the rows of E are independent, this happens
// only for an infeasible problem. The work
// grows like 2^m for m inequalities, so the method is meant for m ≤ 20.
func ActiveSet(p QP, tol float64) (Solution, bool) {
	m := len(p.A)
	for size := 0; size <= m; size++ {
		var found *Solution
		eachSubset(m, size, func(W []int) bool {
			// region active-set
			x, lam, nu, ok := solveKKT(p, W) // the linear system with the rows of W as equations
			if !ok {
				return true // a singular system: try the next set
			}
			for i := range p.A {
				if dot(p.A[i], x) > p.B[i]+tol {
					return true // x breaks an inequality that W left out
				}
			}
			for _, v := range lam {
				if v < -tol {
					return true // a negative multiplier: x is not a minimizer
				}
			}
			found = &Solution{X: x, Lambda: lam, Nu: nu, Active: append([]int(nil), W...)}
			return false
			// endregion
		})
		if found != nil {
			return *found, true
		}
	}
	return Solution{}, false
}

// eachSubset calls visit with each subset of {0, ..., m-1} of the given size, in lexicographic order, until visit
// returns false.
func eachSubset(m, size int, visit func([]int) bool) {
	W := make([]int, size)
	var rec func(start, k int) bool
	rec = func(start, k int) bool {
		if k == size {
			return visit(W)
		}
		for i := start; i <= m-(size-k); i++ {
			W[k] = i
			if !rec(i+1, k+1) {
				return false
			}
		}
		return true
	}
	rec(0, 0)
}

// solveKKT solves Qx + A_Wᵀλ_W + Eᵀν = -c, A_W x = b_W, Ex = d. It returns λ with zeros outside W.
func solveKKT(p QP, W []int) (x, lam, nu []float64, ok bool) {
	n, k, e := len(p.C), len(W), len(p.E)
	N := n + k + e
	M := make([][]float64, N)
	rhs := make([]float64, N)
	for i := range M {
		M[i] = make([]float64, N)
	}
	for i := 0; i < n; i++ {
		copy(M[i], p.Q[i])
		rhs[i] = -p.C[i]
	}
	for r, i := range W {
		for j := 0; j < n; j++ {
			M[j][n+r], M[n+r][j] = p.A[i][j], p.A[i][j]
		}
		rhs[n+r] = p.B[i]
	}
	for r := 0; r < e; r++ {
		for j := 0; j < n; j++ {
			M[j][n+k+r], M[n+k+r][j] = p.E[r][j], p.E[r][j]
		}
		rhs[n+k+r] = p.D[r]
	}
	f, err := linsys.Factor(M, true)
	if err != nil {
		return nil, nil, nil, false
	}
	sol := f.Solve(rhs)
	for _, v := range sol {
		if math.IsNaN(v) || math.IsInf(v, 0) || math.Abs(v) > 1e12 {
			return nil, nil, nil, false
		}
	}
	lam = make([]float64, len(p.A))
	for r, i := range W {
		lam[i] = sol[n+r]
	}
	return sol[:n], lam, sol[n+k:], true
}

func dot(a, b []float64) float64 {
	s := 0.0
	for i := range a {
		s += a[i] * b[i]
	}
	return s
}

// WaterFill returns the level nu and the powers p_i = max(nu - alpha_i, 0) with p_1 + ... + p_n = total, for
// floors alpha_i and total > 0. It finds nu by bisection on [min alpha, max alpha + total] until the interval is
// shorter than tol.
func WaterFill(alpha []float64, total, tol float64) (nu float64, p []float64) {
	lo, hi := math.Inf(1), math.Inf(-1)
	for _, a := range alpha {
		lo, hi = math.Min(lo, a), math.Max(hi, a)
	}
	hi += total
	// region water-filling
	filled := func(level float64) float64 { // the water above the floors at this level
		s := 0.0
		for _, a := range alpha {
			s += math.Max(level-a, 0)
		}
		return s
	}
	for hi-lo > tol {
		mid := (lo + hi) / 2
		if filled(mid) < total {
			lo = mid // too little water: raise the level
		} else {
			hi = mid
		}
	}
	nu = (lo + hi) / 2
	// endregion
	p = make([]float64, len(alpha))
	for i, a := range alpha {
		p[i] = math.Max(nu-a, 0)
	}
	return nu, p
}

// Portfolio returns the weights w that minimize wᵀΣw subject to μᵀw = r, w_1 + ... + w_n = 1 and, if long is
// true, w ≥ 0. It returns false when no portfolio has the return r.
func Portfolio(sigma [][]float64, mu []float64, r float64, long bool) ([]float64, bool) {
	n := len(mu)
	Q := make([][]float64, n)
	for i := range Q {
		Q[i] = make([]float64, n)
		for j := range Q[i] {
			Q[i][j] = 2 * sigma[i][j]
		}
	}
	ones := make([]float64, n)
	for i := range ones {
		ones[i] = 1
	}
	p := QP{Q: Q, C: make([]float64, n), E: [][]float64{mu, ones}, D: []float64{r, 1}}
	if long {
		for i := 0; i < n; i++ {
			row := make([]float64, n)
			row[i] = -1 // -w_i ≤ 0
			p.A = append(p.A, row)
			p.B = append(p.B, 0)
		}
	}
	s, ok := ActiveSet(p, 1e-10)
	return s.X, ok
}

// Risk is the standard deviation sqrt(wᵀΣw) of the return of the portfolio w.
func Risk(sigma [][]float64, w []float64) float64 {
	s := 0.0
	for i := range w {
		for j := range w {
			s += w[i] * sigma[i][j] * w[j]
		}
	}
	return math.Sqrt(s)
}
