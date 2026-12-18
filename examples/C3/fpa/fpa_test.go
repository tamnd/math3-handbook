package fpa

import (
	"math"
	"math/big"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C3/mat"
)

func shifted(c float64) []float64 { return []float64{c + 4, c + 7, c + 13, c + 16} }

func TestVariance(t *testing.T) {
	for k := 4; k <= 9; k++ {
		x := shifted(math.Pow(10, float64(k)))
		m, w := Welford(x)
		t.Logf("c = 1e%d: one pass %v, two passes %v, Welford %v (mean %v)", k, OnePass(x), TwoPass(x), w, m)
	}
	x8, x9 := shifted(1e8), shifted(1e9)
	if OnePass(x8) != 29.333333333333332 || OnePass(x9) != -170.66666666666666 {
		t.Errorf("one pass: %v %v", OnePass(x8), OnePass(x9))
	}
	if TwoPass(x8) != 30 || TwoPass(x9) != 30 {
		t.Errorf("two passes: %v %v", TwoPass(x8), TwoPass(x9))
	}
	if _, w := Welford(x8); w != 30 {
		t.Errorf("Welford 1e8: %v", w)
	}
	if _, w := Welford(x9); w != 30 {
		t.Errorf("Welford 1e9: %v", w)
	}
}

func TestFormats(t *testing.T) {
	for _, f := range []Format{Double, Single, Half, BFloat16} {
		t.Logf("%-8s u = 2^-%d = %.4g, max = %.6g, min normal = %.6g", f.Name, f.P, f.U(), f.Max(), f.MinNormal())
	}
	if Double.Max() != math.MaxFloat64 || Single.Max() != math.MaxFloat32 || Half.Max() != 65504 {
		t.Errorf("max: %v %v %v", Double.Max(), Single.Max(), Half.Max())
	}
	if BFloat16.Max() != 255*math.Ldexp(1, 120) {
		t.Errorf("bfloat16 max %v", BFloat16.Max())
	}
	rng := rand.New(rand.NewSource(1))
	for i := 0; i < 100000; i++ {
		x := rng.NormFloat64() * math.Pow(2, float64(rng.Intn(300)-150))
		if got, want := Single.Round(x), float64(float32(x)); got != want {
			t.Fatalf("single round %v: %v, float32 gives %v", x, got, want)
		}
		if Double.Round(x) != x {
			t.Fatalf("double round %v", x)
		}
	}
	t.Logf("fl(0.1): half %.20g, bfloat16 %.20g, single %.20g, double %.30g", Half.Round(0.1), BFloat16.Round(0.1),
		Single.Round(0.1), 0.1)
	if Half.Round(0.1) != 0.0999755859375 || BFloat16.Round(0.1) != 0.10009765625 {
		t.Errorf("fl(0.1): %v %v", Half.Round(0.1), BFloat16.Round(0.1))
	}
	if Half.Round(65519) != 65504 || !math.IsInf(Half.Round(65520), 1) {
		t.Errorf("half overflow: %v %v", Half.Round(65519), Half.Round(65520))
	}
	if Half.Round(2049) != 2048 || Half.Round(2051) != 2052 || Half.Round(1e-8) != 0 ||
		Half.Round(math.Ldexp(1, -24)) != math.Ldexp(1, -24) {
		t.Errorf("half: %v %v %v", Half.Round(2049), Half.Round(2051), Half.Round(1e-8))
	}
	// The toy format of the figure c3-bks-floats: 3 bits, exponents -1 to 2.
	toy := Format{Name: "toy", P: 3, Emin: -1, Emax: 2}
	if toy.Max() != 7 || toy.MinNormal() != 0.5 || toy.Round(5.5) != 6 || toy.Round(4.5) != 4 {
		t.Errorf("toy: %v %v %v %v", toy.Max(), toy.MinNormal(), toy.Round(5.5), toy.Round(4.5))
	}
}

