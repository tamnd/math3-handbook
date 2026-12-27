package gmres

import (
	"math"
	"testing"
)

// lcg is the generator of the figures: x <- (1103515245 x + 12345) mod 2^31 from x = seed, entries x/2^31 - 0.5.
func lcg(n int, seed uint64) []float64 {
	v := make([]float64, n)
	x := seed
	for i := range v {
		x = (1103515245*x + 12345) % (1 << 31)
		v[i] = float64(x)/float64(1<<31) - 0.5
	}
	return v
}

// dense is the product with the n by n matrix M stored by rows.
func dense(M [][]float64) Op {
	return func(x []float64) []float64 {
		y := make([]float64, len(M))
		for i := range M {
			y[i] = dot(M[i], x)
		}
		return y
	}
}

// orthonormal is modified Gram-Schmidt on the columns of lcg(n*n, seed) read column by column; it returns the
// columns.
func orthonormal(n int, seed uint64) [][]float64 {
	z := lcg(n*n, seed)
	W := make([][]float64, n)
	for j := range W {
		W[j] = append([]float64(nil), z[j*n:(j+1)*n]...)
		for i := 0; i < j; i++ {
			axpy(-dot(W[i], W[j]), W[i], W[j])
		}
		W[j] = scaled(1/norm(W[j]), W[j])
	}
	return W
}

func uniform(n int, a float64) []float64 {
	v := make([]float64, n)
	for i := range v {
		v[i] = a
	}
	return v
}

// opening is D + beta N with D = diag(linspace(1, 2, 100)) and N the shift up, (N x)_i = x_{i+1}.
func opening(beta float64) Op {
	n := 100
	return func(x []float64) []float64 {
		y := make([]float64, n)
		for i := range x {
			y[i] = (1 + float64(i)/float64(n-1)) * x[i]
			if i+1 < n {
				y[i] += beta * x[i+1]
			}
		}
		return y
	}
}

func firstBelow(res []float64, t float64) int {
	for k, r := range res {
		if r <= t*res[0] {
			return k
		}
	}
	return -1
}

// TestOpening checks the numbers of fig:gmr-opening: the same eigenvalues, three convergence curves.
func TestOpening(t *testing.T) {
	b := uniform(100, 0.1)
	want := []int{14, 33, -1}
	for i, beta := range []float64{0, 1, 2} {
		_, res := GMRES(opening(beta), b, 100, 60, 1e-14)
		if k := firstBelow(res, 1e-10); k != want[i] {
			t.Fatalf("beta = %g: 1e-10 at step %d", beta, k)
		}
		if beta == 2 && (res[10] < 0.0138 || res[60] < 0.0138 || res[60] > 0.0139) {
			t.Fatalf("beta = 2: res[10] = %g, res[60] = %g", res[10], res[60])
		}
	}
}

// TestFiniteAndMonotone runs full GMRES on random matrices of order 20 shifted by 3 I: the residual estimate never
// grows, agrees with the true residual, and is at the level of rounding at step 20 or before.
func TestFiniteAndMonotone(t *testing.T) {
	n := 20
	for seed := uint64(1); seed <= 5; seed++ {
		z := lcg(n*n, seed)
		M := make([][]float64, n)
		for i := range M {
			M[i] = z[i*n : (i+1)*n]
			M[i][i] += 3
		}
		A := dense(M)
		b := lcg(n, seed+10)
		x, res := GMRES(A, b, n, n, 1e-13)
		for k := 1; k < len(res); k++ {
			if res[k] > res[k-1]*(1+1e-12) {
				t.Fatalf("seed %d: residual grows at step %d", seed, k)
			}
		}
		if len(res)-1 > n || res[len(res)-1] > 1e-13*res[0] {
			t.Fatalf("seed %d: %d steps, last %g", seed, len(res)-1, res[len(res)-1])
		}
		if tr := norm(sub(b, A(x))); tr > 1e-12*res[0] {
			t.Fatalf("seed %d: true residual %g", seed, tr)
		}
	}
}

