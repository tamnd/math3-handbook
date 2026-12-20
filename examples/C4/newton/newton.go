// Package newton has the programs of Chapter 8 of C4: Newton's method with a backtracking line search and the
// Newton system solved by Cholesky, a dogleg trust region method, a line search for the strong Wolfe conditions,
// BFGS on the inverse Hessian, L-BFGS with the two-loop recursion, and the Gauss-Newton and Levenberg-Marquardt
// methods for nonlinear least squares. Later chapters of C4 import the Newton solver.
package newton

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C4/convex"
	"github.com/tamnd/math3-handbook/examples/C4/gradient"
)

// Problem is a twice differentiable function f on R^n, given by its values, its gradient and its Hessian.
type Problem struct {
	F    func(x []float64) float64
	Grad func(x []float64) []float64
	Hess func(x []float64) [][]float64
}

// First forgets the Hessian, for the methods of Chapter 6.
func (p Problem) First() gradient.Problem { return gradient.Problem{F: p.F, Grad: p.Grad} }

// Trace is the record of a run. F[k] is f(x_k), G[k] is the norm of the gradient at x_k and Path[k] is x_k.
// Dec[k] is the Newton decrement at x_k (Damped only), and Steps[k] is the step t_k of the line search or the
// radius of the trust region used to go from x_k to x_{k+1}. Evals counts the values of f.
type Trace struct {
	X     []float64
	F, G  []float64
	Dec   []float64
	Steps []float64
	Path  [][]float64
	Evals int
}

func (tr *Trace) record(fx float64, x, g []float64) {
	tr.F = append(tr.F, fx)
	tr.G = append(tr.G, convex.Norm2(g))
	tr.Path = append(tr.Path, append([]float64(nil), x...))
}

// Cholesky returns the lower triangular matrix L with A = L L^T, or ok = false if A is not positive definite.
func Cholesky(A [][]float64) (L [][]float64, ok bool) {
	n := len(A)
	L = make([][]float64, n)
	for i := range L {
		L[i] = make([]float64, n)
	}
	for j := 0; j < n; j++ {
		d := A[j][j]
		for k := 0; k < j; k++ {
			d -= L[j][k] * L[j][k]
		}
		if d <= 0 {
			return nil, false
		}
		L[j][j] = math.Sqrt(d)
		for i := j + 1; i < n; i++ {
			s := A[i][j]
			for k := 0; k < j; k++ {
				s -= L[i][k] * L[j][k]
			}
			L[i][j] = s / L[j][j]
		}
	}
	return L, true
}

// CholSolve solves L L^T x = b by a forward and a backward substitution.
func CholSolve(L [][]float64, b []float64) []float64 {
	n := len(b)
	y := make([]float64, n)
	for i := 0; i < n; i++ {
		s := b[i]
		for k := 0; k < i; k++ {
			s -= L[i][k] * y[k]
		}
		y[i] = s / L[i][i]
	}
	x := make([]float64, n)
	for i := n - 1; i >= 0; i-- {
		s := y[i]
		for k := i + 1; k < n; k++ {
			s -= L[k][i] * x[k]
		}
		x[i] = s / L[i][i]
	}
	return x
}

func shift(H [][]float64, tau float64) [][]float64 {
	A := make([][]float64, len(H))
	for i := range H {
		A[i] = append([]float64(nil), H[i]...)
		A[i][i] += tau
	}
	return A
}

// Direction returns the Newton direction p, the solution of (H + tau I) p = −g, and lam2 = −g^T p, the square of
// the Newton decrement. If H is positive definite then tau = 0. Otherwise tau starts at 10⁻³ and grows by the
// factor 10 until the Cholesky factorization succeeds: a modified Newton step.
func Direction(H [][]float64, g []float64) (p []float64, lam2, tau float64) {
	// region direction
	L, ok := Cholesky(H)
	for t := 1e-3; !ok; t *= 10 { // H is not positive definite: shift it
		tau = t
		L, ok = Cholesky(shift(H, tau))
	}
	// endregion
	minus := make([]float64, len(g))
	for i := range g {
		minus[i] = -g[i]
	}
	p = CholSolve(L, minus)
	return p, -convex.Dot(g, p), tau
}

func axpy(x []float64, t float64, p []float64) []float64 {
	y := make([]float64, len(x))
	for i := range x {
		y[i] = x[i] + t*p[i]
	}
	return y
}