func TestSumOnes(t *testing.T) {
	if s := Half.SumOnes(4096, nil); s != 2048 {
		t.Errorf("half, to nearest: %v", s)
	}
	if s := BFloat16.SumOnes(4096, nil); s != 256 {
		t.Errorf("bfloat16, to nearest: %v", s)
	}
	for seed := int64(1); seed <= 5; seed++ {
		h := Half.SumOnes(4096, rand.New(rand.NewSource(seed)))
		b := BFloat16.SumOnes(4096, rand.New(rand.NewSource(seed)))
		t.Logf("seed %d: stochastic half %v, bfloat16 %v", seed, h, b)
		if math.Abs(h-4096) > 128 || math.Abs(b-4096) > 1024 {
			t.Errorf("stochastic sums too far from 4096: %v %v", h, b)
		}
	}
	// The mean of stochastic rounding is x.
	rng := rand.New(rand.NewSource(2))
	sum := 0.0
	for i := 0; i < 100000; i++ {
		sum += Half.RoundStochastic(2049, rng)
	}
	if m := sum / 100000; math.Abs(m-2049) > 0.02 {
		t.Errorf("mean of stochastic rounding of 2049: %v", m)
	}
}

func TestGammaRules(t *testing.T) {
	for _, u := range []float64{Double.U(), Single.U(), Half.U(), BFloat16.U()} {
		for m := 1; m <= 20; m++ {
			for n := 1; n <= 20; n++ {
				if float64(m+n)*u >= 1 {
					continue
				}
				gm, gn := Gamma(m, u), Gamma(n, u)
				if gm+gn+gm*gn > Gamma(m+n, u)*(1+1e-12) {
					t.Errorf("u=%v m=%d n=%d", u, m, n)
				}
				if float64(m)*gn > Gamma(m*n, u)*(1+1e-12) && float64(m*n)*u < 1 {
					t.Errorf("m gamma_n: u=%v m=%d n=%d", u, m, n)
				}
				if gn+u > Gamma(n+1, u)*(1+1e-12) {
					t.Errorf("gamma_n + u: u=%v n=%d", u, n)
				}
			}
		}
	}
	// The Lean exercise: (1 + u)^2 - 1 <= gamma_2.
	for _, u := range []float64{Double.U(), Half.U(), 0.1, 0.4} {
		if (1+u)*(1+u)-1 > 2*u/(1-2*u) {
			t.Errorf("gamma_2 for u = %v", u)
		}
	}
}

func rand32(rng *rand.Rand, n int, signed bool) []float32 {
	x := make([]float32, n)
	for i := range x {
		v := rng.Float32()
		if signed {
			v = 2*v - 1
		}
		x[i] = v
	}
	return x
}

func TestDotError(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	u := Single.U()
	for _, n := range []int{10, 100, 1000, 10000, 100000, 1000000} {
		x, y := rand32(rng, n, false), rand32(rng, n, false)
		s, abs := DotExact(x, y)
		e := math.Abs(float64(Dot32(x, y))-s) / abs
		t.Logf("n = %7d: relative error %.3g = %.3g u = %.3g sqrt(n) u", n, e, e/u, e/(math.Sqrt(float64(n))*u))
		if e > Gamma(n, u) {
			t.Errorf("n = %d: error %v above gamma_n %v", n, e, Gamma(n, u))
		}
	}
}

func randMat32(rng *rand.Rand, n int, signed bool) *Mat32 {
	return &Mat32{N: n, Data: rand32(rng, n*n, signed)}
}

func TestMatmul(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	u := Single.U()
	for _, n := range []int{8, 32, 128, 256} {
		A, B := randMat32(rng, n, true), randMat32(rng, n, true)
		Ch := MulClassical(A, B)
		C, CA := MulExact(A, B)
		worst := 0.0
		for i := 0; i < n*n; i++ {
			r := math.Abs(float64(Ch.Data[i])-C.Data[i]) / CA.Data[i]
			worst = math.Max(worst, r)
		}
		t.Logf("n = %3d: max |C - fl(AB)|_ij / (|A||B|)_ij = %.3g u (gamma_n = %.3g u)", n, worst/u, Gamma(n, u)/u)
		if worst > Gamma(n, u) {
			t.Errorf("n = %d: %v above gamma_n", n, worst)
		}
	}
}

