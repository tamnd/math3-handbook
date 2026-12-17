package norms

import (
	"math"
	"math/big"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C3/mat"
)

var inf = math.Inf(1)

func close(a, b, tol float64) bool { return math.Abs(a-b) <= tol*math.Max(1, math.Abs(b)) }

func TestPNorms(t *testing.T) {
	x := []float64{3, -4, 12}
	for _, c := range []struct{ p, want float64 }{{1, 19}, {2, 13}, {inf, 12}} {
		if got := PNorm(x, c.p); !close(got, c.want, 1e-15) {
			t.Errorf("‖x‖_%v = %v, want %v", c.p, got, c.want)
		}
	}
	// ‖x‖_∞ ≤ ‖x‖_p ≤ n^(1/p) ‖x‖_∞, and p ↦ ‖x‖_p does not increase.
	prev := inf
	for _, p := range []float64{1, 1.5, 2, 3, 4, 8, 16, inf} {
		v := PNorm(x, p)
		if v > prev*(1+1e-15) || v < 12 || v > math.Pow(3, 1/p)*12*(1+1e-15) {
			t.Errorf("p = %v: ‖x‖_p = %v", p, v)
		}
		prev = v
	}
}

func TestDualVector(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for trial := 0; trial < 50; trial++ {
		x := make([]float64, 5)
		for i := range x {
			x[i] = r.NormFloat64()
		}
		for _, p := range []float64{1, 1.5, 2, 3, inf} {
			y := DualVector(x, p)
			if !close(PNorm(y, Conjugate(p)), 1, 1e-13) || !close(mat.Dot(y, x), PNorm(x, p), 1e-13) {
				t.Fatalf("p = %v: ‖y‖_q = %v, yᵀx = %v, ‖x‖_p = %v", p, PNorm(y, Conjugate(p)), mat.Dot(y, x), PNorm(x, p))
			}
		}
	}
	if Conjugate(2) != 2 || Conjugate(3) != 1.5 || Conjugate(1) != inf || Conjugate(inf) != 1 {
		t.Fatal("conjugate exponents")
	}
}

func TestTwoNorm(t *testing.T) {
	A := mat.FromRows([][]float64{{1, 2}, {3, 4}})
	want := math.Sqrt((30 + math.Sqrt(884)) / 2) // σ₁² is the larger root of λ² − 30λ + 4
	s, _, steps := TwoNorm(A, 1e-15, 100)
	if !close(s, want, 1e-14) || steps > 20 {
		t.Fatalf("‖A‖₂ = %v in %d steps, want %v", s, steps, want)
	}
	if !close(want, 5.4649857, 1e-7) {
		t.Fatalf("σ₁ = %v", want)
	}
	// ‖A‖₂² ≤ ‖A‖₁ ‖A‖∞ and the bounds between the 2-norm and the Frobenius norm.
	if s*s > A.Norm1()*A.NormInf() || s > A.NormFro() || A.NormFro() > math.Sqrt2*s {
		t.Fatal("norm inequalities fail")
	}
	r := rand.New(rand.NewSource(3))
	for trial := 0; trial < 20; trial++ {
		B := mat.New(6, 4)
		for k := range B.Data {
			B.Data[k] = r.NormFloat64()
		}
		sv := SingularValues(B)
		s, _, _ := TwoNorm(B, 1e-14, 10000)
		if !close(s, sv[0], 1e-10) {
			t.Fatalf("power method %v, Jacobi %v", s, sv[0])
		}
		if !close(Schatten(sv, 2), B.NormFro(), 1e-13) || Schatten(sv, inf) != sv[0] {
			t.Fatal("Schatten 2 is not Frobenius")
		}
		if !close(KyFan(sv, 1), sv[0], 0) || !close(KyFan(sv, 4), Schatten(sv, 1), 1e-14) {
			t.Fatal("Ky Fan norms")
		}
		if s*s > B.Norm1()*B.NormInf()*(1+1e-14) {
			t.Fatal("‖B‖₂² > ‖B‖₁‖B‖∞")
		}
	}
}

