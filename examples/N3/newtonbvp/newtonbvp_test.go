package newtonbvp

import (
	"math"
	"testing"
)

func TestSolveTridiag(t *testing.T) {
	// The matrix tridiag(-1, 2, -1) of size 4 and the right side chosen so
	// that the solution is (1, 2, 3, 4).
	a := []float64{0, -1, -1, -1}
	b := []float64{2, 2, 2, 2}
	c := []float64{-1, -1, -1, 0}
	d := []float64{0, 0, 0, 5}
	x, err := SolveTridiag(a, b, c, d)
	if err != nil {
		t.Fatal(err)
	}
	for i, want := range []float64{1, 2, 3, 4} {
		if math.Abs(x[i]-want) > 1e-12 {
			t.Errorf("x[%d] = %g, want %g", i, x[i], want)
		}
	}
	if _, err := SolveTridiag([]float64{0}, []float64{0}, []float64{0}, []float64{1}); err != ErrPivot {
		t.Errorf("zero pivot: got %v", err)
	}
}

func TestLowerSolution(t *testing.T) {
	n := 99
	r, err := Newton(1, make([]float64, n), 1e-13, 20)
	if err != nil {
		t.Fatal(err)
	}
	if len(r.Steps) > 6 {
		t.Errorf("took %d steps", len(r.Steps))
	}
	theta := Theta(1, 0, 4)
	if math.Abs(theta-1.5171646) > 1e-6 {
		t.Errorf("theta = %.8f", theta)
	}
	x := Grid(n)
	worst := 0.0
	for i := range x {
		worst = math.Max(worst, math.Abs(r.U[i]-Exact(theta, x[i])))
	}
	// The second difference has an error of order h^2 = 1e-4.
	if worst > 1e-5 {
		t.Errorf("grid error %g", worst)
	}
	if math.Abs(r.U[49]-0.1405) > 1e-3 {
		t.Errorf("u(1/2) = %g", r.U[49])
	}
	t.Logf("steps %v", r.Steps)
	t.Logf("residuals %v", r.Res)
	t.Logf("grid error %.3e, u(1/2) = %.6f", worst, r.U[49])
}

func TestQuadratic(t *testing.T) {
	n := 99
	r, err := Newton(1, make([]float64, n), 1e-14, 20)
	if err != nil {
		t.Fatal(err)
	}
	// The step s_k is close to the error of u_k, so s_{k+1}/s_k^2 stays
	// bounded while the steps fall.
	for k := 0; k+1 < len(r.Steps) && r.Steps[k+1] > 1e-12; k++ {
		q := r.Steps[k+1] / (r.Steps[k] * r.Steps[k])
		t.Logf("k = %d: s_k = %.3e, s_{k+1}/s_k^2 = %.3f", k, r.Steps[k], q)
		if q > 2 {
			t.Errorf("ratio %g at k = %d", q, k)
		}
	}
}

func TestUpperSolution(t *testing.T) {
	n := 199
	x := Grid(n)
	u0 := make([]float64, n)
	for i := range x {
		u0[i] = 16 * x[i] * (1 - x[i])
	}
	r, err := Newton(1, u0, 1e-12, 50)
	if err != nil {
		t.Fatal(err)
	}
	theta := Theta(1, 4, 20)
	if math.Abs(theta-10.9387) > 1e-3 {
		t.Errorf("theta = %.6f", theta)
	}
	mid := r.U[99]
	want := Exact(theta, 0.5)
	if math.Abs(mid-want) > 0.02 {
		t.Errorf("upper u(1/2) = %g, want about %g", mid, want)
	}
	t.Logf("upper: %d steps, u(1/2) = %.4f, exact %.4f", len(r.Steps), mid, want)
	t.Logf("steps %v", r.Steps)
}

func TestNoSolution(t *testing.T) {
	// For lambda above about 3.5138 the problem has no solution, and the
	// iterates do not settle.
	_, err := Newton(4, make([]float64, 99), 1e-12, 30)
	if err == nil {
		t.Errorf("expected no convergence for lambda = 4")
	}
}
