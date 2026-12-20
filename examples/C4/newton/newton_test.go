package newton

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C4/convex"
	"github.com/tamnd/math3-handbook/examples/C4/gradient"
)

// From x_0 = 0.5 the errors 1 − x_k of Newton's method on x − log x are 0.25, 0.0625, 0.0039, 1.5 · 10⁻⁵: each is
// the square of the one before.
func TestXMinusLog(t *testing.T) {
	tr := Pure(XMinusLog(), []float64{0.5}, 5)
	want := 0.5
	for k, x := range tr.Path {
		if e := 1 - x[0]; math.Abs(e-want) > 1e-15 {
			t.Errorf("k = %d: error %g, want %g", k, e, want)
		}
		want *= want
	}
}

func dist11(x []float64) float64 { return math.Hypot(x[0]-1, x[1]-1) }

// From (−1.2, 1), Newton's method with backtracking, BFGS and the dogleg trust region reach the minimizer (1, 1)
// of Rosenbrock's function to 10⁻⁸. To bring the norm of the gradient below 10⁻⁸, damped Newton takes 21 steps,
// the trust region 24, BFGS 33 and gradient descent with backtracking 19435.
func TestRosenbrock(t *testing.T) {
	p := Rosenbrock()
	x0 := []float64{-1.2, 1}
	nt := Damped(p, x0, 1e-4, 0.5, 1e-20, 200)
	bf := BFGS(p.First(), x0, 1e-10, 500)
	tr := TrustRegion(p, x0, 1, 10, 0.1, 1e-10, 500)
	for name, x := range map[string][]float64{"Newton": nt.X, "BFGS": bf.X, "trust region": tr.X} {
		if d := dist11(x); d > 1e-8 {
			t.Errorf("%s: distance %g to (1, 1)", name, d)
		}
	}
	gd := gradient.Backtracking(p.First(), x0, 1, 0.5, 1e-4, 20000)
	got := []int{gradient.FirstBelow(nt.G, 1e-8), gradient.FirstBelow(tr.G, 1e-8), gradient.FirstBelow(bf.G, 1e-8),
		gradient.FirstBelow(gd.G, 1e-8)}
	if want := []int{21, 24, 33, 19435}; !equal(got, want) {
		t.Errorf("counts (Newton, trust region, BFGS, gradient descent) %v, want %v", got, want)
	}
	if nt.Steps[0] != 1 || nt.Steps[1] != 0.125 {
		t.Errorf("first steps of damped Newton %v, want 1 and 0.125", nt.Steps[:2])
	}
	t.Logf("damped Newton: %d steps, %d values of f; BFGS: %d steps, %d values", len(nt.Steps), nt.Evals,
		len(bf.Steps), bf.Evals)
}

func equal(a, b []int) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if a[i] != b[i] {
			return false
		}
	}
	return true
}

// Pure Newton from (−1.2, 1) is not a descent method: f goes from 24.2 to 4.73 and then up to about 1412 at
// (0.763, −3.175), yet x_6 is within 10⁻⁸ of (1, 1).
func TestPureRosenbrock(t *testing.T) {
	tr := Pure(Rosenbrock(), []float64{-1.2, 1}, 6)
	if tr.F[2] < 1400 || tr.F[2] > 1420 || tr.F[2] < tr.F[0] {
		t.Errorf("f(x_2) = %g, want about 1412", tr.F[2])
	}
	if d := dist11(tr.X); d > 1e-8 {
		t.Errorf("x_6 = %v, distance %g to (1, 1)", tr.X, d)
	}
	t.Logf("f: %v, x_2 = %v", tr.F, tr.Path[2])
}

