package precond

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C3/gmres"
	"github.com/tamnd/math3-handbook/examples/C3/sparse"
)

func ones(n int) []float64 {
	b := make([]float64, n)
	for i := range b {
		b[i] = 1
	}
	return b
}

func near(t *testing.T, name string, got, want, rel float64) {
	t.Helper()
	if math.Abs(got-want) > rel*math.Abs(want) {
		t.Errorf("%s = %.6g, want %.6g", name, got, want)
	}
}

func steps(res []float64) int { return FirstBelow(res, 1e-8) }

func omegaOpt(m int) float64 { return 2 / (1 + math.Sin(math.Pi/float64(m+1))) }

// lu returns the dense product L U of a factor.
func (F *Factor) lu(n int) [][]float64 {
	L, U := make([][]float64, n), make([][]float64, n)
	for i := 0; i < n; i++ {
		L[i], U[i] = make([]float64, n), make([]float64, n)
		L[i][i] = 1
		for q, j := range F.L[i].Col {
			L[i][j] = F.L[i].Val[q]
		}
		for q, j := range F.U[i].Col {
			U[i][j] = F.U[i].Val[q]
		}
	}
	P := make([][]float64, n)
	for i := range P {
		P[i] = make([]float64, n)
		for k := 0; k < n; k++ {
			for j := 0; j < n; j++ {
				P[i][j] += L[i][k] * U[k][j]
			}
		}
	}
	return P
}

// The IC(0) factor of a tridiagonal matrix is its exact factor: elimination makes no fill.
func TestTridiagonal(t *testing.T) {
	n := 10
	D := make([][]float64, n)
	for i := range D {
		D[i] = make([]float64, n)
		D[i][i] = 2
		if i > 0 {
			D[i][i-1] = -1
		}
		if i < n-1 {
			D[i][i+1] = -1
		}
	}
	P := ILU(sparse.FromDense(D), 0, 0, false).lu(n)
	for i := range D {
		for j := range D {
			if math.Abs(P[i][j]-D[i][j]) > 1e-14 {
				t.Fatalf("L U differs from T at (%d, %d)", i, j)
			}
		}
	}
}

// The opening figure: PCG steps to 1e-8 on the 63 by 63 grid.
func TestOpening(t *testing.T) {
	m := 63
	A := Grid(m, -1, -1)
	b := ones(m * m)
	cases := []struct {
		name string
		M    Op
		want int
	}{
		{"CG", Identity, 118},
		{"Jacobi", Jacobi(A), 118},
		{"SSOR", SSOR(A, omegaOpt(m)), 34},
		{"IC(0)", ILU(A, 0, 0, false).Solve, 51},
		{"MIC", ILU(A, 0, 0, true).Solve, 36},
	}
	for _, c := range cases {
		res, _, _, _ := PCG(A.MatVec, c.M, b, 1e-8, 2000)
		if got := steps(res); got != c.want {
			t.Errorf("%s: %d steps, want %d", c.name, got, c.want)
		}
	}
	near(t, "omega", omegaOpt(m), 1.9065, 1e-4)
}

// The condition numbers of the kappa-h figure, from the PCG coefficients. The figure takes them from dense
// eigenvalues; the Lanczos values agree to 2e-3.
func TestKappa(t *testing.T) {
	want := map[int][4]float64{
		7:  {25.27, 3.074, 2.237, 2.394},
		15: {103.09, 9.961, 4.463, 4.360},
		31: {414.35, 37.48, 9.318, 8.305},
		63: {1659.38, 147.53, 19.58, 16.20},
	}
	for m, w := range want {
		A := Grid(m, -1, -1)
		got := [4]float64{
			Kappa(A, Identity),
			Kappa(A, ILU(A, 0, 0, false).Solve),
			Kappa(A, ILU(A, 0, 0, true).Solve),
			Kappa(A, SSOR(A, omegaOpt(m))),
		}
		for i, name := range []string{"none", "IC(0)", "MIC", "SSOR"} {
			near(t, name, got[i], w[i], 2e-3)
		}
	}
}

