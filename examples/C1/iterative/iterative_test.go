package iterative

import (
	"math"
	"math/rand"
	"testing"
)

func TestKnownSolution(t *testing.T) {
	g := Grid{M: 20}
	b, u := model(g)
	if e := maxErr(CG(g.Op(), b, 1e-12, 1000).X, u); e > 1e-10 {
		t.Errorf("CG error %g", e)
	}
	if e := maxErr(g.SOR(b, g.OptimalOmega(), 1e-12, 1000).X, u); e > 1e-10 {
		t.Errorf("SOR error %g", e)
	}
}

// model returns the right side b = A u for the grid function u = sin(pi x) sin(pi y) (times x), and u itself, so
// that the exact solution of the discrete system is known.
func model(g Grid) (b, u []float64) {
	m, h := g.M, g.H()
	u = make([]float64, g.N())
	for i := 0; i < m; i++ {
		for j := 0; j < m; j++ {
			x, y := float64(j+1)*h, float64(i+1)*h
			u[i*m+j] = x * math.Sin(math.Pi*x) * math.Sin(math.Pi*y)
		}
	}
	b = make([]float64, g.N())
	g.Apply(u, b)
	return b, u
}

// ones returns the right side of the model problem with f = 1: b_k = 1 for every unknown.
func ones(g Grid) []float64 {
	b := make([]float64, g.N())
	for i := range b {
		b[i] = 1
	}
	return b
}

func maxErr(x, u []float64) float64 {
	e, s := 0.0, 0.0
	for i := range x {
		e = math.Max(e, math.Abs(x[i]-u[i]))
		s = math.Max(s, math.Abs(u[i]))
	}
	return e / s
}

func TestApplySymmetric(t *testing.T) {
	g := Grid{M: 7}
	r := rand.New(rand.NewSource(1))
	x, y := make([]float64, g.N()), make([]float64, g.N())
	for i := range x {
		x[i], y[i] = r.NormFloat64(), r.NormFloat64()
	}
	ax, ay := make([]float64, g.N()), make([]float64, g.N())
	g.Apply(x, ax)
	g.Apply(y, ay)
	if d := math.Abs(dot(ax, y) - dot(x, ay)); d > 1e-10*math.Abs(dot(ax, y)) {
		t.Fatalf("A is not symmetric: %g", d)
	}
	if dot(x, ax) <= 0 {
		t.Fatal("x^T A x <= 0")
	}
}

func TestEigenvector(t *testing.T) {
	// The grid function sin(k pi x) sin(l pi y) is an eigenvector with the eigenvalue
	// (4/h^2)(sin^2(k pi h/2) + sin^2(l pi h/2)).
	g := Grid{M: 9}
	m, h := g.M, g.H()
	for _, kl := range [][2]int{{1, 1}, {2, 5}, {9, 9}} {
		v := make([]float64, g.N())
		for i := 0; i < m; i++ {
			for j := 0; j < m; j++ {
				v[i*m+j] = math.Sin(float64(kl[0]*(j+1))*math.Pi*h) * math.Sin(float64(kl[1]*(i+1))*math.Pi*h)
			}
		}
		lam := 4 / (h * h) * (math.Pow(math.Sin(float64(kl[0])*math.Pi*h/2), 2) +
			math.Pow(math.Sin(float64(kl[1])*math.Pi*h/2), 2))
		av := make([]float64, g.N())
		g.Apply(v, av)
		for i := range v {
			if math.Abs(av[i]-lam*v[i]) > 1e-9*lam {
				t.Fatalf("mode %v: (Av)_%d = %g, lambda v = %g", kl, i, av[i], lam*v[i])
			}
		}
	}
}

func TestSolversReachTolerance(t *testing.T) {
	g := Grid{M: 16}
	b := ones(g)
	const tol = 1e-8
	A := g.Op()
	u := CG(A, b, 1e-14, 1000).X
	h2 := g.H() * g.H()
	diag := make([]float64, g.N())
	for i := range diag {
		diag[i] = 4 / h2
	}
	runs := map[string]Result{
		"Jacobi":       g.Jacobi(b, tol, 5000),
		"Gauss-Seidel": g.GaussSeidel(b, tol, 5000),
		"SOR":          g.SOR(b, g.OptimalOmega(), tol, 5000),
		"steepest":     Steepest(A, b, tol, 5000),
		"CG":           CG(A, b, tol, 5000),
		"PCG Jacobi":   PCG(A, JacobiPrecond(diag), b, tol, 5000),
		"PCG IC(0)":    PCG(A, g.IC0(), b, tol, 5000),
	}
	for name, r := range runs {
		if r.Res[r.Steps] > tol {
			t.Errorf("%s: residual %g after %d steps", name, r.Res[r.Steps], r.Steps)
		}
		// kappa is about 116 here, so the error is below kappa times the residual.
		if e := maxErr(r.X, u); e > 200*tol {
			t.Errorf("%s: error %g", name, e)
		}
		t.Logf("m = 16, %-12s %5d steps", name, r.Steps)
	}
	if runs["CG"].Steps != runs["PCG Jacobi"].Steps {
		t.Errorf("a constant diagonal should not change CG: %d and %d steps", runs["CG"].Steps, runs["PCG Jacobi"].Steps)
	}
	if runs["PCG IC(0)"].Steps >= runs["CG"].Steps {
		t.Errorf("IC(0) did not help: %d against %d steps", runs["PCG IC(0)"].Steps, runs["CG"].Steps)
	}
	if !(runs["SOR"].Steps < runs["Gauss-Seidel"].Steps && runs["Gauss-Seidel"].Steps < runs["Jacobi"].Steps) {
		t.Error("expected SOR < Gauss-Seidel < Jacobi in steps")
	}
}