func TestStrassen(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	u := Single.U()
	n := 256
	A, B := randMat32(rng, n, false), randMat32(rng, n, false)
	C, _ := MulExact(A, B)
	amax, bmax := 0.0, 0.0
	for i := range A.Data {
		amax = math.Max(amax, math.Abs(float64(A.Data[i])))
		bmax = math.Max(bmax, math.Abs(float64(B.Data[i])))
	}
	for l := 0; l <= 6; l++ {
		Ch := MulStrassen(A, B, l)
		e := 0.0
		for i := range Ch.Data {
			e = math.Max(e, math.Abs(float64(Ch.Data[i])-C.Data[i]))
		}
		n0 := float64(n >> uint(l))
		bound := (math.Pow(float64(n)/n0, math.Log2(12))*(n0*n0+5*n0) - 5*float64(n)) * u * amax * bmax
		t.Logf("levels %d (n0 = %v): max error %.3g = %.3g u ||A|| ||B||, bound %.3g u ||A|| ||B||", l, n0, e,
			e/(u*amax*bmax), bound/(u*amax*bmax))
		if e > bound {
			t.Errorf("levels %d: error above the bound", l)
		}
	}
}

func TestOuterProduct(t *testing.T) {
	a := 1 + math.Ldexp(1, -52)
	x, y := []float64{1, a}, []float64{1, a}
	C := [2][2]float64{}
	for i := 0; i < 2; i++ {
		for j := 0; j < 2; j++ {
			C[i][j] = float64(x[i] * y[j])
		}
	}
	r := func(v float64) *big.Rat { return new(big.Rat).SetFloat64(v) }
	det := new(big.Rat).Sub(new(big.Rat).Mul(r(C[0][0]), r(C[1][1])), new(big.Rat).Mul(r(C[0][1]), r(C[1][0])))
	want := new(big.Rat).SetFrac(big.NewInt(-1), new(big.Int).Lsh(big.NewInt(1), 104))
	if det.Cmp(want) != 0 {
		t.Errorf("det of fl(x y^T) = %v, want -2^-104", det)
	}
	if C[1][1] != 1+math.Ldexp(1, -51) {
		t.Errorf("fl(a^2) = %v", C[1][1])
	}
}

func TestBackwardErrors(t *testing.T) {
	// The 2 by 2 example of the text and the exercises.
	A := mat.FromRows([][]float64{{1, 2}, {3, 4}})
	b := []float64{3, 7}
	y := []float64{1.01, 0.99}
	eta, omega := NormwiseBackwardError(A, y, b), ComponentwiseBackwardError(A, y, b)
	t.Logf("2 by 2: r = %v, eta = %.6g, omega = %.6g", Residual(A, y, b), eta, omega)
	if math.Abs(eta-0.01/(7*1.01+7)) > 1e-15 || math.Abs(omega-0.01/(1.01+2*0.99+3)) > 1e-15 {
		t.Errorf("2 by 2: eta %v omega %v", eta, omega)
	}
	// The perturbations of the two proofs attain the two backward errors.
	r := Residual(A, y, b) // (0.01, 0.01) up to rounding
	den := A.NormInf()*mat.NormInfVec(y) + mat.NormInfVec(b)
	// A dual vector of y in the inf-norm: z = e_1 / 1, since |y_1| = ||y||_inf; so ΔA = (‖A‖‖y‖/den) r z^T / ‖y‖.
	z := []float64{1 / y[0], 0}
	dA := mat.New(2, 2)
	for i := 0; i < 2; i++ {
		for j := 0; j < 2; j++ {
			dA.Set(i, j, A.NormInf()*mat.NormInfVec(y)/den*r[i]*z[j])
		}
	}
	db := []float64{-mat.NormInfVec(b) / den * r[0], -mat.NormInfVec(b) / den * r[1]}
	lhs := mat.Add(A, dA).MulVec(y)
	for i := range lhs {
		if math.Abs(lhs[i]-(b[i]+db[i])) > 1e-14 {
			t.Errorf("Rigal-Gaches perturbation: row %d", i)
		}
	}
	if math.Abs(dA.NormInf()/A.NormInf()-eta) > 1e-14 || math.Abs(mat.NormInfVec(db)/mat.NormInfVec(b)-eta) > 1e-14 {
		t.Errorf("Rigal-Gaches sizes %v %v %v", dA.NormInf()/A.NormInf(), mat.NormInfVec(db)/mat.NormInfVec(b), eta)
	}

	// The family of the figure c3-bks-oettli-prager: A = [1 1 1/2; 1 e e; 1/2 e 2e] and x = (e, 1, 1). Partial
	// pivoting gives a normwise backward error below u, a componentwise backward error near u/e, and one step of
	// refinement brings the componentwise error down to about u for e down to 10^-8.
	for k := 0; k <= 14; k++ {
		e := math.Pow(10, -float64(k))
		A := mat.FromRows([][]float64{{1, 1, 0.5}, {1, e, e}, {0.5, e, 2 * e}})
		x := []float64{e, 1, 1}
		bs := A.MulVec(x)
		f, err := mat.Factor(A)
		if err != nil {
			t.Fatal(err)
		}
		y := f.Solve(bs)
		y1 := Refine(f, A, y, bs)
		u := Double.U()
		eta, w, w1 := NormwiseBackwardError(A, y, bs), ComponentwiseBackwardError(A, y, bs),
			ComponentwiseBackwardError(A, y1, bs)
		t.Logf("e = 1e-%d: eta = %.3g u, omega = %.3g u, omega after one refinement = %.3g u", k, eta/u, w/u, w1/u)
		if eta > u {
			t.Errorf("k = %d: eta = %v u", k, eta/u)
		}
		if k >= 3 && k <= 9 && w < 0.05*u/e {
			t.Errorf("k = %d: omega = %v u, not near u/e", k, w/u)
		}
		if k <= 8 && w1 > 2*u {
			t.Errorf("k = %d: omega after refinement = %v u", k, w1/u)
		}
	}
}