// Pure runs n steps of Newton's method x_{k+1} = x_k + p_k with the Newton direction p_k and no line search.
func Pure(p Problem, x0 []float64, n int) Trace {
	x := append([]float64(nil), x0...)
	var tr Trace
	g := p.Grad(x)
	tr.record(p.F(x), x, g)
	for k := 0; k < n; k++ {
		d, lam2, _ := Direction(p.Hess(x), g)
		tr.Dec = append(tr.Dec, math.Sqrt(math.Max(lam2, 0)))
		x = axpy(x, 1, d)
		g = p.Grad(x)
		tr.Steps = append(tr.Steps, 1)
		tr.record(p.F(x), x, g)
	}
	tr.X = x
	return tr
}

// Damped runs Newton's method with backtracking from x0: the trial step 1 is multiplied by beta until
// f(x + t p) ≤ f(x) − alpha t λ², where λ is the Newton decrement. It stops when λ²/2 ≤ eps or after n steps.
func Damped(p Problem, x0 []float64, alpha, beta, eps float64, n int) Trace {
	x := append([]float64(nil), x0...)
	var tr Trace
	fx, g := p.F(x), p.Grad(x)
	tr.Evals++
	tr.record(fx, x, g)
	for k := 0; k < n; k++ {
		// region damped-newton
		d, lam2, _ := Direction(p.Hess(x), g) // solve the Newton system by Cholesky
		tr.Dec = append(tr.Dec, math.Sqrt(lam2))
		if lam2/2 <= eps { // the decrement bounds f(x) − f*: stop
			break
		}
		t := 1.0
		for p.F(axpy(x, t, d)) > fx-alpha*t*lam2 { // backtracking on the Newton step
			t *= beta
			tr.Evals++
		}
		x = axpy(x, t, d)
		// endregion
		fx, g = p.F(x), p.Grad(x)
		tr.Evals += 2
		tr.Steps = append(tr.Steps, t)
		tr.record(fx, x, g)
	}
	tr.X = x
	return tr
}

func matVec(A [][]float64, x []float64) []float64 {
	y := make([]float64, len(A))
	for i := range A {
		y[i] = convex.Dot(A[i], x)
	}
	return y
}

// Dogleg returns the dogleg step for the model g^T p + p^T B p / 2 in the ball of radius delta. If B is not
// positive definite it returns the Cauchy point.
func Dogleg(B [][]float64, g []float64, delta float64) []float64 {
	gn := convex.Norm2(g)
	gBg := convex.Dot(g, matVec(B, g))
	// region dogleg
	cauchy := func() []float64 { // the minimizer of the model along −g in the ball
		tau := 1.0
		if gBg > 0 {
			tau = math.Min(gn*gn*gn/(delta*gBg), 1)
		}
		return axpy(make([]float64, len(g)), -tau*delta/gn, g)
	}
	L, ok := Cholesky(B)
	if !ok {
		return cauchy()
	}
	minus := axpy(make([]float64, len(g)), -1, g)
	pB := CholSolve(L, minus) // the Newton step
	if convex.Norm2(pB) <= delta {
		return pB
	}
	pU := axpy(make([]float64, len(g)), -gn*gn/gBg, g) // the minimizer along −g
	if convex.Norm2(pU) >= delta {
		return cauchy()
	}
	// the point where the segment from pU to pB leaves the ball: |pU + s (pB − pU)| = delta
	dd := axpy(pB, -1, pU)
	a, b, c := convex.Dot(dd, dd), 2*convex.Dot(pU, dd), convex.Dot(pU, pU)-delta*delta
	s := (-b + math.Sqrt(b*b-4*a*c)) / (2 * a)
	return axpy(pU, s, dd)
	// endregion
}

// TrustRegion runs the dogleg trust region method with the Hessian as the model matrix, from x0 with the radius
// delta0 at most deltaMax. A step is accepted when the ratio of the actual to the predicted decrease exceeds eta.
// It stops when the norm of the gradient is below tol or after n steps.
func TrustRegion(p Problem, x0 []float64, delta0, deltaMax, eta, tol float64, n int) Trace {
	x := append([]float64(nil), x0...)
	var tr Trace
	fx, g := p.F(x), p.Grad(x)
	tr.Evals++
	tr.record(fx, x, g)
	delta := delta0
	for k := 0; k < n && convex.Norm2(g) >= tol; k++ {
		B := p.Hess(x)
		// region trust-region
		d := Dogleg(B, g, delta)
		pred := -(convex.Dot(g, d) + convex.Dot(d, matVec(B, d))/2) // the decrease of the model
		fy := p.F(axpy(x, 1, d))
		rho := (fx - fy) / pred // actual decrease over predicted decrease
		if rho < 0.25 {
			delta /= 4 // the model is poor: shrink the region
		} else if rho > 0.75 && math.Abs(convex.Norm2(d)-delta) < 1e-12*delta {
			delta = math.Min(2*delta, deltaMax) // good model and a step on the boundary: grow
		}
		if rho > eta {
			x, fx = axpy(x, 1, d), fy
			g = p.Grad(x)
		}
		// endregion
		tr.Evals++
		tr.Steps = append(tr.Steps, delta)
		tr.record(fx, x, g)
	}
	tr.X = x
	return tr
}

