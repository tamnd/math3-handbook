package det

import (
	"fmt"
	"math"
	"math/rand"
	"testing"
)

func random(r *rand.Rand, n int) Matrix {
	a := make(Matrix, n)
	for i := range a {
		a[i] = make([]float64, n)
		for j := range a[i] {
			a[i][j] = r.Float64()*2 - 1
		}
	}
	return a
}

func near(a, b, tol float64) bool {
	return math.Abs(a-b) <= tol*math.Max(1, math.Abs(b))
}

// The examples of Sections 7.3 and 7.5.
func TestExamples(t *testing.T) {
	cases := []struct {
		a    Matrix
		want float64
	}{
		{Matrix{{3, 1}, {1, 2}}, 5},
		{Matrix{{1, 2}, {2, 1}}, -3},
		{Matrix{{2, 1, 1}, {4, -6, 0}, {-2, 7, 2}}, -16},
		{Matrix{{0, 2, 1}, {1, 1, 1}, {2, 0, 3}}, -4},
		{Matrix{{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}, 0},
		{Matrix{{2, 0, 0}, {1, 3, 0}, {0, 0, 1}}, 6},
		{Matrix{{1, 0, 2, 0}, {3, 1, 0, 1}, {0, 2, 1, 0}, {1, 0, 0, 2}}, 22},
	}
	for _, c := range cases {
		if d := Det(c.a); !near(d, c.want, 1e-12) {
			t.Errorf("Det(%v) = %v, want %v", c.a, d, c.want)
		}
		if d := Cofactor(c.a); d != c.want {
			t.Errorf("Cofactor(%v) = %v, want %v", c.a, d, c.want)
		}
	}
}

// The second-difference matrix K_n has determinant n + 1.
func TestSecondDifference(t *testing.T) {
	for n := 1; n <= 9; n++ {
		k := make(Matrix, n)
		for i := range k {
			k[i] = make([]float64, n)
			k[i][i] = 2
			if i > 0 {
				k[i][i-1] = -1
			}
			if i+1 < n {
				k[i][i+1] = -1
			}
		}
		if d := Cofactor(k); d != float64(n+1) {
			t.Fatalf("det K_%d = %v", n, d)
		}
		if d := Det(k); !near(d, float64(n+1), 1e-12) {
			t.Fatalf("Det K_%d = %v", n, d)
		}
	}
}

// Elimination and cofactor expansion agree, and the product rule holds.
func TestRandom(t *testing.T) {
	r := rand.New(rand.NewSource(7))
	for n := 1; n <= 8; n++ {
		a, b := random(r, n), random(r, n)
		if !near(Det(a), Cofactor(a), 1e-10) {
			t.Fatalf("n = %d: %v and %v", n, Det(a), Cofactor(a))
		}
		ab := make(Matrix, n)
		for i := range ab {
			ab[i] = make([]float64, n)
			for k := 0; k < n; k++ {
				for j := 0; j < n; j++ {
					ab[i][j] += a[i][k] * b[k][j]
				}
			}
		}
		if !near(Det(ab), Det(a)*Det(b), 1e-10) {
			t.Fatalf("n = %d: det AB = %v, det A det B = %v", n, Det(ab), Det(a)*Det(b))
		}
	}
}

// Cramer's rule and elimination give the same solution.
func TestCramer(t *testing.T) {
	x, err := Cramer(Matrix{{2, 1}, {5, 3}}, []float64{3, 7})
	if err != nil || !near(x[0], 2, 1e-12) || !near(x[1], -1, 1e-12) {
		t.Fatalf("x = %v, %v", x, err)
	}
	if _, err := Cramer(Matrix{{1, 2}, {2, 4}}, []float64{1, 1}); err != ErrSingular {
		t.Fatalf("singular: err = %v", err)
	}
	r := rand.New(rand.NewSource(3))
	for _, n := range []int{3, 10, 40} {
		a := random(r, n)
		b := make([]float64, n)
		for i := range b {
			b[i] = r.Float64()
		}
		x1, _ := Cramer(a, b)
		x2, _ := Solve(a, b)
		for i := range x1 {
			if math.Abs(x1[i]-x2[i]) > 1e-8 {
				t.Fatalf("n = %d: %v and %v", n, x1[i], x2[i])
			}
		}
	}
}

// The cost of cofactor expansion grows like n!: each step from n - 1 to n
// multiplies the time by about n. The test prints the times; the figure
// fig:cramer-cost uses the benchmarks below.
func TestCofactorGrowth(t *testing.T) {
	if testing.Short() {
		t.Skip("timing")
	}
	r := rand.New(rand.NewSource(5))
	var last float64
	for n := 6; n <= 10; n++ {
		res := testing.Benchmark(func(b *testing.B) {
			a := random(r, n)
			for b.Loop() {
				Cofactor(a)
			}
		})
		ns := float64(res.NsPerOp())
		if last > 0 {
			t.Logf("n = %2d: %12.0f ns, ratio %.1f", n, ns, ns/last)
			if ratio := ns / last; ratio < float64(n)/3 {
				t.Errorf("n = %d: ratio %.1f, expected near %d", n, ratio, n)
			}
		}
		last = ns
	}
}

func benchSizes(b *testing.B, sizes []int, f func(Matrix, []float64)) {
	r := rand.New(rand.NewSource(11))
	for _, n := range sizes {
		a := random(r, n)
		v := make([]float64, n)
		for i := range v {
			v[i] = r.Float64()
		}
		b.Run(fmt.Sprintf("n=%d", n), func(b *testing.B) {
			for b.Loop() {
				f(a, v)
			}
		})
	}
}

func BenchmarkCofactor(b *testing.B) {
	benchSizes(b, []int{2, 4, 6, 8, 10, 11}, func(a Matrix, _ []float64) { Cofactor(a) })
}

func BenchmarkCramer(b *testing.B) {
	benchSizes(b, []int{2, 4, 8, 16, 32, 64, 128, 256}, func(a Matrix, v []float64) { _, _ = Cramer(a, v) })
}

func BenchmarkSolve(b *testing.B) {
	benchSizes(b, []int{2, 4, 8, 16, 32, 64, 128, 256}, func(a Matrix, v []float64) { _, _ = Solve(a, v) })
}
