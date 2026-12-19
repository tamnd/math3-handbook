package svd

import (
	"math"
	"math/rand"
	"testing"

	a1 "github.com/tamnd/math3-handbook/examples/A1/svd"
	"github.com/tamnd/math3-handbook/examples/C3/mat"
)

func randMat(m, n int, rng *rand.Rand) *mat.Dense {
	A := mat.New(m, n)
	for i := range A.Data {
		A.Data[i] = rng.NormFloat64()
	}
	return A
}

// checkSVD tests A = U Σ Vᵀ, the orthonormal columns of U and V, and the order of sigma.
func checkSVD(t *testing.T, A, U *mat.Dense, sigma []float64, V *mat.Dense, tol float64) {
	t.Helper()
	S := mat.Mul(mat.Mul(U, mat.Diag(sigma)), V.T())
	if r := mat.Sub(A, S).NormFro() / A.NormFro(); r > tol {
		t.Errorf("||A - U S Vᵀ|| / ||A|| = %g", r)
	}
	p := len(sigma)
	for _, X := range []*mat.Dense{U, V} {
		if r := mat.Sub(mat.Mul(X.T(), X), mat.Identity(p)).NormFro(); r > 10*tol {
			t.Errorf("||XᵀX - I|| = %g", r)
		}
	}
	for i := 1; i < p; i++ {
		if sigma[i] > sigma[i-1] || sigma[i] < 0 {
			t.Fatalf("sigma not sorted: %v", sigma)
		}
	}
}

func TestRunningExample(t *testing.T) {
	A := mat.FromRows([][]float64{{3, 0}, {4, 5}})
	U, s, V, _, err := SVD(A)
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(s[0]-3*math.Sqrt(5)) > 1e-14 || math.Abs(s[1]-math.Sqrt(5)) > 1e-14 {
		t.Fatalf("sigma = %v", s)
	}
	checkSVD(t, A, U, s, V, 1e-15)
}

func TestBidiagonalize(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for _, sh := range [][2]int{{6, 4}, {5, 5}, {12, 7}, {3, 1}, {4, 2}} {
		A := randMat(sh[0], sh[1], rng)
		U, d, e, V := Bidiagonalize(A)
		n := sh[1]
		B := mat.Diag(d)
		for i := range e {
			B.Set(i, i+1, e[i])
		}
		if r := mat.Sub(A, mat.Mul(mat.Mul(U, B), V.T())).NormFro() / A.NormFro(); r > 1e-15 {
			t.Errorf("%v: ||A - U B Vᵀ|| = %g", sh, r)
		}
		if r := mat.Sub(mat.Mul(U.T(), U), mat.Identity(n)).NormFro(); r > 1e-14 {
			t.Errorf("%v: U not orthonormal, %g", sh, r)
		}
		if r := mat.Sub(mat.Mul(V.T(), V), mat.Identity(n)).NormFro(); r > 1e-14 {
			t.Errorf("%v: V not orthogonal, %g", sh, r)
		}
	}
}

// TestAgainstJacobi compares the singular values with those of the one-sided Jacobi method of A1.
func TestAgainstJacobi(t *testing.T) {
	rng := rand.New(rand.NewSource(2))
	for _, sh := range [][2]int{{8, 5}, {5, 8}, {20, 20}, {30, 12}, {1, 4}, {7, 1}} {
		A := randMat(sh[0], sh[1], rng)
		U, s, V, _, err := SVD(A)
		if err != nil {
			t.Fatal(err)
		}
		checkSVD(t, A, U, s, V, 1e-14)
		rows := make(a1.Matrix, A.Rows)
		for i := range rows {
			rows[i] = append([]float64(nil), A.Row(i)...)
		}
		_, sj, _, _ := a1.SVD(rows)
		for i := range s {
			if math.Abs(s[i]-sj[i]) > 1e-13*s[0] {
				t.Errorf("%v: sigma_%d = %v, Jacobi %v", sh, i+1, s[i], sj[i])
			}
		}
	}
}