// Wolfe returns a step t that satisfies the strong Wolfe conditions φ(t) ≤ φ(0) + c1 t φ'(0) and
// |φ'(t)| ≤ c2 |φ'(0)| for φ(t) = f(x + t p), given φ'(0) < 0. It doubles a trial step from 1 until it brackets an
// acceptable step, then zooms in by bisection. It also returns the number of values of φ it used.
func Wolfe(phi func(t float64) (float64, float64), c1, c2 float64) (float64, int) {
	f0, d0 := phi(0)
	evals := 1
	// region wolfe-search
	zoom := func(lo, hi, flo float64) float64 { // an acceptable step lies between lo and hi
		for i := 0; i < 60; i++ {
			t := (lo + hi) / 2
			ft, dt := phi(t)
			evals++
			if ft > f0+c1*t*d0 || ft >= flo {
				hi = t // too long: the step is in [lo, t]
			} else {
				if math.Abs(dt) <= -c2*d0 {
					return t
				}
				if dt*(hi-lo) >= 0 {
					hi = lo
				}
				lo, flo = t, ft
			}
		}
		return lo
	}
	tPrev, fPrev := 0.0, f0
	for t := 1.0; ; t *= 2 {
		ft, dt := phi(t)
		evals++
		if ft > f0+c1*t*d0 || (tPrev > 0 && ft >= fPrev) {
			return zoom(tPrev, t, fPrev), evals // the sufficient decrease fails: bracketed
		}
		if math.Abs(dt) <= -c2*d0 {
			return t, evals // both conditions hold
		}
		if dt >= 0 {
			return zoom(t, tPrev, ft), evals // the slope turned positive: bracketed
		}
		tPrev, fPrev = t, ft
	}
	// endregion
}

func line(p gradient.Problem, x, d []float64) func(t float64) (float64, float64) {
	return func(t float64) (float64, float64) {
		y := axpy(x, t, d)
		return p.F(y), convex.Dot(p.Grad(y), d)
	}
}

// BFGS runs the BFGS method on the inverse Hessian from x0 with H_0 = I, scaled after the first step, and the
// strong Wolfe line search with c1 = 10⁻⁴ and c2 = 0.9. It stops when the norm of the gradient is below tol.
func BFGS(p gradient.Problem, x0 []float64, tol float64, n int) Trace {
	x := append([]float64(nil), x0...)
	dim := len(x)
	H := make([][]float64, dim)
	for i := range H {
		H[i] = make([]float64, dim)
		H[i][i] = 1
	}
	var tr Trace
	g := p.Grad(x)
	tr.record(p.F(x), x, g)
	for k := 0; k < n && convex.Norm2(g) >= tol; k++ {
		d := axpy(make([]float64, dim), -1, matVec(H, g))
		t, ev := Wolfe(line(p, x, d), 1e-4, 0.9)
		tr.Evals += ev
		s := axpy(make([]float64, dim), t, d)
		x = axpy(x, 1, s)
		gn := p.Grad(x)
		y := axpy(gn, -1, g)
		g = gn
		// region bfgs
		sy := convex.Dot(s, y) // positive under the Wolfe conditions
		if k == 0 {
			for i := range H { // scale H_0 = I to the size of the Hessian along s
				H[i][i] = sy / convex.Dot(y, y)
			}
		}
		sigma, Hy := 1/sy, matVec(H, y)
		c := sigma*sigma*convex.Dot(y, Hy) + sigma
		for i := range H { // H = (I − σ s yᵀ) H (I − σ y sᵀ) + σ s sᵀ
			for j := range H {
				H[i][j] += -sigma*(Hy[i]*s[j]+s[i]*Hy[j]) + c*s[i]*s[j]
			}
		}
		// endregion
		tr.Steps = append(tr.Steps, t)
		tr.record(p.F(x), x, g)
	}
	tr.X = x
	return tr
}