func bigF(v float64) *big.Float { return new(big.Float).SetPrec(512).SetFloat64(v) }

func TestRunningDot(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for _, n := range []int{100, 10000, 1000000} {
		x, y := make([]float64, n), make([]float64, n)
		for i := range x {
			x[i], y[i] = rng.NormFloat64(), rng.NormFloat64()
		}
		s, bound := DotRunning(x, y)
		ex, abs := bigF(0), 0.0
		for i := range x {
			ex.Add(ex, new(big.Float).SetPrec(512).Mul(bigF(x[i]), bigF(y[i])))
			abs += math.Abs(x[i] * y[i])
		}
		exf, _ := ex.Float64()
		err := math.Abs(s - exf)
		a := Gamma(n, Double.U()) * abs
		t.Logf("n = %7d: error %.3g, running bound %.3g, a priori bound gamma_n sum|x_i y_i| %.3g", n, err, bound, a)
		if err > bound || bound > a {
			t.Errorf("n = %d: error %v bound %v a priori %v", n, err, bound, a)
		}
	}
}

// exactLowerSolve solves Lx = b in 512-bit arithmetic.
func exactLowerSolve(L *mat.Dense, b []float64) []*big.Float {
	n := L.Rows
	x := make([]*big.Float, n)
	for i := 0; i < n; i++ {
		s := bigF(b[i])
		for j := 0; j < i; j++ {
			s.Sub(s, new(big.Float).SetPrec(512).Mul(bigF(L.At(i, j)), x[j]))
		}
		x[i] = s.Quo(s, bigF(L.At(i, i)))
	}
	return x
}

func TestTriangular(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for _, n := range []int{10, 20, 40, 60} {
		L := mat.New(n, n)
		for i := 0; i < n; i++ {
			for j := 0; j <= i; j++ {
				L.Set(i, j, rng.NormFloat64())
			}
		}
		b := make([]float64, n)
		for i := range b {
			b[i] = rng.NormFloat64()
		}
		xe := exactLowerSolve(L, b)
		// The inverse in 512-bit arithmetic, column by column, for kappa and cond.
		Linv := mat.New(n, n)
		for c := 0; c < n; c++ {
			e := make([]float64, n)
			e[c] = 1
			col := exactLowerSolve(L, e)
			for i := range col {
				v, _ := col[i].Float64()
				Linv.Set(i, c, v)
			}
		}
		xf := make([]float64, n)
		for i := range xf {
			xf[i], _ = xe[i].Float64()
		}
		kappa := L.NormInf() * Linv.NormInf()
		ax := make([]float64, n)
		for i := range ax {
			ax[i] = math.Abs(xf[i])
		}
		condx := mat.NormInfVec(Linv.Abs().MulVec(L.Abs().MulVec(ax))) / mat.NormInfVec(xf)
		condL := mat.Mul(Linv.Abs(), L.Abs()).NormInf()
		xh := ForwardSubst(L, b)
		d := make([]float64, n)
		for i := range d {
			d[i] = xh[i] - xf[i]
		}
		e := mat.NormInfVec(d) / mat.NormInfVec(xf)
		t.Logf("n = %d: kappa_inf %.3g, cond(L) %.3g, cond(L, x) %.3g, error %.3g = %.3g u", n, kappa, condL, condx,
			e, e/Double.U())
		g := Gamma(n, Double.U())
		if g*condL < 1 && e > condx*g/(1-condL*g) {
			t.Errorf("n = %d: error above the bound", n)
		}
	}
}