func TestRankDeficient(t *testing.T) {
	// A bidiagonal matrix with a zero on the diagonal: the rotations of zeroDiagonal split it.
	for _, d := range [][]float64{{1, 0, 2, 3}, {1, 2, 3, 0}, {0, 1, 1, 1}} {
		e := []float64{1, 1, 1}
		B := mat.Diag(d)
		for i := range e {
			B.Set(i, i+1, e[i])
		}
		U, s, V, _, err := SVD(B)
		if err != nil {
			t.Fatal(err)
		}
		checkSVD(t, B, U, s, V, 1e-15)
		if s[3] > 1e-15 {
			t.Errorf("d = %v: smallest sigma %g", d, s[3])
		}
	}
	A := mat.FromRows([][]float64{{1, 2, 3}, {4, 5, 6}, {7, 8, 9}, {10, 11, 12}})
	U, s, V, _, err := SVD(A)
	if err != nil {
		t.Fatal(err)
	}
	checkSVD(t, A, U, s, V, 1e-15)
	if s[2] > 1e-14 {
		t.Errorf("rank 2 matrix: sigma_3 = %g", s[2])
	}
}

// TestImplicitShift checks prop:svdc-implicit-shift: one step on B gives B̄ with B̄ᵀB̄ = Qᵀ T Q up to signs, where
// T - mu I = Q R.
func TestImplicitShift(t *testing.T) {
	d := []float64{4, 3, 2, 1, 0.5}
	e := []float64{1, 1, 1, 1}
	n := len(d)
	B := mat.Diag(d)
	for i := range e {
		B.Set(i, i+1, e[i])
	}
	T := mat.Mul(B.T(), B)
	mu := Shift(d, e, 0, n-1)
	d2, e2 := append([]float64(nil), d...), append([]float64(nil), e...)
	Step(d2, e2, 0, n-1, mu, nil, nil)
	B2 := mat.Diag(d2)
	for i := range e2 {
		B2.Set(i, i+1, e2[i])
	}
	T2 := mat.Mul(B2.T(), B2)
	// explicit QR step on T - mu I by Gram-Schmidt twice
	M := mat.Sub(T, mat.Identity(n).Scale(mu))
	Q := mat.New(n, n)
	for j := 0; j < n; j++ {
		w := make([]float64, n)
		for i := range w {
			w[i] = M.At(i, j)
		}
		for pass := 0; pass < 2; pass++ {
			for k := 0; k < j; k++ {
				c := 0.0
				for i := range w {
					c += Q.At(i, k) * w[i]
				}
				for i := range w {
					w[i] -= c * Q.At(i, k)
				}
			}
		}
		nw := mat.Norm2(w)
		for i := range w {
			Q.Set(i, j, w[i]/nw)
		}
	}
	T1 := mat.Mul(mat.Mul(Q.T(), T), Q)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			if math.Abs(math.Abs(T1.At(i, j))-math.Abs(T2.At(i, j))) > 1e-12 {
				t.Fatalf("entry (%d, %d): %v and %v", i, j, T1.At(i, j), T2.At(i, j))
			}
		}
	}
}

// TestZeroShift checks that the zero-shift step keeps |det B| = prod |d_i| to a few units of rounding on a graded
// matrix, and that the product of the computed singular values matches it.
func TestZeroShift(t *testing.T) {
	n := 8
	d, e := make([]float64, n), make([]float64, n-1)
	det := 1.0
	for i := range d {
		d[i] = math.Pow(10, -2*float64(i))
		det *= d[i]
		if i < n-1 {
			e[i] = math.Pow(10, -2*float64(i)-1)
		}
	}
	d1, e1 := append([]float64(nil), d...), append([]float64(nil), e...)
	ZeroShiftStep(d1, e1, 0, n-1, nil, nil)
	p := 1.0
	for _, x := range d1 {
		p *= math.Abs(x)
	}
	if math.Abs(p/det-1) > 1e-14 {
		t.Errorf("zero-shift step: prod d = %v, det = %v", p, det)
	}
	tr, err := GolubReinsch(d, e, nil, nil)
	if err != nil {
		t.Fatal(err)
	}
	p = 1.0
	for _, x := range d {
		p *= math.Abs(x)
	}
	if math.Abs(p/det-1) > 1e-13 {
		t.Errorf("Golub-Reinsch: prod sigma = %v, det = %v", p, det)
	}
	zero := 0
	for _, z := range tr.Zero {
		if z {
			zero++
		}
	}
	if zero == 0 {
		t.Errorf("the graded matrix used no zero-shift step")
	}
}