// TwoLoop returns H g for the L-BFGS matrix H of the pairs (S[i], Y[i]), oldest first, with H_0 = γ I and
// γ = s^T y / y^T y of the newest pair.
func TwoLoop(g []float64, S, Y [][]float64) []float64 {
	// region two-loop
	q := append([]float64(nil), g...)
	m := len(S)
	a := make([]float64, m)
	for i := m - 1; i >= 0; i-- { // newest pair first
		a[i] = convex.Dot(S[i], q) / convex.Dot(Y[i], S[i])
		q = axpy(q, -a[i], Y[i])
	}
	gamma := 1.0
	if m > 0 {
		gamma = convex.Dot(S[m-1], Y[m-1]) / convex.Dot(Y[m-1], Y[m-1])
	}
	r := axpy(make([]float64, len(q)), gamma, q) // r = H_0 q
	// oldest pair first
	for i := 0; i < m; i++ {
		b := convex.Dot(Y[i], r) / convex.Dot(Y[i], S[i])
		r = axpy(r, a[i]-b, S[i])
	}
	return r
	// endregion
}

// LBFGS runs L-BFGS with memory m from x0 with the strong Wolfe line search (c1 = 10⁻⁴, c2 = 0.9). It stops when
// the norm of the gradient is below tol or after n steps.
func LBFGS(p gradient.Problem, x0 []float64, m int, tol float64, n int) Trace {
	x := append([]float64(nil), x0...)
	var S, Y [][]float64
	var tr Trace
	g := p.Grad(x)
	tr.record(p.F(x), x, g)
	for k := 0; k < n && convex.Norm2(g) >= tol; k++ {
		d := axpy(make([]float64, len(x)), -1, TwoLoop(g, S, Y))
		t, ev := Wolfe(line(p, x, d), 1e-4, 0.9)
		tr.Evals += ev
		s := axpy(make([]float64, len(x)), t, d)
		x = axpy(x, 1, s)
		gn := p.Grad(x)
		S, Y = append(S, s), append(Y, axpy(gn, -1, g))
		if len(S) > m { // forget the oldest pair
			S, Y = S[1:], Y[1:]
		}
		g = gn
		tr.Steps = append(tr.Steps, t)
		tr.record(p.F(x), x, g)
	}
	tr.X = x
	return tr
}

// LSProblem is a nonlinear least squares problem f(x) = ‖r(x)‖²/2 with the residual r and its Jacobian J.
type LSProblem struct {
	R func(x []float64) []float64
	J func(x []float64) [][]float64
}

func half(r []float64) float64 { return convex.Dot(r, r) / 2 }

// LevenbergMarquardt runs n steps of the Levenberg-Marquardt method from x0: the step d solves
// (J^T J + λ I) d = −J^T r. A step that lowers f is taken and λ is divided by 10; otherwise λ is multiplied by 10.
// With lambda0 = 0 every step is a Gauss-Newton step and is taken.
func LevenbergMarquardt(p LSProblem, x0 []float64, lambda0 float64, n int) Trace {
	x := append([]float64(nil), x0...)
	var tr Trace
	r := p.R(x)
	lambda := lambda0
	for k := 0; ; k++ {
		J := p.J(x)
		g := make([]float64, len(x)) // the gradient J^T r
		A := make([][]float64, len(x))
		for i := range A {
			A[i] = make([]float64, len(x))
			for l := range J {
				g[i] += J[l][i] * r[l]
			}
		}
		tr.record(half(r), x, g)
		if k == n {
			break
		}
		// region gauss-newton
		for i := range A { // A = J^T J + λ I
			for j := range A {
				for l := range J {
					A[i][j] += J[l][i] * J[l][j]
				}
			}
			A[i][i] += lambda
		}
		L, ok := Cholesky(A)
		if !ok {
			break // J has dependent columns and λ = 0
		}
		d := CholSolve(L, axpy(make([]float64, len(g)), -1, g))
		y := axpy(x, 1, d)
		ry := p.R(y)
		if lambda0 == 0 || half(ry) < half(r) {
			x, r = y, ry // take the step
			lambda /= 10
		} else {
			lambda *= 10 // reject it and move toward a short gradient step
		}
		// endregion
		tr.Steps = append(tr.Steps, lambda)
	}
	tr.X = x
	return tr
}