func TestSchattenFigure(t *testing.T) {
	// The matrix of the figure has the singular values 3, 2 and 1.
	sv := SingularValues(mat.FromRows([][]float64{{3, 0, 0}, {0, 2, 0}, {0, 0, 1}}))
	if sv[0] != 3 || sv[1] != 2 || sv[2] != 1 {
		t.Fatal(sv)
	}
	if !close(Schatten(sv, 1), 6, 1e-15) || !close(Schatten(sv, 2), math.Sqrt(14), 1e-15) || Schatten(sv, inf) != 3 {
		t.Fatal("Schatten norms of diag(3, 2, 1)")
	}
	if KyFan(sv, 2) != 5 {
		t.Fatal("Ky Fan 2-norm")
	}
}

func TestHilbertExact(t *testing.T) {
	want := []string{"1", "27", "748", "28375", "943656", "29070279", "1970389773/2", "33872791095",
		"2199309082685/2", "35357439251992", "8635916503191952/7", "288081178160274733/7"}
	for n := 1; n <= 12; n++ {
		k := HilbertKappaInf(n)
		if k.RatString() != want[n-1] {
			t.Errorf("κ∞(H_%d) = %s, want %s", n, k.RatString(), want[n-1])
		}
		// The inverse has integer entries, and H X = I exactly.
		H := HilbertRat(n)
		X := InverseRat(H)
		for i := 0; i < n; i++ {
			for j := 0; j < n; j++ {
				if !X[i][j].IsInt() {
					t.Fatalf("n = %d: entry (%d, %d) of the inverse is %s", n, i, j, X[i][j].RatString())
				}
				s := new(big.Rat)
				for k := 0; k < n; k++ {
					s.Add(s, new(big.Rat).Mul(H[i][k], X[k][j]))
				}
				if s.Cmp(big.NewRat(int64(b2i(i == j)), 1)) != 0 {
					t.Fatalf("n = %d: (HX)_%d%d = %s", n, i, j, s.RatString())
				}
			}
		}
	}
	X2 := InverseRat(HilbertRat(2))
	if X2[0][0].RatString() != "4" || X2[0][1].RatString() != "-6" || X2[1][1].RatString() != "12" {
		t.Fatal("H₂⁻¹")
	}
	if InverseRat([][]*big.Rat{{big.NewRat(1, 1), big.NewRat(2, 1)}, {big.NewRat(2, 1), big.NewRat(4, 1)}}) != nil {
		t.Fatal("singular matrix not found")
	}
}

func b2i(b bool) int {
	if b {
		return 1
	}
	return 0
}

// TestHilbertDouble is the Compute exercise: κ∞(H_n) from an inverse computed in float64 against the exact value.
// The relative error stays near u κ∞ until κ∞ reaches about 1/u; after that the computed value is wrong.
func TestHilbertDouble(t *testing.T) {
	const u = 0x1p-53
	for n := 2; n <= 12; n++ {
		exact, _ := HilbertKappaInf(n).Float64()
		got, err := KappaInf(Hilbert(n))
		if err != nil {
			t.Fatal(err)
		}
		rel := math.Abs(got-exact) / exact
		t.Logf("n = %2d  exact %.6e  computed %.6e  relative error %.1e  u·κ %.1e", n, exact, got, rel, u*exact)
		if n <= 8 && rel > 1e-3 {
			t.Errorf("n = %d: relative error %.1e", n, rel)
		}
	}
	// The growth factor of κ∞(H_n) approaches (1 + √2)⁴ ≈ 33.97.
	r := new(big.Rat).Quo(HilbertKappaInf(12), HilbertKappaInf(11))
	f, _ := r.Float64()
	if f < 30 || f > 34 || !close(math.Pow(1+math.Sqrt2, 4), 33.97056, 1e-6) {
		t.Fatalf("κ∞(H₁₂)/κ∞(H₁₁) = %v", f)
	}
}