// The spectrum of the IC(0) preconditioned 5-point matrix for m = 15.
func TestSpectra(t *testing.T) {
	A := Grid(15, -1, -1)
	ea := SymEig(A.Dense())
	near(t, "lambda_min(A)", ea[0], 0.0769, 1e-3)
	near(t, "lambda_max(A)", ea[len(ea)-1], 7.923, 1e-3)
	H, _ := Congruence(A.Dense(), ILU(A, 0, 0, false).lu(A.N))
	ev := SymEig(H)
	near(t, "lambda_min", ev[0], 0.1202, 1e-3)
	near(t, "lambda_max", ev[len(ev)-1], 1.1976, 1e-3)
	above, mid := 0, 0
	for _, v := range ev {
		if v > 0.9 {
			above++
		}
		if v > 0.5 && v < 1.5 {
			mid++
		}
	}
	if above != 182 || mid != 218 {
		t.Errorf("%d above 0.9 and %d in (0.5, 1.5), want 182 and 218", above, mid)
	}
}

// The nonzeros of the factors of the 8 by 8 grid by level of fill.
func TestPatterns(t *testing.T) {
	A := Grid(8, -1, -1)
	for lev, want := range map[int]int{0: 176, 1: 225, 2: 267, 100: 519} {
		l, u := ILU(A, lev, 0, false).NNZ()
		if l != want || u != want {
			t.Errorf("level %d: nnz L %d, nnz U %d, want %d", lev, l, u, want)
		}
	}
}

// fill is (nnz L - n + nnz U) / nnz A: the stored entries over those of A.
func fill(F *Factor, A *sparse.CSR) float64 {
	l, u := F.NNZ()
	return float64(l-A.N+u) / float64(A.NNZ())
}

// The ILUT figure: GMRES with right preconditioning on the convection-diffusion matrix, m = 31 and w = 40.
func TestILUT(t *testing.T) {
	A := ConvDiff(31, 40)
	b := ones(A.N)
	run := func(M Op) int {
		res, _ := FGMRES(A.MatVec, b, func(_ int, v []float64) []float64 { return M(v) }, 1e-8, 400)
		return steps(res)
	}
	if got := run(Identity); got != 68 {
		t.Errorf("no preconditioner: %d steps, want 68", got)
	}
	for _, c := range []struct {
		lev   int
		tol   float64
		ratio float64
		want  int
	}{
		{0, 0, 1.0, 15}, {1, 0, 1.385, 10}, {2, 0, 1.756, 9},
		{0, 1e-1, 0.205, 68}, {0, 3e-2, 1.192, 13}, {0, 1e-2, 1.378, 13},
		{0, 3e-3, 1.917, 9}, {0, 1e-3, 2.778, 6}, {0, 1e-4, 4.472, 4},
	} {
		F := ILU(A, c.lev, c.tol, false)
		near(t, "fill", fill(F, A), c.ratio, 2e-3)
		if got := run(F.Solve); got != c.want {
			t.Errorf("level %d tol %g: %d steps, want %d", c.lev, c.tol, got, c.want)
		}
	}
}

// The flexible figure: 5 outer steps with 5 steps of ILU(0) GMRES inside, against 15 steps of ILU(0) GMRES.
func TestFlexible(t *testing.T) {
	A := ConvDiff(31, 40)
	b := ones(A.N)
	F := ILU(A, 0, 0, false)
	fixed := func(_ int, v []float64) []float64 { return F.Solve(v) }
	plain := func(_ int, v []float64) []float64 { return Identity(v) }
	inner := func(p func(int, []float64) []float64) func(int, []float64) []float64 {
		return func(_ int, v []float64) []float64 {
			_, z := FGMRES(A.MatVec, v, p, 0, 5)
			return z
		}
	}
	for _, c := range []struct {
		name string
		p    func(int, []float64) []float64
		want int
	}{{"ILU(0)", fixed, 15}, {"inner ILU(0) GMRES(5)", inner(fixed), 5}, {"inner GMRES(5)", inner(plain), 19}} {
		res, x := FGMRES(A.MatVec, b, c.p, 1e-8, 400)
		if got := steps(res); got != c.want {
			t.Errorf("%s: %d steps, want %d", c.name, got, c.want)
		}
		r := A.MatVec(x)
		for i := range r {
			r[i] -= b[i]
		}
		if norm(r) > 1e-7*norm(b) {
			t.Errorf("%s: true residual %g", c.name, norm(r)/norm(b))
		}
	}
}

