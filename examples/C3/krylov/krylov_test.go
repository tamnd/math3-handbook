package krylov

import (
	"math"
	"sort"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C3/sparse"
)

func diagOp(d []float64) Op {
	return func(x []float64) []float64 {
		y := make([]float64, len(x))
		for i := range x {
			y[i] = d[i] * x[i]
		}
		return y
	}
}

func ones(n int) []float64 {
	v := make([]float64, n)
	for i := range v {
		v[i] = 1
	}
	return v
}

func oneTo(n int) []float64 {
	d := make([]float64, n)
	for i := range d {
		d[i] = float64(i + 1)
	}
	return d
}

// lcg is the start vector of the figures: x <- (1103515245 x + 12345) mod 2^31 from x = seed, entries x/2^31 - 0.5.
func lcg(n int, seed uint64) []float64 {
	v := make([]float64, n)
	x := seed
	for i := range v {
		x = (1103515245*x + 12345) % (1 << 31)
		v[i] = float64(x)/float64(1<<31) - 0.5
	}
	return v
}

func close(a, b, tol float64) bool { return math.Abs(a-b) <= tol }

func TestTwoByTwo(t *testing.T) {
	A := func(x []float64) []float64 { return []float64{2*x[0] + x[1], x[0] + 2*x[1]} }
	V, H := Arnoldi(A, []float64{1, 0}, 2)
	if len(V) != 2 || len(H) != 3 || H[2][1] != 0 {
		t.Fatalf("want breakdown after two steps, got %d vectors, H = %v", len(V), H)
	}
	if H[0][0] != 2 || H[1][0] != 1 || H[0][1] != 1 || H[1][1] != 2 {
		t.Fatalf("H = %v", H)
	}
	alpha, beta, _, _ := Lanczos(A, []float64{1, 0}, 1, None)
	if r := Ritz(alpha, beta); len(r) != 1 || r[0] != 2 {
		t.Fatalf("one step: Ritz values %v, want [2]", r)
	}
	alpha, beta, _, _ = Lanczos(A, []float64{1, 0}, 2, None)
	r := Ritz(alpha, beta)
	if !close(r[0], 1, 1e-15) || !close(r[1], 3, 1e-15) {
		t.Fatalf("two steps: Ritz values %v, want [1 3]", r)
	}
}

func TestDiagThree(t *testing.T) {
	v := []float64{1, 1, 1}
	alpha, beta, _, _ := Lanczos(diagOp([]float64{1, 2, 3}), v, 1, None)
	if !close(alpha[0], 2, 1e-15) || !close(beta[0], math.Sqrt(2.0/3), 1e-15) {
		t.Fatalf("alpha1 = %v, beta1 = %v", alpha[0], beta[0])
	}
}

func TestArnoldiRelation(t *testing.T) {
	// a nonsymmetric matrix: the 5-point matrix plus a convection term
	n := 50
	A := func(x []float64) []float64 {
		y := make([]float64, n)
		for i := range x {
			y[i] = 2 * x[i]
			if i > 0 {
				y[i] -= 1.5 * x[i-1]
			}
			if i+1 < n {
				y[i] -= 0.5 * x[i+1]
			}
		}
		return y
	}
	k := 20
	V, H := Arnoldi(A, lcg(n, 1), k)
	if len(V) != k+1 {
		t.Fatalf("breakdown at %d", len(V))
	}
	for j := 0; j < k; j++ {
		r := A(V[j])
		for i := 0; i <= j+1; i++ {
			axpy(-H[i][j], V[i], r)
		}
		if norm(r) > 1e-13 {
			t.Fatalf("column %d of AV - VH has norm %g", j, norm(r))
		}
	}
	if o := Orthogonality(V); o > 1e-12 {
		t.Fatalf("orthogonality %g", o)
	}
}

func TestTridiagEig(t *testing.T) {
	// the 1-dimensional Laplacian of order n: eigenvalues 2 - 2cos(j pi/(n+1))
	n := 40
	d := make([]float64, n)
	e := make([]float64, n)
	for i := range d {
		d[i], e[i] = 2, -1
	}
	vals, S, err := TridiagEig(d, e)
	if err != nil {
		t.Fatal(err)
	}
	for j := range vals {
		want := 2 - 2*math.Cos(float64(j+1)*math.Pi/float64(n+1))
		if !close(vals[j], want, 1e-13) {
			t.Fatalf("eigenvalue %d = %v, want %v", j, vals[j], want)
		}
	}
	cols := make([][]float64, n)
	for c := range cols {
		cols[c] = make([]float64, n)
		for i := range cols[c] {
			cols[c][i] = S[i][c]
		}
	}
	if o := Orthogonality(cols); o > 1e-13 {
		t.Fatalf("eigenvectors not orthonormal: %g", o)
	}
}