// harmonic adds 1/k for k = 1, ..., n in the format, rounding each term and each partial sum to nearest
// (rng == nil) or stochastically. It returns the sum and the first k at which the sum to nearest stops changing.
func harmonic(f Format, n int, rng *rand.Rand) (s float64, stall int) {
	for k := 1; k <= n; k++ {
		var next float64
		if rng == nil {
			next = f.Round(s + f.Round(1/float64(k)))
		} else {
			next = f.RoundStochastic(s+f.RoundStochastic(1/float64(k), rng), rng)
		}
		if next == s && stall == 0 {
			stall = k
		}
		s = next
	}
	return s, stall
}

// TestExerciseNumbers checks the numbers of the exercises of Chapter 2.
func TestExerciseNumbers(t *testing.T) {
	// exr:bks-formats-by-hand and exr:bks-tenth.
	if Half.Max() != 65504 || Half.MinNormal() != math.Ldexp(1, -14) || BFloat16.U() != 1.0/256 {
		t.Errorf("half and bfloat16 ranges: %v %v %v", Half.Max(), Half.MinNormal(), BFloat16.U())
	}
	if v := BFloat16.Max(); math.Abs(v-3.3895313892515355e38) > 1e24 {
		t.Errorf("bfloat16 max: %v", v)
	}
	if h, b := Half.Round(0.1), BFloat16.Round(0.1); h != 819.0/8192 || b != 205.0/2048 {
		t.Errorf("fl(0.1): half %v, bfloat16 %v", h, b)
	}
	// exr:bks-gamma-numbers: the largest n with gamma_n < 0.1.
	for _, c := range []struct {
		f Format
		n int
	}{{Half, 186}, {BFloat16, 23}} {
		if Gamma(c.n, c.f.U()) >= 0.1 || Gamma(c.n+1, c.f.U()) < 0.1 {
			t.Errorf("%s: gamma threshold is not %d", c.f.Name, c.n)
		}
	}
	// exr:bks-eta-by-hand.
	A := mat.FromRows([][]float64{{2, 1}, {1, 1}})
	y, b := []float64{1.01, 0.99}, []float64{3, 2}
	eta, omega := NormwiseBackwardError(A, y, b), ComponentwiseBackwardError(A, y, b)
	t.Logf("eta %.6g (1/603 = %.6g), omega %.6g (1/601 = %.6g)", eta, 1.0/603, omega, 1.0/601)
	if math.Abs(eta-1.0/603) > 1e-12 || math.Abs(omega-1.0/601) > 1e-12 {
		t.Errorf("eta %v, omega %v", eta, omega)
	}
	// exr:bks-kahan-determinant: ad − bc with a = 1 + 2^-30, d = 1 − 2^-30, b = c = 1.
	a, d := 1+math.Ldexp(1, -30), 1-math.Ldexp(1, -30)
	naive := float64(a*d) - 1 // the conversion forbids a fused multiply-add
	w := 1.0 * 1.0
	e := math.FMA(-1, 1, w)
	kahan := math.FMA(a, d, -w) + e
	if naive != 0 || kahan != -math.Ldexp(1, -60) {
		t.Errorf("determinant: naive %v, Kahan %v", naive, kahan)
	}
	// exr:bks-harmonic-compute.
	s, stall := harmonic(Half, 10000, nil)
	t.Logf("half, to nearest: sum %v, stalls at k = %d; exact %.6f", s, stall, 9.787606036044348)
	if s != 7.0859375 || stall != 513 {
		t.Errorf("harmonic sum to nearest: %v, %d", s, stall)
	}
	for seed := int64(1); seed <= 5; seed++ {
		s, _ := harmonic(Half, 10000, rand.New(rand.NewSource(seed)))
		t.Logf("seed %d: stochastic %v, error %.3g", seed, s, s-9.787606036044348)
		if math.Abs(s-9.787606036044348) > 0.2 {
			t.Errorf("stochastic harmonic sum %v", s)
		}
	}
}