// Damped Newton on LSE3 from (10, 2): three damped steps (t < 1), then full steps t = 1 in which the decrement
// at least squares: λ_{k+1} ≤ λ_k². Pure Newton from (6, 6) jumps to a point with |x| > 10⁶.
func TestDampedPhases(t *testing.T) {
	tr := Damped(LSE3(), []float64{10, 2}, 0.25, 0.5, 1e-18, 50)
	for k, s := range tr.Steps {
		if (k < 3) != (s < 1) {
			t.Errorf("step %d is %g", k, s)
		}
	}
	for k := 3; k+1 < len(tr.Dec); k++ {
		if tr.Dec[k+1] > tr.Dec[k]*tr.Dec[k] {
			t.Errorf("λ_%d = %g > λ_%d² = %g", k+1, tr.Dec[k+1], k, tr.Dec[k]*tr.Dec[k])
		}
	}
	if math.Abs(tr.F[len(tr.F)-1]-math.Log(3)) > 1e-15 {
		t.Errorf("f = %v, want log 3", tr.F[len(tr.F)-1])
	}
	t.Logf("steps %v, decrements %.4g", tr.Steps, tr.Dec)
	pu := Pure(LSE3(), []float64{6, 6}, 1)
	if math.Abs(pu.X[0])+math.Abs(pu.X[1]) < 1e6 {
		t.Errorf("pure Newton from (6, 6) went to %v", pu.X)
	}
}

// At (0.3, 1) the function x⁴/4 − x²/2 + y²/2 has the Hessian diag(−0.73, 1). Direction shifts it by τ = 1 and
// returns a descent direction.
func TestIndefinite(t *testing.T) {
	x, y := 0.3, 1.0
	g := []float64{x*x*x - x, y}
	H := [][]float64{{3*x*x - 1, 0}, {0, 1}}
	p, _, tau := Direction(H, g)
	if tau != 1 || convex.Dot(g, p) >= 0 {
		t.Errorf("tau = %g, g^T p = %g", tau, convex.Dot(g, p))
	}
}

// Four points on the circle with center (1, 2) and radius 3: Gauss-Newton from (0, 0, 1) recovers the circle.
func TestCircle(t *testing.T) {
	px, py := []float64{4, 1, -2, 1 + 3*math.Cos(1)}, []float64{2, 5, 2, 2 + 3*math.Sin(1)}
	tr := LevenbergMarquardt(CircleFit(px, py), []float64{0, 0, 1}, 0, 20)
	if math.Abs(tr.X[0]-1)+math.Abs(tr.X[1]-2)+math.Abs(tr.X[2]-3) > 1e-10 {
		t.Errorf("circle %v, want (1, 2, 3)", tr.X)
	}
	t.Logf("f: %.4g", tr.F[:8])
}