func TestDiagHundred(t *testing.T) {
	d := oneTo(100)
	A := diagOp(d)
	// extreme Ritz values after 40 plain steps from the vector of ones
	alpha, beta, _, _ := Lanczos(A, ones(100), 40, None)
	r := Ritz(alpha, beta)
	if e := 100 - r[len(r)-1]; e <= 0 || e > 1e-6 {
		t.Fatalf("error of the largest Ritz value %g", e)
	}
	if e := r[0] - 1; e <= 0 || e > 1e-6 {
		t.Fatalf("error of the smallest Ritz value %g", e)
	}
	// full reorthogonalization keeps V orthonormal for all 100 steps
	_, _, V, _ := Lanczos(A, ones(100), 99, Full)
	if o := Orthogonality(V); o >= 1e-13 {
		t.Fatalf("full: ||V^T V - I|| = %g", o)
	}
	// plain Lanczos loses orthogonality
	_, _, V, _ = Lanczos(A, ones(100), 99, None)
	if o := Orthogonality(V); o < 0.1 {
		t.Fatalf("plain: ||V^T V - I|| = %g, want loss", o)
	}
	// selective reorthogonalization keeps it near sqrt(eps)
	_, _, V, purged := Lanczos(A, ones(100), 99, Selective)
	if o := Orthogonality(V); o > 1e-6 || purged == 0 {
		t.Fatalf("selective: ||V^T V - I|| = %g after %d purges", o, purged)
	}
}

func TestLaplacianOpening(t *testing.T) {
	m := 100
	G := sparse.Grid(m)
	lmax := 4 + 4*math.Cos(math.Pi/float64(m+1))
	alpha, beta, _, _ := Lanczos(G.MatVec, lcg(m*m, 1), 30, None)
	r := Ritz(alpha, beta)
	if e := lmax - r[len(r)-1]; !close(e, 0.01257, 5e-6) {
		t.Fatalf("30 Lanczos steps: error %v", e)
	}
	// 30 steps of the power method from the same vector
	x := lcg(m*m, 1)
	var rq float64
	for k := 0; k < 30; k++ {
		y := G.MatVec(x)
		rq = dot(x, y) / dot(x, x)
		x = scaled(1/norm(y), y)
	}
	if e := lmax - rq; !close(e, 0.1416, 5e-5) {
		t.Fatalf("30 power steps: error %v", e)
	}
}

func TestIRLM(t *testing.T) {
	vals, restarts, err := IRLM(diagOp(oneTo(100)), ones(100), 5, 10, 1e-10, 200)
	if err != nil {
		t.Fatal(err)
	}
	for i, v := range vals {
		if !close(v, float64(100-i), 1e-8) {
			t.Fatalf("eigenvalue %d = %v after %d restarts", i, v, restarts)
		}
	}
	t.Logf("IRLM: %v after %d restarts", vals, restarts)
}

// TestComputeExercise checks the numbers of the solution of exr:arn-compute-laplacian: Lanczos on the 5-point
// matrix of the 30 by 30 grid from lcg(900, 1), without and with full reorthogonalization.
func TestComputeExercise(t *testing.T) {
	m := 30
	G := sparse.Grid(m)
	var ev []float64
	for i := 1; i <= m; i++ {
		for j := 1; j <= m; j++ {
			ev = append(ev, 4-2*math.Cos(float64(i)*math.Pi/float64(m+1))-2*math.Cos(float64(j)*math.Pi/float64(m+1)))
		}
	}
	sort.Sort(sort.Reverse(sort.Float64Slice(ev)))
	var top []float64 // the ten largest distinct eigenvalues
	for _, x := range ev {
		if len(top) == 0 || top[len(top)-1]-x > 1e-9 {
			top = append(top, x)
		}
		if len(top) == 10 {
			break
		}
	}
	want := []float64{7.979477, 7.948799, 7.91812, 7.898017, 7.867338, 7.827654, 7.816557, 7.796976, 7.746194, 7.738432}
	for i := range want {
		if !close(top[i], want[i], 5e-7) {
			t.Fatalf("eigenvalue %d = %.7f", i, top[i])
		}
	}
	copies := func(r []float64, x float64) int {
		c := 0
		for _, y := range r {
			if math.Abs(y-x) < 1e-8 {
				c++
			}
		}
		return c
	}
	for _, mode := range []Reorth{None, Full} {
		for _, kc := range [][2]int{{80, 2}, {100, 4}, {120, 6}, {150, 10}} {
			alpha, beta, _, _ := Lanczos(G.MatVec, lcg(m*m, 1), kc[0], mode)
			r := Ritz(alpha, beta)
			conv := 0
			for _, x := range top {
				if copies(r, x) > 0 {
					conv++
				}
			}
			if conv != kc[1] {
				t.Fatalf("mode %d, k = %d: %d converged", mode, kc[0], conv)
			}
		}
	}
	// at k = 200 the ghost of the simple top eigenvalue, against the true double eigenvalue 7.948799
	for _, mc := range [][3]int{{int(None), 2, 2}, {int(Full), 1, 2}} {
		alpha, beta, _, _ := Lanczos(G.MatVec, lcg(m*m, 1), 200, Reorth(mc[0]))
		r := Ritz(alpha, beta)
		if c0, c1 := copies(r, top[0]), copies(r, top[1]); c0 != mc[1] || c1 != mc[2] {
			t.Fatalf("mode %d, k = 200: %d and %d copies", mc[0], c0, c1)
		}
	}
}