func TestHilbertSolve(t *testing.T) {
	// The Compute exercise: solve H_n x = H_n e by LU in double. The relative residual stays near u, and the
	// error stays below u·κ∞(H_n) but grows with it; at n = 12 no digit of x is correct.
	const u = 0x1p-53
	errs := map[int]float64{}
	for n := 2; n <= 13; n++ {
		H := Hilbert(n)
		e := make([]float64, n)
		for i := range e {
			e[i] = 1
		}
		b := H.MulVec(e)
		f, err := mat.Factor(H)
		if err != nil {
			t.Fatal(err)
		}
		x := f.Solve(b)
		r := H.MulVec(x)
		d := make([]float64, n)
		for i := range d {
			d[i] = x[i] - 1
			r[i] = b[i] - r[i]
		}
		k, _ := HilbertKappaInf(n).Float64()
		errs[n] = mat.NormInfVec(d)
		res := mat.NormInfVec(r) / mat.NormInfVec(b)
		t.Logf("n = %2d  error %.1e  residual %.1e  u·κ %.1e", n, errs[n], res, u*k)
		if res > 4*u || errs[n] > u*k {
			t.Errorf("n = %d: error %.1e, residual %.1e, u·κ %.1e", n, errs[n], res, u*k)
		}
	}
	if errs[8] > 1e-6 || errs[10] < 1e-4 || errs[10] > 1e-3 || errs[12] < 0.1 || errs[13] < 1 {
		t.Errorf("errors %v", errs)
	}
}

func TestExerciseNumbers(t *testing.T) {
	// A = [2 1; 1 1]: κ1 = κ∞ = 9, κ2 = (7+3√5)/2, cond(A) = 7, dist∞ = 1/3, dist2 = (3-√5)/2.
	A := mat.FromRows([][]float64{{2, 1}, {1, 1}})
	X, _ := mat.Inverse(A)
	k1, kinf := A.Norm1()*X.Norm1(), A.NormInf()*X.NormInf()
	sv := SingularValues(A)
	c, _ := Skeel(A)
	if !close(k1, 9, 1e-14) || !close(kinf, 9, 1e-14) || !close(sv[0]/sv[1], (7+3*math.Sqrt(5))/2, 1e-13) ||
		!close(c, 7, 1e-14) || !close(1/X.NormInf(), 1.0/3, 1e-14) || !close(sv[1], (3-math.Sqrt(5))/2, 1e-13) {
		t.Fatalf("κ1 %v κ∞ %v κ2 %v cond %v σ %v", k1, kinf, sv[0]/sv[1], c, sv)
	}
	// The nearest singular matrix in the ∞-norm, from the proof of Gastinel and Kahan: [2 4/3; 1 2/3].
	if d := 2*(2.0/3) - (4.0/3)*1; math.Abs(d) > 1e-15 {
		t.Fatalf("det %v", d)
	}
	// Column scaling: cond(A diag(1, t)) = max(3 + 2t, 3 + 4/t), smallest 3 + 2√2 at t = √2.
	for _, s := range []float64{0.5, 1, math.Sqrt2, 2, 10} {
		c, _ := Skeel(mat.Mul(A, mat.Diag([]float64{1, s})))
		if !close(c, math.Max(3+2*s, 3+4/s), 1e-13) {
			t.Fatalf("t = %v: cond %v", s, c)
		}
	}
	// B = [1 2; 3 4]: σ = 5.4650, 0.36597; ‖B‖_S1 = √34; κ2(B) = 14.933 and κ2(BᵀB) = κ2(B)² = 222.996.
	B := mat.FromRows([][]float64{{1, 2}, {3, 4}})
	sb := SingularValues(B)
	if !close(sb[0], 5.4650, 1e-4) || !close(sb[1], 0.36597, 1e-4) || !close(Schatten(sb, 1), math.Sqrt(34), 1e-13) ||
		!close(sb[0]/sb[1], 14.933, 1e-4) || !close(sb[0]*sb[0]/(sb[1]*sb[1]), 222.996, 1e-5) {
		t.Fatalf("σ(B) = %v", sb)
	}
	// Turing's numbers for H₂: N = ‖H₂‖_F‖H₂⁻¹‖_F/2 ≈ 9.667 and M = 2·1·12 = 24, against κ2(H₂) ≈ 19.28.
	H := Hilbert(2)
	K := mat.FromRows([][]float64{{4, -6}, {-6, 12}})
	sh := SingularValues(H)
	k2 := sh[0] / sh[1]
	N := H.NormFro() * K.NormFro() / 2
	M := 2 * H.NormMax() * K.NormMax()
	if !close(k2, 19.28, 1e-3) || !close(N, 9.667, 1e-3) || M != 24 || N < k2/2 || N > k2 || M > 2*k2 {
		t.Fatalf("κ2 %v N %v M %v", k2, N, M)
	}
	// The residual exercise: A = [1 1; 1 1+δ], b = (2, 2+δ), x̂ = (2, 0): residual δ, error 1, bound κ∞δ/(2+δ) = 2+δ.
	const d = 1e-6
	O := mat.FromRows([][]float64{{1, 1}, {1, 1 + d}})
	r := O.MulVec([]float64{2, 0})
	if r[0] != 2 || math.Abs((2+d-r[1])-d) > 1e-15 {
		t.Fatalf("residual %v", r)
	}
}