// The SPAI figure for the 8 by 8 grid.
func TestSPAI(t *testing.T) {
	A := Grid(8, -1, -1)
	D, M := A.Dense(), SPAI(A)
	n := A.N
	fro, jac, nz := 0.0, 0.0, 0
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			s := 0.0
			for k := 0; k < n; k++ {
				s += D[i][k] * M[k][j]
			}
			e := 0.0
			if i == j {
				e = 1
			}
			fro += (s - e) * (s - e)
			jac += (e - D[i][j]/4) * (e - D[i][j]/4)
			if M[i][j] != 0 {
				nz++
			}
		}
	}
	near(t, "||AM - I||_F", math.Sqrt(fro), 2.013, 1e-3)
	near(t, "||I - A/4||_F", math.Sqrt(jac), 3.742, 1e-3)
	if nz != 288 || A.NNZ() != 288 {
		t.Errorf("nnz M = %d, nnz A = %d, want 288", nz, A.NNZ())
	}
	L := Cholesky(D) // the inverse of A, one column at a time
	big, all, mx := 0, 0, 0.0
	inv := make([][]float64, n)
	for j := 0; j < n; j++ {
		e := make([]float64, n)
		e[j] = 1
		y := forward(L, e)
		for i := n - 1; i >= 0; i-- {
			for k := i + 1; k < n; k++ {
				y[i] -= L[k][i] * y[k]
			}
			y[i] /= L[i][i]
		}
		inv[j] = y
		for _, v := range y {
			mx = math.Max(mx, math.Abs(v))
		}
	}
	for j := range inv {
		for _, v := range inv[j] {
			if math.Abs(v) > 1e-12 {
				all++
			}
			if math.Abs(v) > 0.01*mx {
				big++
			}
		}
	}
	if all != 4096 || big != 3756 {
		t.Errorf("A^-1 has %d nonzeros and %d above 1%% of the largest, want 4096 and 3756", all, big)
	}
}

// The three eigenvalues of the block diagonal preconditioned saddle point matrix, and MINRES.
func TestSaddle(t *testing.T) {
	K, P := Saddle(20, 8)
	H, L := Congruence(K, P)
	ev := SymEig(H)
	phi := (1 + math.Sqrt(5)) / 2
	for i, v := range ev {
		want := 1.0
		if i < 8 {
			want = 1 - phi
		} else if i >= 20 {
			want = phi
		}
		if math.Abs(v-want) > 1e-12 {
			t.Errorf("eigenvalue %d = %.15f, want %.15f", i, v, want)
		}
	}
	ek := SymEig(K)
	lo, hi := math.Inf(1), 0.0
	for _, v := range ek {
		lo, hi = math.Min(lo, math.Abs(v)), math.Max(hi, math.Abs(v))
	}
	near(t, "kappa(K)", hi/lo, 6.137, 1e-3)
	near(t, "kappa(H)", ev[27]/math.Abs(ev[0]), 2.618, 1e-3)
	b := ones(28)
	_, r1 := gmres.MINRES(gmres.Op(DenseOp(K)), b, 200, 1e-10)
	if got := FirstBelow(r1, 1e-8*r1[0]); got != 26 {
		t.Errorf("MINRES on K: %d steps, want 26", got)
	}
	_, r2 := gmres.MINRES(gmres.Op(DenseOp(H)), forward(L, b), 200, 1e-10)
	if len(r2)-1 != 3 || r2[3] > 1e-12*r2[0] {
		t.Errorf("MINRES on H: %v, want 3 steps", r2)
	}
	near(t, "r_1", r2[1]/r2[0], 0.6039, 1e-3)
	near(t, "r_2", r2[2]/r2[0], 0.4611, 1e-3)
}

