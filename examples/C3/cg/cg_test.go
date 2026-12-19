package cg

import (
	"math"
	"testing"
)

func lcg(n int, seed uint64) []float64 {
	v := make([]float64, n)
	x := seed
	for i := range v {
		x = (1103515245*x + 12345) % (1 << 31)
		v[i] = float64(x)/float64(1<<31) - 0.5
	}
	return v
}

func sub(x, y []float64) []float64 {
	z := make([]float64, len(x))
	for i := range x {
		z[i] = x[i] - y[i]
	}
	return z
}

// TestTwoByTwo: two steps of CG on the matrix with rows (4, 1) and (1, 3) and b = (1, 2) give (1/11, 7/11).
func TestTwoByTwo(t *testing.T) {
	A := func(x []float64) []float64 { return []float64{4*x[0] + x[1], x[0] + 3*x[1]} }
	x, alpha, _ := CG(A, []float64{1, 2}, 2, 0, nil)
	if math.Abs(x[0]-1.0/11) > 1e-15 || math.Abs(x[1]-7.0/11) > 1e-15 {
		t.Fatalf("x = %v", x)
	}
	if math.Abs(alpha[0]-5.0/20) > 1e-15 {
		t.Fatalf("alpha_0 = %v", alpha[0])
	}
	if math.Abs(Sigma(100)-9.0/11) > 1e-15 {
		t.Fatalf("sigma = %v", Sigma(100))
	}
}

// TestSteps: for kappa = 100 and eps = 1e-6 the simple rule asks for 80 steps, and 2 sigma^k <= eps from 73.
func TestSteps(t *testing.T) {
	if s, b := Steps(100, 1e-6), BoundSteps(100, 1e-6); s != 80 || b != 73 {
		t.Fatalf("steps %d, bound steps %d", s, b)
	}
	if 2*math.Pow(Sigma(100), 72) <= 1e-6 || 2*math.Pow(Sigma(100), 73) > 1e-6 {
		t.Fatal("73 is not the least k")
	}
	// 1/T_k((kappa+1)/(kappa-1)) from the cosh form
	g := 101.0 / 99
	for k := 1; k <= 20; k++ {
		if r := ChebyshevBound(100, k) * math.Cosh(float64(k)*math.Acosh(g)); math.Abs(r-1) > 1e-12 {
			t.Fatalf("k = %d: %v", k, r)
		}
	}
}

// TestModel: on the 5-point matrix with the right side from the generator, the energy norm of the error stays
// under the Chebyshev bound at each step, and falls below 1e-6 at step 42, 83 and 166 for the grids of 15, 31
// and 63, while 2 sigma^k <= 1e-6 needs 74, 148 and 296 steps.
func TestModel(t *testing.T) {
	want := map[int][2]int{15: {42, 74}, 31: {83, 148}, 63: {166, 296}}
	for _, m := range []int{15, 31, 63} {
		A := Poisson(m)
		b := lcg(m*m, 1)
		xs := PoissonSolve(m, b)
		if r := norm(sub(A(xs), b)); r > 1e-12 {
			t.Fatalf("m = %d: direct residual %v", m, r)
		}
		kappa := PoissonKappa(m)
		e0 := EnergyNorm(A, xs)
		first := -1
		CG(A, b, 400, 1e-13, func(k int, x []float64) {
			e := EnergyNorm(A, sub(xs, x)) / e0
			if e > 1e-11 && e > ChebyshevBound(kappa, k) {
				t.Errorf("m = %d, k = %d: %v above the bound", m, k, e)
			}
			if first < 0 && e < 1e-6 {
				first = k
			}
		})
		if first != want[m][0] || BoundSteps(kappa, 1e-6) != want[m][1] {
			t.Errorf("m = %d: below 1e-6 at %d, bound %d", m, first, BoundSteps(kappa, 1e-6))
		}
		t.Logf("m = %d: kappa %.1f, sigma %.4f, below 1e-6 at %d, bound %d", m, kappa, Sigma(kappa), first,
			BoundSteps(kappa, 1e-6))
	}
}

// TestEstimate: on the grid of 31, the estimate with delay 4 never exceeds the true energy norm of the error, and
// it is at least 0.59 times the error while the error is above 1e-10 times the first.
func TestEstimate(t *testing.T) {
	m := 31
	A := Poisson(m)
	b := lcg(m*m, 1)
	xs := PoissonSolve(m, b)
	var errs []float64
	_, alpha, rr := CG(A, b, 120, 0, func(k int, x []float64) { errs = append(errs, EnergyNorm(A, sub(xs, x))) })
	est := ErrorEstimate(alpha, rr, 4)
	e0 := errs[0]
	worst := 1.0
	for k, v := range est {
		if errs[k]/e0 < 1e-10 {
			break
		}
		if v > errs[k]*(1+1e-8) {
			t.Fatalf("k = %d: estimate %v above %v", k, v, errs[k])
		}
		worst = math.Min(worst, v/errs[k])
	}
	if worst < 0.59 || worst > 0.6 {
		t.Fatalf("worst ratio %v", worst)
	}
	t.Logf("worst ratio of estimate to error: %.3f", worst)
}

// TestLSQR: on a 60 by 30 matrix LSQR and CGLS give the same iterates up to rounding, and after 30 steps the
// least squares solution.
func TestLSQR(t *testing.T) {
	m, n := 60, 30
	M := make([][]float64, m)
	g := lcg(m*n, 7)
	for i := range M {
		M[i] = g[i*n : (i+1)*n]
	}
	A := func(x []float64) []float64 {
		y := make([]float64, m)
		for i := range M {
			y[i] = dot(M[i], x)
		}
		return y
	}
	At := func(y []float64) []float64 {
		x := make([]float64, n)
		for i := range M {
			axpy(y[i], M[i], x)
		}
		return x
	}
	b := lcg(m, 3)
	xc := CGLS(A, At, b, 30)
	xl := LSQR(A, At, b, 30)
	worst := 0.0
	for k := range xc {
		worst = math.Max(worst, norm(sub(xc[k], xl[k]))/norm(xl[k]))
	}
	if worst > 1e-9 {
		t.Fatalf("CGLS and LSQR differ by %v", worst)
	}
	if r := norm(At(sub(b, A(xl[29])))); r > 1e-8 {
		t.Fatalf("A^T r = %v", r)
	}
	t.Logf("largest relative difference of CGLS and LSQR: %.1e", worst)
}