// TestFOM checks ||r^F_k|| = ||r^G_k|| / sqrt(1 - (||r^G_k|| / ||r^G_{k-1}||)^2), the relation |c_k| between
// the two methods.
func TestFOM(t *testing.T) {
	n := 30
	z := lcg(n*n, 3)
	M := make([][]float64, n)
	for i := range M {
		M[i] = z[i*n : (i+1)*n]
		M[i][i] += 2
	}
	b := lcg(n, 4)
	_, g := GMRES(dense(M), b, n, 15, 0)
	f := FOM(dense(M), b, 15)
	for k := 1; k <= 15; k++ {
		c := math.Sqrt(1 - (g[k]/g[k-1])*(g[k]/g[k-1]))
		if math.Abs(f[k-1]-g[k]/c) > 1e-9*f[k-1] {
			t.Fatalf("step %d: FOM %g, GMRES/c %g", k, f[k-1], g[k]/c)
		}
	}
}

// TestShift is the stagnation of prop:gmr-stagnation: on the cyclic shift with b = e_1 the residual is 1 until
// step n, and GMRES(m) with m < n never moves.
func TestShift(t *testing.T) {
	n := 8
	b := make([]float64, n)
	b[0] = 1
	_, res := GMRES(Shift(n), b, n, n, 1e-14)
	for k := 0; k < n; k++ {
		if res[k] != 1 {
			t.Fatalf("step %d: %g", k, res[k])
		}
	}
	if len(res) != n+1 || res[n] != 0 {
		t.Fatalf("no exact solution at step n: %v", res)
	}
	_, res = GMRES(Shift(n), b, n/2, 40, 1e-14)
	for k, r := range res {
		if r != 1 {
			t.Fatalf("GMRES(4) moved at product %d: %g", k, r)
		}
	}
}

// TestAnyCurve builds two matrices with the eigenvalues 1, ..., 10 and the residual curves of fig:gmr-any-curve.
func TestAnyCurve(t *testing.T) {
	lam := make([]float64, 10)
	for i := range lam {
		lam[i] = float64(i + 1)
	}
	W := orthonormal(10, 5)
	f1 := []float64{1, 1, 1, 1, 1, 0.5, 0.5, 0.5, 0.5, 1e-3}
	f2 := make([]float64, 10)
	for i := range f2 {
		f2[i] = math.Pow(0.3, float64(i))
	}
	for _, f := range [][]float64{f1, f2} {
		A, b := AnyCurve(f, lam, W, 8)
		_, res := GMRES(A, b, 10, 10, 0)
		for k := 0; k < 10; k++ {
			if math.Abs(res[k]-f[k]) > 1e-7 {
				t.Fatalf("step %d: %g, want %g", k, res[k], f[k])
			}
		}
		if res[10] > 1e-8 {
			t.Fatalf("step 10: %g", res[10])
		}
	}
}

// TestMINRES compares MINRES with GMRES on diag(-linspace(1, 2, 100), linspace(1, 2, 100)) and checks the bound
// 2 (1/3)^floor(k/2) of prop:gmr-minres-intervals.
func TestMINRES(t *testing.T) {
	n := 200
	d := make([]float64, n)
	for i := 0; i < 100; i++ {
		d[i] = -(1 + float64(i)/99)
		d[100+i] = 1 + float64(i)/99
	}
	A := func(x []float64) []float64 {
		y := make([]float64, n)
		for i := range x {
			y[i] = d[i] * x[i]
		}
		return y
	}
	b := uniform(n, 1/math.Sqrt(float64(n)))
	_, rm := MINRES(A, b, 60, 1e-13)
	_, rg := GMRES(A, b, 200, 60, 1e-13)
	for k := 0; k < len(rm) && k < len(rg); k++ {
		if math.Abs(rm[k]-rg[k]) > 1e-12 {
			t.Fatalf("step %d: MINRES %g, GMRES %g", k, rm[k], rg[k])
		}
		if rm[k] > 2*math.Pow(1.0/3, float64(k/2))*rm[0] {
			t.Fatalf("step %d: %g above the bound", k, rm[k])
		}
	}
	if k := firstBelow(rm, 1e-6); k != 26 {
		t.Fatalf("1e-6 at step %d", k)
	}
}