// The data y_i = 2 e^{−t_i/2} + noise_i, t_i = 0, ..., 9. From (1, 0) Gauss-Newton and Levenberg-Marquardt reach
// the same fit (2.0226, −0.50266); from (1, −1) Gauss-Newton breaks down and Levenberg-Marquardt reaches it.
func TestExpFit(t *testing.T) {
	ts := []float64{0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
	noise := []float64{0.03, -0.02, 0.04, -0.01, 0.02, -0.03, 0.01, 0.0, -0.02, 0.01}
	y := make([]float64, len(ts))
	for i := range ts {
		y[i] = 2*math.Exp(-0.5*ts[i]) + noise[i]
	}
	near := func(x []float64) bool { return math.Abs(x[0]-2.02261179) < 1e-7 && math.Abs(x[1]+0.50265704) < 1e-7 }
	gn := LevenbergMarquardt(ExpFit(ts, y), []float64{1, 0}, 0, 12)
	lm := LevenbergMarquardt(ExpFit(ts, y), []float64{1, 0}, 1e-3, 30)
	if !near(gn.X) || !near(lm.X) {
		t.Errorf("from (1, 0): GN %v, LM %v", gn.X, lm.X)
	}
	if f := gn.F[len(gn.F)-1]; math.Abs(f-0.00212862354) > 1e-11 {
		t.Errorf("f = %.12g", f)
	}
	gn = LevenbergMarquardt(ExpFit(ts, y), []float64{1, -1}, 0, 12)
	lm = LevenbergMarquardt(ExpFit(ts, y), []float64{1, -1}, 1e-3, 30)
	if near(gn.X) || !near(lm.X) {
		t.Errorf("from (1, -1): GN %v, LM %v", gn.X, lm.X)
	}
	t.Logf("from (1, -1): GN %v, LM %v", gn.X, lm.X)
	lm = LevenbergMarquardt(ExpFit(ts, y), []float64{3, 0.5}, 1e-3, 80)
	t.Logf("from (3, 0.5): LM %v, f %.6g", lm.X, lm.F[len(lm.F)-1])
}

// The two-loop recursion gives the same vector as the BFGS updates of H_0 = γ I by the stored pairs.
func TestTwoLoop(t *testing.T) {
	S := [][]float64{{1, 0, 0.5}, {0.2, 1, -0.3}, {0.1, -0.4, 1}}
	A := [][]float64{{4, 1, 0}, {1, 3, 0.5}, {0, 0.5, 2}}
	var Y [][]float64
	for _, s := range S {
		Y = append(Y, matVec(A, s))
	}
	g := []float64{1, -2, 0.5}
	got := TwoLoop(g, S, Y)
	gamma := convex.Dot(S[2], Y[2]) / convex.Dot(Y[2], Y[2])
	H := [][]float64{{gamma, 0, 0}, {0, gamma, 0}, {0, 0, gamma}}
	for i := range S {
		s, y := S[i], Y[i]
		sigma, Hy := 1/convex.Dot(s, y), matVec(H, y)
		c := sigma*sigma*convex.Dot(y, Hy) + sigma
		for a := range H {
			for b := range H {
				H[a][b] += -sigma*(Hy[a]*s[b]+s[a]*Hy[b]) + c*s[a]*s[b]
			}
		}
	}
	want := matVec(H, g)
	for i := range want {
		if math.Abs(got[i]-want[i]) > 1e-12 {
			t.Errorf("component %d: %g, want %g", i, got[i], want[i])
		}
	}
}

// Logistic regression with 2000 samples and 10 000 features, λ = 10⁻³, from w = 0 to ‖∇f‖ < 10⁻⁶: L-BFGS needs
// 74, 59 and 49 steps for m = 3, 10, 30, and gradient descent with backtracking 6988.
func TestLBFGSLogistic(t *testing.T) {
	p := Logistic(2000, 10000, 20, 1e-3, 1)
	x0 := make([]float64, 10000)
	var got []int
	for _, m := range []int{3, 10, 30} {
		tr := LBFGS(p, x0, m, 1e-6, 1000)
		if f := tr.F[len(tr.F)-1]; math.Abs(f-0.3039082522) > 1e-9 {
			t.Errorf("m = %d: f = %.10f", m, f)
		}
		got = append(got, len(tr.Steps))
		t.Logf("m = %d: %d steps, %d values of f and the gradient", m, len(tr.Steps), tr.Evals)
	}
	gd := gradient.Backtracking(p, x0, 1, 0.5, 1e-4, 7000)
	got = append(got, gradient.FirstBelow(gd.G, 1e-6))
	if want := []int{74, 59, 49, 6988}; !equal(got, want) {
		t.Errorf("steps (m = 3, 10, 30, gradient descent) %v, want %v", got, want)
	}
}

// The strong Wolfe search on Rosenbrock's function from (−1.2, 1) along −∇f returns a step that satisfies both
// conditions.
func TestWolfe(t *testing.T) {
	p := Rosenbrock().First()
	x := []float64{-1.2, 1}
	g := p.Grad(x)
	phi := line(p, x, []float64{-g[0], -g[1]})
	s, ev := Wolfe(phi, 1e-4, 0.9)
	f0, d0 := phi(0)
	fs, ds := phi(s)
	if fs > f0+1e-4*s*d0 || math.Abs(ds) > 0.9*math.Abs(d0) {
		t.Errorf("t = %g violates the strong Wolfe conditions", s)
	}
	t.Logf("t = %g after %d values, φ(0) = %g, φ(t) = %g, φ'(0) = %g, φ'(t) = %g", s, ev, f0, fs, d0, ds)
}