// TestConvergence checks the run of fig:svdc-convergence: the bidiagonal matrix of the 10 by 8 matrix with the
// entries of LCG(80, 3), row by row.
func TestConvergence(t *testing.T) {
	A := mat.New(10, 8)
	copy(A.Data, LCG(80, 3))
	_, d, e, _ := Bidiagonalize(A)
	tr, err := GolubReinsch(d, e, nil, nil)
	if err != nil {
		t.Fatal(err)
	}
	t.Logf("steps %d, blocks %v", len(tr.Last), tr.Block)
	for s, v := range tr.Last {
		t.Logf("%2d %d %.3e", s+1, tr.Block[s], v)
	}
	want := []int{7, 7, 7, 6, 6, 6, 5, 5, 5, 5, 4, 4, 3, 2, 2, 1}
	if len(tr.Block) != len(want) {
		t.Fatalf("%d steps, want %d", len(tr.Block), len(want))
	}
	for i, b := range want {
		if tr.Block[i] != b {
			t.Fatalf("blocks %v, want %v", tr.Block, want)
		}
	}
	if l := tr.Last; l[0] < 1.5e-3 || l[0] > 2.5e-3 || l[1] < 1.5e-8 || l[1] > 2.5e-8 || l[2] > 1e-22 {
		t.Errorf("|e_7| after the first three steps: %v", l[:3])
	}
}

// TestBlur checks the numbers of Section 5.1: sigma_1, and how many values lie above 64 eps sigma_1 and 10^-8.
func TestBlur(t *testing.T) {
	s, err := Values(Blur(64, 3))
	if err != nil {
		t.Fatal(err)
	}
	above, tau := 0, 0
	for _, x := range s {
		if x > 64*Eps*s[0] {
			above++
		}
		if x > 1e-8 {
			tau++
		}
	}
	t.Logf("sigma_1 %.4f sigma_64 %.2e above %d tau %d", s[0], s[63], above, tau)
	if math.Abs(s[0]-0.9903) > 1e-4 || above != 57 || tau != 44 {
		t.Errorf("sigma_1 = %v, %d values above 64 eps sigma_1, %d above 1e-8", s[0], above, tau)
	}
}

// TestRegularization checks the numbers of Section 5.6.
func TestRegularization(t *testing.T) {
	A, x, b := Problem()
	U, s, V, _, err := SVD(A)
	if err != nil {
		t.Fatal(err)
	}
	relerr := func(y []float64) float64 {
		r := make([]float64, len(y))
		for i := range y {
			r[i] = y[i] - x[i]
		}
		return mat.Norm2(r) / mat.Norm2(x)
	}
	bestK, bestE := 0, math.Inf(1)
	for k := 1; k <= 64; k++ {
		if er := relerr(Filtered(U, s, V, b, TSVDFilter(s, k))); er < bestE {
			bestK, bestE = k, er
		}
	}
	lambdas := make([]float64, 601)
	for i := range lambdas {
		lambdas[i] = math.Pow(10, -6+float64(i)/100)
	}
	res, sol := LCurve(U, s, b, lambdas)
	c := Corner(lambdas, res, sol)
	ec := relerr(Filtered(U, s, V, b, TikhonovFilter(s, lambdas[c])))
	t.Logf("TSVD best k %d err %.3f; corner lambda %.3e err %.3f", bestK, bestE, lambdas[c], ec)
	if bestK != 23 || math.Abs(bestE-0.157) > 1e-3 || math.Abs(math.Log10(lambdas[c])+3) > 0.02 ||
		math.Abs(ec-0.205) > 1e-3 {
		t.Errorf("TSVD k %d err %v, corner %v err %v", bestK, bestE, lambdas[c], ec)
	}
	// The Tikhonov solution solves the stacked least squares problem: (AᵀA + lambda^2 I) x = Aᵀ b.
	l := 0.01
	xl := Filtered(U, s, V, b, TikhonovFilter(s, l))
	r := A.MulTVec(A.MulVec(xl))
	atb := A.MulTVec(b)
	for i := range r {
		r[i] += l*l*xl[i] - atb[i]
	}
	if mat.Norm2(r) > 1e-14 {
		t.Errorf("normal equations of Tikhonov: residual %g", mat.Norm2(r))
	}
}