// TestElman checks the matrix I + 0.5 G of fig:gmr-elman: Elman's bound holds and is far from sharp.
func TestElman(t *testing.T) {
	n := 100
	z := lcg(n*n, 7)
	M := make([][]float64, n)
	for i := range M {
		M[i] = scaled(0.5*math.Sqrt(12/float64(n)), z[i*n:(i+1)*n])
		M[i][i] += 1
	}
	_, res := GMRES(dense(M), uniform(n, 0.1), n, n, 1e-14)
	rate := math.Sqrt(1 - 0.312822*0.312822/(1.714807*1.714807)) // mu and ||A|| from the figure program
	for k, r := range res {
		if r > math.Pow(rate, float64(k))*res[0] {
			t.Fatalf("step %d: above the bound", k)
		}
	}
	if math.Abs(res[10]-7.16e-4) > 1e-6 || math.Abs(res[20]-2.558e-7) > 1e-9 {
		t.Fatalf("res[10] = %g, res[20] = %g", res[10], res[20])
	}
}

// TestRestart checks the products that GMRES(m) needs on the 30 by 30 convection-diffusion matrix with w = 5 to
// reduce the residual by 1e-6 (fig:gmr-restart and exr:gmr-compute).
func TestRestart(t *testing.T) {
	A, _ := ConvDiff(30, 5)
	b := uniform(900, 1.0/30)
	want := map[int]int{5: 244, 10: 189, 20: 127, 600: 77}
	for m, w := range want {
		_, res := GMRES(A, b, m, 600, 1e-8)
		if k := firstBelow(res, 1e-6); k != w {
			t.Fatalf("m = %d: %d products, want %d", m, k, w)
		}
	}
}

// TestLanczosFamily checks the products to 1e-6 of fig:gmr-bicg on the 20 by 20 convection-diffusion matrix with
// w = 20, the growth of the BiCG residual, and the bound sqrt(k+1) on the QMR quasi-residual.
func TestLanczosFamily(t *testing.T) {
	A, At := ConvDiff(20, 20)
	b := uniform(400, 0.05)
	_, rb, err := BiCG(A, At, b, 200, 1e-10)
	if err != nil {
		t.Fatal(err)
	}
	_, rs, err := BiCGSTAB(A, b, 200, 1e-10)
	if err != nil {
		t.Fatal(err)
	}
	_, rq, err := QMR(A, At, b, 200, 1e-10)
	if err != nil {
		t.Fatal(err)
	}
	_, rg := GMRES(A, b, 400, 400, 1e-10)
	got := []int{2 * firstBelow(rb, 1e-6), 2 * firstBelow(rs, 1e-6), firstBelow(rg, 1e-6)}
	want := []int{106, 76, 46}
	for i := range want {
		if got[i] != want[i] {
			t.Fatalf("products %v, want %v", got, want)
		}
	}
	// The loss of biorthogonality makes the count of QMR depend on the order of the sums: the figure program,
	// with the sums of numpy, needs 104 to 110 products.
	if q := 2 * firstBelow(rq, 1e-6); q < 100 || q > 110 {
		t.Fatalf("QMR: %d products", q)
	}
	peak := 0.0
	for _, r := range rb {
		peak = math.Max(peak, r/rb[0])
	}
	if peak < 300 || peak > 330 {
		t.Fatalf("BiCG peak %g", peak)
	}
	for k := 1; k <= 30; k++ {
		x, _, _ := QMR(A, At, b, k, 0)
		if tr := norm(sub(b, A(x))); tr > math.Sqrt(float64(k+1))*rq[k]*(1+1e-8) {
			t.Fatalf("step %d: true %g, quasi %g", k, tr, rq[k])
		}
	}
}
