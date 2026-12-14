package lu

import (
	"math"
	"math/rand"
	"testing"
)

func near(a, b Matrix, tol float64) bool {
	for i := range a {
		for j := range a[i] {
			if math.Abs(a[i][j]-b[i][j]) > tol {
				return false
			}
		}
	}
	return true
}

func mul(a, b Matrix) Matrix {
	n := len(a)
	c := make(Matrix, n)
	for i := range c {
		c[i] = make([]float64, len(b[0]))
		for k := range b {
			for j := range c[i] {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

// The example of Section 3.7.
func TestFactorExample(t *testing.T) {
	a := Matrix{{2, 1, 1}, {4, -6, 0}, {-2, 7, 2}}
	l, u, err := Factor(a)
	if err != nil {
		t.Fatal(err)
	}
	if !near(l, Matrix{{1, 0, 0}, {2, 1, 0}, {-1, -1, 1}}, 0) {
		t.Fatalf("L = %v", l)
	}
	if !near(u, Matrix{{2, 1, 1}, {0, -8, -2}, {0, 0, 1}}, 0) {
		t.Fatalf("U = %v", u)
	}
	x, err := Solve(l, u, []float64{5, -2, 9})
	if err != nil || math.Abs(x[0]-1) > 1e-12 || math.Abs(x[1]-1) > 1e-12 || math.Abs(x[2]-2) > 1e-12 {
		t.Fatalf("x = %v, %v", x, err)
	}
}

// A zero pivot stops Factor, and a row exchange repairs it.
func TestFactorZeroPivot(t *testing.T) {
	a := Matrix{{0, 1}, {1, 1}}
	if _, _, err := Factor(a); err != ErrZeroPivot {
		t.Fatalf("err = %v", err)
	}
	perm, l, u, err := FactorPivot(a)
	if err != nil || perm[0] != 1 || perm[1] != 0 {
		t.Fatalf("perm = %v, %v", perm, err)
	}
	pa := Matrix{a[perm[0]], a[perm[1]]}
	if !near(mul(l, u), pa, 0) {
		t.Fatal("PA != LU")
	}
	if _, _, _, err := FactorPivot(Matrix{{1, 2}, {2, 4}}); err != ErrZeroPivot {
		t.Fatalf("singular: err = %v", err)
	}
}

// PA = LU, |l_ij| <= 1 and the solve agree on random matrices.
func TestFactorPivotRandom(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for _, n := range []int{1, 2, 5, 20, 50} {
		a := make(Matrix, n)
		for i := range a {
			a[i] = make([]float64, n)
			for j := range a[i] {
				a[i][j] = r.Float64()*2 - 1
			}
		}
		perm, l, u, err := FactorPivot(a)
		if err != nil {
			t.Fatal(err)
		}
		pa := make(Matrix, n)
		for i, p := range perm {
			pa[i] = a[p]
			for j := range l[i] {
				if j > i && (l[i][j] != 0 || u[j][i] != 0) {
					t.Fatal("not triangular")
				}
				if math.Abs(l[i][j]) > 1 {
					t.Fatal("multiplier above 1")
				}
			}
		}
		if !near(mul(l, u), pa, 1e-12) {
			t.Fatalf("PA != LU for n = %d", n)
		}
		want := make([]float64, n)
		b := make([]float64, n)
		for i := range want {
			want[i] = float64(i + 1)
		}
		for i := range b {
			for j := range want {
				b[i] += a[i][j] * want[j]
			}
		}
		x, _ := SolvePivot(perm, l, u, b)
		for i := range x {
			if math.Abs(x[i]-want[i]) > 1e-8 {
				t.Fatalf("x = %v", x)
			}
		}
	}
}

// The second-difference matrix: L and U are bidiagonal (fig:lu-pattern).
func TestSecondDifference(t *testing.T) {
	n := 8
	a := make(Matrix, n)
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
	l, u, err := Factor(a)
	if err != nil {
		t.Fatal(err)
	}
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			if (i-j > 1 && l[i][j] != 0) || (j-i > 1 && u[i][j] != 0) {
				t.Fatalf("fill-in at %d, %d", i, j)
			}
		}
		// pivot i is (i+2)/(i+1) and multiplier i is -i/(i+1), counting from 1
		k := float64(i + 1)
		if math.Abs(u[i][i]-(k+1)/k) > 1e-12 {
			t.Fatalf("pivot %d = %g", i, u[i][i])
		}
		if i > 0 && math.Abs(l[i][i-1]+(k-1)/k) > 1e-12 {
			t.Fatalf("multiplier %d = %g", i, l[i][i-1])
		}
	}
}