func TestTLS(t *testing.T) {
	// Points on the line y = 2t + 1 with no error: TLS recovers it, and the correction is 0.
	A := mat.FromRows([][]float64{{0, 1}, {1, 1}, {2, 1}, {3, 1}})
	b := []float64{1, 3, 5, 7}
	x, s, err := TLS(A, b)
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(x[0]-2) > 1e-13 || math.Abs(x[1]-1) > 1e-13 || s > 1e-13 {
		t.Fatalf("x = %v, sigma = %g", x, s)
	}
	// With errors, x solves (AᵀA - sigma^2 I) x = Aᵀ b.
	rng := rand.New(rand.NewSource(5))
	A = randMat(20, 3, rng)
	b = make([]float64, 20)
	for i := range b {
		b[i] = A.At(i, 0) - 2*A.At(i, 1) + 0.5*A.At(i, 2) + 0.1*rng.NormFloat64()
	}
	x, s, err = TLS(A, b)
	if err != nil {
		t.Fatal(err)
	}
	r := A.MulTVec(A.MulVec(x))
	atb := A.MulTVec(b)
	for i := range r {
		r[i] += -s*s*x[i] - atb[i]
	}
	if mat.Norm2(r) > 1e-12 {
		t.Errorf("(AᵀA - s^2 I) x - Aᵀ b = %v", r)
	}
	// No solution: b is orthogonal to the columns, and A has a smaller last singular value.
	A = mat.FromRows([][]float64{{1, 0}, {0, 0.1}, {0, 0}})
	if _, _, err := TLS(A, []float64{0, 0, 1}); err != ErrNoTLS {
		t.Errorf("expected ErrNoTLS, got %v", err)
	}
}

func TestRandomized(t *testing.T) {
	// A 200 by 150 matrix with sigma_j = 0.85^(j-1), as in A2, Section 14.5.
	rng := rand.New(rand.NewSource(6))
	m, n := 200, 150
	Uq := orth(randMat(m, n, rng))
	Vq := orth(randMat(n, n, rng))
	sig := make([]float64, n)
	for j := range sig {
		sig[j] = math.Pow(0.85, float64(j))
	}
	A := mat.Mul(mat.Mul(Uq, mat.Diag(sig)), Vq.T())
	for _, q := range []int{0, 1} {
		U, s, V, err := Randomized(A, 10, 5, q, rng)
		if err != nil {
			t.Fatal(err)
		}
		E := mat.Sub(A, mat.Mul(mat.Mul(U, mat.Diag(s)), V.T()))
		es, _ := Values(E)
		t.Logf("q = %d: ||A - A_10|| / sigma_11 = %.3f", q, es[0]/sig[10])
		// The text quotes 1.18 for q = 0 and 1.001 for q = 1.
		if r := es[0] / sig[10]; (q == 0 && (r < 1.17 || r > 1.19)) || (q == 1 && (r < 1 || r > 1.002)) {
			t.Errorf("q = %d: error ratio %.4f", q, r)
		}
	}
}
