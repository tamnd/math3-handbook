package cg

import (
	"math"
	"testing"
)

func TestTwoByTwo(t *testing.T) {
	// two steps solve a 2 x 2 system exactly
	a := [][]float64{{4, 1}, {1, 3}}
	x, res := Solve(a, []float64{1, 2}, 0, 2, nil)
	if math.Abs(x[0]-1.0/11) > 1e-15 || math.Abs(x[1]-7.0/11) > 1e-15 {
		t.Fatal(x)
	}
	if len(res) != 3 || res[2] > 1e-15 {
		t.Fatal(res)
	}
}

// laplacian returns the second difference matrix tridiag(-1, 2, -1).
func laplacian(n int) [][]float64 {
	a := make([][]float64, n)
	for i := range a {
		a[i] = make([]float64, n)
		a[i][i] = 2
		if i > 0 {
			a[i][i-1] = -1
		}
		if i < n-1 {
			a[i][i+1] = -1
		}
	}
	return a
}

func TestBoundHolds(t *testing.T) {
	n := 50
	a := laplacian(n)
	xs := make([]float64, n)
	b := make([]float64, n)
	for i := range xs {
		xs[i] = math.Sin(float64(3*i)) + 1
	}
	for i := range a {
		b[i] = dot(a[i], xs)
	}
	h := math.Pi / float64(2*(n+1))
	kappa := math.Pow(math.Cos(h)/math.Sin(h), 2) // lambda_max / lambda_min
	e0 := ANorm(a, xs)
	steps := 0
	Solve(a, b, 1e-14, n, func(k int, x []float64) {
		e := make([]float64, n)
		for i := range e {
			e[i] = x[i] - xs[i]
		}
		if r := ANorm(a, e) / e0; r > Bound(kappa, k)*(1+1e-9) {
			t.Fatalf("step %d: %g above the bound %g", k, r, Bound(kappa, k))
		}
		steps = k
	})
	if steps > n {
		t.Fatalf("%d steps", steps)
	}
}