func TestOpening(t *testing.T) {
	// A = [1 1; 1 1+δ]: κ∞(A) = (2+δ)²/δ, and the right sides (2, 2+δ) and (2, 2+2δ) give (1, 1) and (0, 2).
	d := big.NewRat(1, 10_000_000_000)
	one := big.NewRat(1, 1)
	A := [][]*big.Rat{{one, one}, {one, new(big.Rat).Add(one, d)}}
	X := InverseRat(A)
	k := new(big.Rat).Mul(NormInfRat(A), NormInfRat(X))
	two := new(big.Rat).Add(one, one)
	tpd := new(big.Rat).Add(two, d)
	if k.Cmp(new(big.Rat).Quo(new(big.Rat).Mul(tpd, tpd), d)) != 0 {
		t.Fatalf("κ∞ = %s", k.RatString())
	}
	if f, _ := k.Float64(); !close(f, 4e10, 1e-9) {
		t.Fatalf("κ∞ ≈ %v", f)
	}
	for _, c := range []struct {
		b2     *big.Rat
		x1, x2 int64
	}{{tpd, 1, 1}, {new(big.Rat).Add(tpd, d), 0, 2}} {
		x1 := new(big.Rat).Add(new(big.Rat).Mul(X[0][0], two), new(big.Rat).Mul(X[0][1], c.b2))
		x2 := new(big.Rat).Add(new(big.Rat).Mul(X[1][0], two), new(big.Rat).Mul(X[1][1], c.b2))
		if x1.Cmp(big.NewRat(c.x1, 1)) != 0 || x2.Cmp(big.NewRat(c.x2, 1)) != 0 {
			t.Fatalf("x = (%s, %s)", x1.RatString(), x2.RatString())
		}
	}
	// κ∞ of [1 2; 3 4] is 7 · 3 = 21.
	if k, _ := KappaInf(mat.FromRows([][]float64{{1, 2}, {3, 4}})); !close(k, 21, 1e-14) {
		t.Fatalf("κ∞ = %v", k)
	}
}

