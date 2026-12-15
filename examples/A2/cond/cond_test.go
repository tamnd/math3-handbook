package cond

import (
	"math"
	"math/rand"
	"testing"
)

func TestSolveBoth(t *testing.T) {
	a := [][]float64{{2, 1, 1}, {4, -6, 0}, {-2, 7, 2}}
	lu, err := Factor(a)
	if err != nil {
		t.Fatal(err)
	}
	b := []float64{5, -2, 9}
	x, _ := lu.Solve(b)
	y, _ := lu.SolveT(b)
	for i := 0; i < 3; i++ {
		s, u := 0.0, 0.0
		for j := 0; j < 3; j++ {
			s += a[i][j] * x[j]
			u += a[j][i] * y[j]
		}
		if math.Abs(s-b[i]) > 1e-12 || math.Abs(u-b[i]) > 1e-12 {
			t.Fatalf("row %d: Ax = %v, A^T y = %v, b = %v", i, s, u, b[i])
		}
	}
	if _, err := Factor([][]float64{{1, 2}, {2, 4}}); err != ErrSingular {
		t.Fatal("want ErrSingular")
	}
}

func TestHagerExactOnSmall(t *testing.T) {
	a := [][]float64{{1, 1}, {1, 1.0001}}
	inv, _ := Inverse(a)
	exact := Norm1(a) * Norm1(inv)
	est, err := Cond1Estimate(a)
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(est-exact) > 1e-6*exact {
		t.Fatalf("estimate %v, exact %v", est, exact)
	}
	if math.Abs(exact-40004.0001) > 1e-3 {
		t.Fatalf("exact %v", exact)
	}
}

func TestHagerRandom(t *testing.T) {
	r := rand.New(rand.NewSource(13))
	worst, exactCount, total := 1.0, 0, 0
	for trial := 0; trial < 200; trial++ {
		n := 2 + r.Intn(9)
		a := make([][]float64, n)
		for i := range a {
			a[i] = make([]float64, n)
			for j := range a[i] {
				a[i][j] = r.NormFloat64()
			}
		}
		inv, err := Inverse(a)
		if err != nil {
			continue
		}
		lu, _ := Factor(a)
		est, solves, _ := lu.InvNorm1()
		exact := Norm1(inv)
		if est > exact*(1+1e-9) {
			t.Fatalf("estimate %v above the norm %v", est, exact)
		}
		if solves > 10 {
			t.Fatalf("%d solves", solves)
		}
		worst = math.Min(worst, est/exact)
		total++
		if est >= exact*(1-1e-9) {
			exactCount++
		}
	}
	if worst < 0.3 {
		t.Fatalf("worst ratio %v", worst)
	}
	t.Logf("exact in %d of %d random matrices, worst ratio %.3f", exactCount, total, worst)
}

func TestHilbert(t *testing.T) {
	for n := 2; n <= 10; n++ {
		h := Hilbert(n)
		inv, _ := Inverse(h)
		exact := Norm1(h) * Norm1(inv)
		est, _ := Cond1Estimate(h)
		if est < 0.99*exact {
			t.Fatalf("n = %d: estimate %v, exact %v", n, est, exact)
		}
		t.Logf("n = %2d  kappa_1 = %.3e  estimate = %.3e", n, exact, est)
	}
}
