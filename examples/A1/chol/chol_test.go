package chol

import (
	"errors"
	"math"
	"math/rand"
	"testing"
)

func near(a, b, tol float64) bool {
	return math.Abs(a-b) <= tol*math.Max(1, math.Abs(b))
}

func product(l Matrix) Matrix {
	n := len(l)
	p := make(Matrix, n)
	for i := range p {
		p[i] = make([]float64, n)
		for j := range p[i] {
			for k := 0; k < n; k++ {
				p[i][j] += l[i][k] * l[j][k]
			}
		}
	}
	return p
}

// The example of Section 12.5: A = [[4, 2, 2], [2, 5, 3], [2, 3, 6]] has
// L = [[2, 0, 0], [1, 2, 0], [1, 1, 2]].
func TestExample(t *testing.T) {
	a := Matrix{{4, 2, 2}, {2, 5, 3}, {2, 3, 6}}
	want := Matrix{{2, 0, 0}, {1, 2, 0}, {1, 1, 2}}
	l, err := Cholesky(a)
	if err != nil {
		t.Fatal(err)
	}
	for i := range want {
		for j := range want[i] {
			if !near(l[i][j], want[i][j], 1e-15) {
				t.Fatalf("L[%d][%d] = %v, want %v", i, j, l[i][j], want[i][j])
			}
		}
	}
	x := Solve(l, []float64{8, 10, 11}) // A (1, 1, 1) = (8, 10, 11)
	for i := range x {
		if !near(x[i], 1, 1e-14) {
			t.Fatalf("x = %v, want (1, 1, 1)", x)
		}
	}
}

// The second difference matrix K_3: the diagonal of L is sqrt(2),
// sqrt(3/2), sqrt(4/3), the square roots of the pivots 2, 3/2, 4/3.
func TestSecondDifference(t *testing.T) {
	l, err := Cholesky(Matrix{{2, -1, 0}, {-1, 2, -1}, {0, -1, 2}})
	if err != nil {
		t.Fatal(err)
	}
	for k, d := range []float64{2, 1.5, 4.0 / 3} {
		if !near(l[k][k]*l[k][k], d, 1e-15) {
			t.Fatalf("pivot %d = %v, want %v", k, l[k][k]*l[k][k], d)
		}
	}
}

// Matrices that are not positive definite stop at a pivot that is not
// positive: [[1, 2], [2, 1]] (pivot 1 - 4 = -3) and [[1, 1], [1, 1]] (0).
func TestNotPositive(t *testing.T) {
	for _, a := range []Matrix{{{1, 2}, {2, 1}}, {{1, 1}, {1, 1}}, {{-1}}} {
		if _, err := Cholesky(a); !errors.Is(err, ErrNotPositive) {
			t.Fatalf("Cholesky(%v): err = %v, want ErrNotPositive", a, err)
		}
	}
}

// A = R^T R + I for a random R of order 40 is positive definite; L L^T
// gives back A and Solve solves A x = b.
func TestRandom(t *testing.T) {
	r := rand.New(rand.NewSource(12))
	n := 40
	m := make(Matrix, n)
	for i := range m {
		m[i] = make([]float64, n)
		for j := range m[i] {
			m[i][j] = r.Float64()*2 - 1
		}
	}
	a := make(Matrix, n)
	for i := range a {
		a[i] = make([]float64, n)
		for j := range a[i] {
			for k := 0; k < n; k++ {
				a[i][j] += m[k][i] * m[k][j]
			}
		}
		a[i][i]++
	}
	l, err := Cholesky(a)
	if err != nil {
		t.Fatal(err)
	}
	p := product(l)
	want := make([]float64, n)
	b := make([]float64, n)
	for i := range a {
		want[i] = float64(i%5) - 2
		for j := range a[i] {
			if !near(p[i][j], a[i][j], 1e-12) {
				t.Fatalf("(L L^T)[%d][%d] = %v, want %v", i, j, p[i][j], a[i][j])
			}
		}
	}
	for i := range a {
		for j := range a[i] {
			b[i] += a[i][j] * want[j]
		}
	}
	x := Solve(l, b)
	for i := range x {
		if !near(x[i], want[i], 1e-10) {
			t.Fatalf("x[%d] = %v, want %v", i, x[i], want[i])
		}
	}
}

// Exercise exr:sym-cholesky-tridiagonal: the Cholesky factor of K_100 has
// l_kk = sqrt((k+1)/k), l_{k+1,k} = -sqrt(k/(k+1)) and zeros elsewhere.
func TestSecondDifference100(t *testing.T) {
	// region k100
	n := 100
	a := make(Matrix, n)
	for i := range a {
		a[i] = make([]float64, n)
		a[i][i] = 2
		if i > 0 {
			a[i][i-1], a[i-1][i] = -1, -1
		}
	}
	l, err := Cholesky(a)
	if err != nil {
		t.Fatal(err)
	}
	for i := range l {
		k := float64(i + 1) // rows and columns count from 1 in the text
		for j := range l[i] {
			want := 0.0
			switch {
			case j == i:
				want = math.Sqrt((k + 1) / k)
			case j == i-1:
				want = -math.Sqrt((k - 1) / k)
			}
			if !near(l[i][j], want, 1e-14) {
				t.Fatalf("L[%d][%d] = %v, want %v", i, j, l[i][j], want)
			}
		}
	}
	// endregion
}