// rate returns the mean factor of the residual per step from step k0 to step k1.
func rate(r Result, k0, k1 int) float64 {
	return math.Pow(r.Res[k1]/r.Res[k0], 1/float64(k1-k0))
}

func TestRates(t *testing.T) {
	g := Grid{M: 15}
	b := ones(g)
	c := math.Cos(math.Pi * g.H())
	j := g.Jacobi(b, 0, 600)
	if r := rate(j, 400, 600); math.Abs(r-c) > 1e-3 {
		t.Errorf("Jacobi rate %.6f, cos(pi h) = %.6f", r, c)
	}
	gs := g.GaussSeidel(b, 0, 300)
	if r := rate(gs, 200, 300); math.Abs(r-c*c) > 1e-3 {
		t.Errorf("Gauss-Seidel rate %.6f, cos^2(pi h) = %.6f", r, c*c)
	}
	w := g.OptimalOmega()
	s := g.SOR(b, w, 0, 60)
	if r := rate(s, 30, 60); math.Abs(r-(w-1)) > 0.05 {
		t.Errorf("SOR rate %.4f, omega - 1 = %.4f", r, w-1)
	}
	t.Logf("h = 1/16: Jacobi %.5f (%.5f), Gauss-Seidel %.5f (%.5f), SOR %.4f (%.4f)",
		rate(j, 400, 600), c, rate(gs, 200, 300), c*c, rate(s, 30, 60), w-1)
}

func TestCGFiniteTermination(t *testing.T) {
	// A random symmetric positive definite matrix of order 8 with condition number about 10: CG reaches
	// rounding level by step n.
	const n = 8
	r := rand.New(rand.NewSource(3))
	B := make([][]float64, n)
	for i := range B {
		B[i] = make([]float64, n)
		for j := range B[i] {
			B[i][j] = r.NormFloat64()
		}
	}
	A := make([][]float64, n)
	for i := range A {
		A[i] = make([]float64, n)
		for j := range A[i] {
			for k := 0; k < n; k++ {
				A[i][j] += B[i][k] * B[j][k] / n
			}
		}
		A[i][i] += 1
	}
	b := make([]float64, n)
	for i := range b {
		b[i] = r.NormFloat64()
	}
	res := CG(Dense(A), b, 1e-13, n)
	if res.Res[res.Steps] > 1e-13 {
		t.Fatalf("residual %g after %d steps", res.Res[res.Steps], res.Steps)
	}
	if res.Steps > n {
		t.Fatalf("%d steps", res.Steps)
	}
	// A matrix with 3 distinct eigenvalues needs 3 steps.
	D := make([][]float64, 30)
	b = make([]float64, 30)
	for i := range D {
		D[i] = make([]float64, 30)
		D[i][i] = float64(1 + i%3)
		b[i] = 1
	}
	if res := CG(Dense(D), b, 1e-14, 30); res.Steps != 3 {
		t.Errorf("3 distinct eigenvalues: %d steps", res.Steps)
	}
}

func TestIC0Symmetric(t *testing.T) {
	g := Grid{M: 6}
	M := g.IC0()
	r := rand.New(rand.NewSource(2))
	x, y := make([]float64, g.N()), make([]float64, g.N())
	for i := range x {
		x[i], y[i] = r.NormFloat64(), r.NormFloat64()
	}
	mx, my := make([]float64, g.N()), make([]float64, g.N())
	M(x, mx)
	M(y, my)
	if d := math.Abs(dot(mx, y) - dot(x, my)); d > 1e-12*math.Abs(dot(mx, y)) {
		t.Fatalf("M^{-1} is not symmetric: %g", d)
	}
}

func TestCounts(t *testing.T) {
	if testing.Short() {
		t.Skip()
	}
	// The iteration counts of the exercise on the model problem, for the record.
	for _, m := range []int{16, 32, 64, 128} {
		g := Grid{M: m}
		b := ones(g)
		cg := CG(g.Op(), b, 1e-8, 10000)
		pcg := PCG(g.Op(), g.IC0(), b, 1e-8, 10000)
		sor := g.SOR(b, g.OptimalOmega(), 1e-8, 10000)
		t.Logf("m = %3d: SOR %4d, CG %4d, PCG IC(0) %4d", m, sor.Steps, cg.Steps, pcg.Steps)
		if pcg.Steps >= cg.Steps {
			t.Errorf("m = %d: IC(0) did not help", m)
		}
	}
}