func TestSkeelAndScaling(t *testing.T) {
	B := mat.FromRows([][]float64{{1, 2}, {3, 4}})
	cB, _ := Skeel(B)
	if !close(cB, 13, 1e-14) { // |B⁻¹||B| = [5 8; 3 5]
		t.Fatalf("cond(B) = %v, want 13", cB)
	}
	// The matrix of the scaling figure: κ∞ = 4 and cond = 101/29.
	F := mat.FromRows([][]float64{{4, 1, 0, 1}, {1, 4, 1, 0}, {0, 1, 4, 1}, {1, 0, 2, 5}})
	cF, _ := Skeel(F)
	kF, _ := KappaInf(F)
	if !close(cF, 101.0/29, 1e-13) || !close(kF, 4, 1e-13) {
		t.Fatalf("cond(F) = %v, κ∞(F) = %v, want 101/29 and 4", cF, kF)
	}
	r := rand.New(rand.NewSource(4))
	A := mat.New(5, 5)
	for k := range A.Data {
		A.Data[k] = r.NormFloat64()
	}
	cA, _ := Skeel(A)
	ka, _ := KappaInf(A)
	if cA > ka*(1+1e-12) {
		t.Fatal("cond(A) > κ∞(A)")
	}
	_, E := Equilibrate(A)
	ke, _ := KappaInf(E)
	if !close(ke, cA, 1e-10) {
		t.Fatalf("κ∞(DA) = %v, cond(A) = %v", ke, cA)
	}
	for k := 0; k <= 8; k++ {
		d := make([]float64, 5)
		for i := range d {
			d[i] = 1
		}
		d[0] = math.Pow(10, float64(k))
		DA := mat.Mul(mat.Diag(d), A)
		c, _ := Skeel(DA)
		kk, _ := KappaInf(DA)
		if !close(c, cA, 1e-9) || kk < cA*(1-1e-12) {
			t.Fatalf("k = %d: cond = %v, κ∞ = %v", k, c, kk)
		}
		// Any diagonal scaling gives κ∞(DA) ≥ cond(A).
		for i := range d {
			d[i] = math.Exp(r.NormFloat64())
		}
		kr, _ := KappaInf(mat.Mul(mat.Diag(d), A))
		if kr < cA*(1-1e-12) {
			t.Fatalf("κ∞(DA) = %v < cond(A) = %v", kr, cA)
		}
	}
}

func TestWorstPerturbation(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	for trial := 0; trial < 10; trial++ {
		A := mat.New(4, 4)
		for k := range A.Data {
			A.Data[k] = r.NormFloat64()
		}
		eps := 1e-6
		b, dA, db := WorstPerturbation(A, eps)
		kappa, _ := KappaInf(A)
		x, _ := mat.Inverse(A)
		xv := x.MulVec(b)
		f, _ := mat.Factor(mat.Add(A, dA))
		bb := make([]float64, len(b))
		for i := range b {
			bb[i] = b[i] + db[i]
		}
		y := f.Solve(bb)
		for i := range y {
			y[i] -= xv[i]
		}
		got := mat.NormInfVec(y) / mat.NormInfVec(xv)
		bound := eps * kappa * (1 + mat.NormInfVec(b)/(A.NormInf()*mat.NormInfVec(xv))) / (1 - eps*kappa)
		if !close(dA.NormInf(), eps*A.NormInf(), 1e-14) || !close(got, bound, 1e-6) {
			t.Fatalf("κ = %v: ‖Δx‖/‖x‖ = %v, bound %v", kappa, got, bound)
		}
	}
}

func TestDistance(t *testing.T) {
	// Gastinel-Kahan in the 2-norm: the nearest singular matrix is at distance σ_min = 1/‖A⁻¹‖₂.
	A := mat.FromRows([][]float64{{1, 1}, {1, 1 + 1e-10}})
	sv := SingularValues(A)
	X, _ := mat.Inverse(A)
	svi := SingularValues(X)
	if !close(sv[len(sv)-1], 1/svi[0], 1e-4) || !close(sv[0], 2, 1e-9) || !close(sv[1], 5e-11, 1e-4) {
		t.Fatalf("σ = %v, 1/‖A⁻¹‖₂ = %v", sv, 1/svi[0])
	}
}