// The scaling figure: S T S with graded S, and the 2 by 2 example.
func TestScaling(t *testing.T) {
	n := 50
	want := []float64{8.92, 457.0, 3.42e4, 2.81e6, 2.42e8}
	for s, w := range want {
		B := make([][]float64, n)
		for i := range B {
			B[i] = make([]float64, n)
		}
		d := func(i int) float64 { return math.Pow(10, float64(s*i)/float64(n-1)) }
		for i := 0; i < n; i++ {
			B[i][i] = 2.5 * d(i) * d(i)
			if i > 0 {
				B[i][i-1] = -d(i) * d(i-1)
				B[i-1][i] = B[i][i-1]
			}
		}
		ev := SymEig(B)
		near(t, "kappa(STS)", ev[n-1]/ev[0], w, 3e-3)
		C := make([][]float64, n) // Jacobi scaling
		for i := range C {
			C[i] = make([]float64, n)
			for j := range C {
				C[i][j] = B[i][j] / math.Sqrt(B[i][i]*B[j][j])
			}
		}
		ec := SymEig(C)
		near(t, "kappa(scaled)", ec[n-1]/ec[0], 8.9247, 1e-4)
	}
	e2 := SymEig([][]float64{{100, 1}, {1, 1}})
	near(t, "kappa 2x2", e2[1]/e2[0], 101.03, 1e-4)
	e3 := SymEig([][]float64{{1, 0.1}, {0.1, 1}})
	near(t, "kappa scaled 2x2", e3[1]/e3[0], 1.2222, 1e-4)
}

// TestBreakdown checks the pivots 3, 5/3, 3/5 and -5 of IC(0) for the positive definite matrix of eq:pcd-breakdown,
// whose eigenvalues are 3 -+ 2 sqrt 2, and the eigenvector (1, sqrt 2, 1, 0) of exr:pcd-breakdown.
func TestBreakdown(t *testing.T) {
	K := [][]float64{{3, -2, 0, 2}, {-2, 3, -2, 0}, {0, -2, 3, -2}, {2, 0, -2, 3}}
	F := ILU(sparse.FromDense(K), 0, 0, false)
	for k, want := range []float64{3, 5.0 / 3, 3.0 / 5, -5} {
		near(t, "pivot", F.U[k].Val[0], want, 1e-12)
	}
	ev := SymEig(K)
	near(t, "lambda min", ev[0], 3-2*math.Sqrt2, 1e-12)
	near(t, "lambda max", ev[3], 3+2*math.Sqrt2, 1e-12)
	v := []float64{1, math.Sqrt2, 1, 0}
	Kv := DenseOp(K)(v)
	for i := range v {
		near(t, "eigenvector", Kv[i], (3-2*math.Sqrt2)*v[i], 1e-12)
	}
}

// TestCompute checks the PCG counts of exr:pcd-compute for m = 15, 31 and 127 (m = 63 is TestOpening): none,
// Jacobi, SSOR at omega_opt, IC(0) and MIC.
func TestCompute(t *testing.T) {
	want := map[int][5]int{15: {27, 27, 16, 16, 16}, 31: {58, 58, 23, 29, 24}, 127: {237, 237, 49, 99, 54}}
	for _, m := range []int{15, 31, 127} {
		A := Grid(m, -1, -1)
		b := ones(m * m)
		precs := []Op{Identity, Jacobi(A), SSOR(A, omegaOpt(m)), ILU(A, 0, 0, false).Solve, ILU(A, 0, 0, true).Solve}
		for i, M := range precs {
			res, _, _, _ := PCG(A.MatVec, M, b, 1e-8, 4000)
			if got := steps(res); got != want[m][i] {
				t.Errorf("m = %d, preconditioner %d: %d steps, want %d", m, i, got, want[m][i])
			}
		}
	}
}
