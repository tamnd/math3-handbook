package qralg

import (
	"math"
	"math/rand"
	"sort"
	"testing"
)

func mul(a, b [][]float64) [][]float64 {
	n := len(a)
	c := make([][]float64, n)
	for i := range c {
		c[i] = make([]float64, n)
		for k := 0; k < n; k++ {
			for j := 0; j < n; j++ {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

func trace(a [][]float64) float64 {
	s := 0.0
	for i := range a {
		s += a[i][i]
	}
	return s
}

func frob(a [][]float64) float64 {
	s := 0.0
	for i := range a {
		for j := range a[i] {
			s += a[i][j] * a[i][j]
		}
	}
	return math.Sqrt(s)
}

// symmetric returns Q diag(d) Q^T for a random orthogonal Q.
func symmetric(d []float64, rng *rand.Rand) [][]float64 {
	n := len(d)
	a := make([][]float64, n)
	for i := range a {
		a[i] = make([]float64, n)
		a[i][i] = d[i]
	}
	for r := 0; r < 3*n; r++ { // random plane rotations
		p, q := rng.Intn(n), rng.Intn(n)
		if p == q {
			continue
		}
		th := rng.Float64() * 2 * math.Pi
		c, s := math.Cos(th), math.Sin(th)
		for j := 0; j < n; j++ {
			x, y := a[p][j], a[q][j]
			a[p][j], a[q][j] = c*x-s*y, s*x+c*y
		}
		for i := 0; i < n; i++ {
			x, y := a[i][p], a[i][q]
			a[i][p], a[i][q] = c*x-s*y, s*x+c*y
		}
	}
	return a
}

func TestHessenbergShape(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	a := make([][]float64, 6)
	for i := range a {
		a[i] = make([]float64, 6)
		for j := range a[i] {
			a[i][j] = rng.NormFloat64()
		}
	}
	h, err := Hessenberg(a)
	if err != nil {
		t.Fatal(err)
	}
	for i := range h {
		for j := 0; j < i-1; j++ {
			if h[i][j] != 0 {
				t.Fatalf("h[%d][%d] = %g", i, j, h[i][j])
			}
		}
	}
	// similarity keeps the trace, the trace of A^2 and the Frobenius norm
	if math.Abs(trace(h)-trace(a)) > 1e-12 || math.Abs(trace(mul(h, h))-trace(mul(a, a))) > 1e-11 || math.Abs(frob(h)-frob(a)) > 1e-12 {
		t.Fatal("not a similarity")
	}
	h2 := Step(h, 0.3)
	for i := range h2 {
		for j := 0; j < i-1; j++ {
			if math.Abs(h2[i][j]) > 1e-14 {
				t.Fatalf("step lost the Hessenberg form at %d %d", i, j)
			}
		}
	}
	if math.Abs(trace(h2)-trace(a)) > 1e-12 || math.Abs(frob(h2)-frob(a)) > 1e-12 {
		t.Fatal("step is not a similarity")
	}
}

func TestEigenvaluesSymmetric(t *testing.T) {
	rng := rand.New(rand.NewSource(2))
	d := []float64{-3, -1, 0.5, 2, 2.5, 7, 10, 11}
	a := symmetric(d, rng)
	vals, steps, err := Eigenvalues(a, 1e-15, 200)
	if err != nil {
		t.Fatal(err)
	}
	sort.Float64s(vals)
	for i := range d {
		if math.Abs(vals[i]-d[i]) > 1e-12 {
			t.Fatalf("eigenvalue %d: got %g want %g", i, vals[i], d[i])
		}
	}
	if steps > 3*len(d) {
		t.Fatalf("%d steps", steps)
	}
	t.Logf("%d QR steps for order %d", steps, len(d))
}

func TestEigenvaluesNonsymmetric(t *testing.T) {
	// a block triangular matrix with the eigenvalues 6, 3, 4 and 2, mixed by
	// the similarity L a L^-1 with L = I + 2 e_4 e_1^T
	a := [][]float64{{4, 1, 2, 0}, {2, 5, 1, 1}, {0, 0, 3, 1}, {0, 0, 1, 3}}
	l := [][]float64{{1, 0, 0, 0}, {0, 1, 0, 0}, {0, 0, 1, 0}, {2, 0, 0, 1}}
	li := [][]float64{{1, 0, 0, 0}, {0, 1, 0, 0}, {0, 0, 1, 0}, {-2, 0, 0, 1}}
	vals, _, err := Eigenvalues(mul(mul(l, a), li), 1e-15, 200)
	if err != nil {
		t.Fatal(err)
	}
	sort.Float64s(vals)
	want := []float64{2, 3, 4, 6}
	for i := range want {
		if math.Abs(vals[i]-want[i]) > 1e-12 {
			t.Fatalf("got %v", vals)
		}
	}
}

func TestComplexPairFails(t *testing.T) {
	a := [][]float64{{0, -1}, {1, 0}}
	if _, _, err := Eigenvalues(a, 1e-15, 50); err != ErrNoConvergence {
		t.Fatal("a rotation has no real eigenvalues")
	}
}
