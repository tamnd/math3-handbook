package jacobi

import (
	"math"
	"math/rand"
	"sort"
	"testing"
)

func near(a, b, tol float64) bool {
	return math.Abs(a-b) <= tol*math.Max(1, math.Abs(b))
}

func sorted(x []float64) []float64 {
	y := append([]float64(nil), x...)
	sort.Float64s(y)
	return y
}

// check tests a = V diag(vals) V^T and V^T V = I.
func check(t *testing.T, a Matrix, vals []float64, v Matrix, tol float64) {
	t.Helper()
	n := len(a)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			s, g := 0.0, 0.0
			for k := 0; k < n; k++ {
				s += v[i][k] * vals[k] * v[j][k]
				g += v[k][i] * v[k][j]
			}
			if !near(s, a[i][j], tol) {
				t.Fatalf("(V L V^T)[%d][%d] = %v, want %v", i, j, s, a[i][j])
			}
			want := 0.0
			if i == j {
				want = 1
			}
			if !near(g, want, tol) {
				t.Fatalf("(V^T V)[%d][%d] = %v, want %v", i, j, g, want)
			}
		}
	}
}

// The examples of Sections 12.1 and 12.2: [[2, 1], [1, 2]] has the
// eigenvalues 1 and 3 (one rotation is enough), and [[2, 1, 1], [1, 2, 1],
// [1, 1, 2]] has 1, 1, 4.
func TestExamples(t *testing.T) {
	cases := []struct {
		a    Matrix
		want []float64
	}{
		{Matrix{{2, 1}, {1, 2}}, []float64{1, 3}},
		{Matrix{{3, 1}, {1, 3}}, []float64{2, 4}},
		{Matrix{{5, 2}, {2, 2}}, []float64{1, 6}},
		{Matrix{{2, 1, 1}, {1, 2, 1}, {1, 1, 2}}, []float64{1, 1, 4}},
	}
	for _, c := range cases {
		vals, v, _ := Eigen(c.a, 1e-15)
		got := sorted(vals)
		for i := range got {
			if !near(got[i], c.want[i], 1e-14) {
				t.Fatalf("eigenvalues of %v = %v, want %v", c.a, got, c.want)
			}
		}
		check(t, c.a, vals, v, 1e-14)
	}
}

// One rotation lowers Off(a)^2 by exactly 2 a[p][q]^2 (Section 12.6).
func TestRotationLowersOff(t *testing.T) {
	a := Matrix{{4, 1, 2}, {1, 3, 0.5}, {2, 0.5, 1}}
	v := Matrix{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}
	before, apq := Off(a), a[0][2]
	rotate(a, v, 0, 2)
	after := Off(a)
	if !near(before*before-after*after, 2*apq*apq, 1e-14) {
		t.Fatalf("off^2 fell by %v, want %v", before*before-after*after, 2*apq*apq)
	}
}

// A random symmetric matrix of order 50: A = Q L Q^T with Q orthogonal, in
// at most 10 sweeps; the trace is the sum of the eigenvalues.
func TestRandom50(t *testing.T) {
	r := rand.New(rand.NewSource(50))
	n := 50
	a := make(Matrix, n)
	for i := range a {
		a[i] = make([]float64, n)
	}
	trace := 0.0
	for i := 0; i < n; i++ {
		for j := 0; j <= i; j++ {
			x := r.Float64()*2 - 1
			a[i][j], a[j][i] = x, x
		}
		trace += a[i][i]
	}
	vals, v, sweeps := Eigen(a, 1e-15)
	t.Logf("order %d: %d sweeps", n, sweeps)
	if sweeps > 10 {
		t.Fatalf("%d sweeps, want at most 10", sweeps)
	}
	check(t, a, vals, v, 1e-12)
	sum := 0.0
	for _, x := range vals {
		sum += x
	}
	if !near(sum, trace, 1e-12) {
		t.Fatalf("sum of eigenvalues %v, trace %v", sum, trace)
	}
}
