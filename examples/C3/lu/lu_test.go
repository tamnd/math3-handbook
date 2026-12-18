package lu

import (
	"math"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C3/mat"
	"github.com/tamnd/math3-handbook/examples/C3/norms"
)

func maxAbsDiff(A, B *mat.Dense) float64 {
	return mat.Sub(A, B).NormMax()
}

// permRows returns PA for the row order p.
func permRows(A *mat.Dense, p []int) *mat.Dense {
	B := mat.New(A.Rows, A.Cols)
	for i := range p {
		copy(B.Row(i), A.Row(p[i]))
	}
	return B
}

// permCols returns AQ for the column order q.
func permCols(A *mat.Dense, q []int) *mat.Dense {
	B := mat.New(A.Rows, A.Cols)
	for i := 0; i < A.Rows; i++ {
		for j := range q {
			B.Set(i, j, A.At(i, q[j]))
		}
	}
	return B
}

// TestWilkinsonGrowth checks thm:luc-wilkinson-matrix: partial pivoting makes no exchanges on W_n, the last column
// of U is (1, 2, 4, ..., 2^{n-1}), the growth is 2^{n-1} exactly for n up to 20, and the inverse is the matrix V
// of the proof, so that the condition number in the infinity norm is n.
func TestWilkinsonGrowth(t *testing.T) {
	for n := 2; n <= 20; n++ {
		W := Wilkinson(n)
		f, err := Factor(W, Partial)
		if err != nil {
			t.Fatal(err)
		}
		for i, v := range f.P {
			if v != i {
				t.Fatalf("n=%d: a row exchange", n)
			}
		}
		for i := 0; i < n; i++ {
			if f.F.At(i, n-1) != math.Ldexp(1, i) {
				t.Fatalf("n=%d: u_{%d,n} = %g", n, i+1, f.F.At(i, n-1))
			}
			for j := 0; j < i; j++ {
				if f.F.At(i, j) != -1 {
					t.Fatalf("n=%d: l_{%d,%d} = %g", n, i+1, j+1, f.F.At(i, j))
				}
			}
		}
		if f.Growth != math.Ldexp(1, n-1) {
			t.Fatalf("n=%d: growth %g", n, f.Growth)
		}
		// The inverse V: row i < n has 1/2 on the diagonal, -2^{i-j-1} for i < j < n and -2^{i-n} in column n;
		// the last row has 2^{-j} in column j < n and 2^{1-n} in column n (counting from 1).
		V := mat.New(n, n)
		for i := 1; i < n; i++ {
			V.Set(i-1, i-1, 0.5)
			for j := i + 1; j < n; j++ {
				V.Set(i-1, j-1, -math.Ldexp(1, i-j-1))
			}
			V.Set(i-1, n-1, -math.Ldexp(1, i-n))
		}
		for j := 1; j < n; j++ {
			V.Set(n-1, j-1, math.Ldexp(1, -j))
		}
		V.Set(n-1, n-1, math.Ldexp(1, 1-n))
		if d := maxAbsDiff(mat.Mul(W, V), mat.Identity(n)); d != 0 {
			t.Fatalf("n=%d: WV - I = %g", n, d)
		}
		if W.NormInf() != float64(n) || V.NormInf() != 1 {
			t.Fatalf("n=%d: norms %g %g", n, W.NormInf(), V.NormInf())
		}
	}
	for _, s := range []Pivoting{Rook, Complete} {
		for n := 2; n <= 20; n++ {
			f, _ := Factor(Wilkinson(n), s)
			if f.Growth != 2 {
				t.Fatalf("strategy %d, n=%d: growth %g", s, n, f.Growth)
			}
		}
	}
	t.Logf("2^59 = %.4g", math.Ldexp(1, 59))
}

// TestWilkinsonSolve is the opening of the chapter: W_60 x = b with x = (1, ..., 1) by partial pivoting in double
// precision. The computed solution has no correct digit in its last entries.
func TestWilkinsonSolve(t *testing.T) {
	for _, n := range []int{20, 40, 50, 55, 60} {
		W := Wilkinson(n)
		x := make([]float64, n)
		for i := range x {
			x[i] = 1
		}
		b := W.MulVec(x)
		f, _ := Factor(W, Partial)
		y := f.Solve(b)
		e := 0.0
		for i := range y {
			e = math.Max(e, math.Abs(y[i]-1))
		}
		t.Logf("n=%d: error %.3g; last entries %v", n, e, y[n-12:])
		if n == 60 { // x_54, ..., x_59 come out as 0, the other entries as 1
			for i, v := range y {
				if want := 1.0; (i >= 53 && i <= 58 && v != 0) || ((i < 53 || i > 58) && v != want) {
					t.Fatalf("n=60: x_%d = %g", i+1, v)
				}
			}
		}
		if n == 20 && e > 1e-10 {
			t.Fatalf("n=20: error %g", e)
		}
		xs := make([]float64, n) // the solution x_i = sin i
		for i := range xs {
			xs[i] = math.Sin(float64(i + 1))
		}
		ys := f.Solve(W.MulVec(xs))
		es := 0.0
		for i := range ys {
			es = math.Max(es, math.Abs(ys[i]-xs[i]))
		}
		t.Logf("n=%d: x_i = sin i, relative error %.3g", n, es/mat.NormInfVec(xs))
		// Complete pivoting on the same matrix gives the answer to full accuracy.
		fc, _ := Factor(W, Complete)
		yc := fc.Solve(b)
		ec := 0.0
		for i := range yc {
			ec = math.Max(ec, math.Abs(yc[i]-1))
		}
		if ec > 1e-13 {
			t.Fatalf("n=%d complete: error %g", n, ec)
		}
	}
}

// TestRandomGrowth measures the growth of matrices with standard normal entries under the three strategies.
func TestRandomGrowth(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for _, n := range []int{10, 50, 100, 200} {
		var g [4]float64
		scans := 0.0
		const m = 10
		for s := 0; s < m; s++ {
			A := Gaussian(n, rng)
			for _, piv := range []Pivoting{Partial, Rook, Complete} {
				f, err := Factor(A, piv)
				if err != nil {
					t.Fatal(err)
				}
				g[piv] += f.Growth / m
				if piv == Rook {
					scans += float64(f.Scans) / float64(m*n)
				}
				r := mat.Sub(mat.Mul(f.L(), f.U()), permCols(permRows(A, f.P), f.Q)).NormMax()
				if r > 1e-12*float64(n) {
					t.Fatalf("n=%d: residual %g", n, r)
				}
			}
		}
		t.Logf("n=%d: mean growth partial %.3g rook %.3g complete %.3g", n, g[Partial], g[Rook], g[Complete])
		t.Logf("n=%d: rook pivoting scans %.3f rows and columns per step on average", n, scans)
		if scans > 4 {
			t.Fatalf("scans %g", scans)
		}
		if !(g[Complete] <= g[Rook] && g[Rook] <= g[Partial]) || g[Partial] > float64(n) {
			t.Fatalf("n=%d: growth %v", n, g)
		}
	}
}

// TestBlocked checks that right-looking blocked LU gives the factors of the unblocked form to rounding.
func TestBlocked(t *testing.T) {
	rng := rand.New(rand.NewSource(2))
	A := Gaussian(200, rng)
	f, _ := Factor(A, Partial)
	for _, nb := range []int{1, 8, 32, 64, 200} {
		g, err := Blocked(A, nb)
		if err != nil {
			t.Fatal(err)
		}
		for i := range f.P {
			if f.P[i] != g.P[i] {
				t.Fatalf("nb=%d: other pivots", nb)
			}
		}
		d := maxAbsDiff(f.F, g.F) / f.F.NormMax()
		t.Logf("nb=%d: largest difference of the factors %.2g", nb, d)
		if d > 1e-12 {
			t.Fatalf("nb=%d: %g", nb, d)
		}
	}
}

// TestBlasRatio checks prop:luc-blas-ratio: operations per number moved for axpy, the matrix-vector product and
// the matrix product of order n are 2n/(3n), 2n^2/(n^2 + 2n) and 2n^3/(4n^2).
func TestBlasRatio(t *testing.T) {
	for _, n := range []float64{10, 100, 1000} {
		r1, r2, r3 := 2*n/(3*n), 2*n*n/(n*n+2*n), 2*n*n*n/(4*n*n)
		t.Logf("n=%g: %.3g %.3g %.3g", n, r1, r2, r3)
		if r1 != 2.0/3 || r2 >= 2 || r3 != n/2 {
			t.Fatal(n)
		}
	}
}

// TestSchur checks the exercise numbers of the Schur complement, prop:luc-schur-det, thm:luc-schur-spd and
// prop:luc-dominance-kept.
func TestSchur(t *testing.T) {
	A := mat.FromRows([][]float64{{2, 1, 1}, {4, 3, 3}, {8, 7, 9}})
	S, _ := Schur(A, 1)
	want := mat.FromRows([][]float64{{1, 1}, {3, 5}})
	if maxAbsDiff(S, want) != 0 {
		t.Fatalf("Schur complement %v", S)
	}
	f, _ := Factor(A, None)
	det := f.F.At(0, 0) * f.F.At(1, 1) * f.F.At(2, 2)
	if det != 4 || 2*(S.At(0, 0)*S.At(1, 1)-S.At(0, 1)*S.At(1, 0)) != 4 {
		t.Fatalf("det %g", det)
	}
	rng := rand.New(rand.NewSource(3))
	for trial := 0; trial < 20; trial++ {
		n := 12
		B := Gaussian(n, rng)
		P := mat.Add(mat.Mul(B.T(), B), mat.Identity(n).Scale(1e-3)) // positive definite
		for k := 1; k < n; k++ {
			S, err := Schur(P, k)
			if err != nil {
				t.Fatal(err)
			}
			if d := maxAbsDiff(S, S.T()); d > 1e-10 {
				t.Fatalf("not symmetric: %g", d)
			}
			g, err := Factor(S, None) // positive pivots without pivoting: S is positive definite
			if err != nil {
				t.Fatal(err)
			}
			for i := 0; i < S.Rows; i++ {
				if g.F.At(i, i) <= 0 {
					t.Fatalf("pivot %g", g.F.At(i, i))
				}
			}
		}
		D := Gaussian(n, rng)
		for i := 0; i < n; i++ {
			s := 0.0
			for j := 0; j < n; j++ {
				if j != i {
					s += math.Abs(D.At(i, j))
				}
			}
			D.Set(i, i, s*(1+rng.Float64()/10)+1e-3) // strictly diagonally dominant by rows
		}
		for k := 1; k < n; k++ {
			S, _ := Schur(D, k)
			for i := 0; i < S.Rows; i++ {
				s := 0.0
				for j := 0; j < S.Cols; j++ {
					if j != i {
						s += math.Abs(S.At(i, j))
					}
				}
				if math.Abs(S.At(i, i)) <= s {
					t.Fatalf("k=%d: row %d not dominant", k, i)
				}
			}
		}
	}
}

// TestBunchKaufman checks the LDLᵀ factorization: the matrix with rows (0, 1) and (1, 0) gives one block of
// order 2, random symmetric matrices give P A Pᵀ = L D Lᵀ to rounding, and alpha solves 4a^2 - a - 1 = 0.
func TestBunchKaufman(t *testing.T) {
	if math.Abs(4*Alpha*Alpha-Alpha-1) > 1e-15 || math.Abs(Alpha-0.6404) > 1e-4 {
		t.Fatalf("alpha %g", Alpha)
	}
	if b := (1 + 1/Alpha) * (1 + 1/Alpha); math.Abs(b-(1+2/(1-Alpha))) > 1e-12 {
		t.Fatalf("two steps %g", b)
	}
	t.Logf("alpha = %.6f, 1 + 1/alpha = %.4f", Alpha, 1+1/Alpha)
	J := mat.FromRows([][]float64{{0, 1}, {1, 0}})
	f, err := BunchKaufman(J)
	if err != nil || f.Size[0] != 2 {
		t.Fatalf("J: %v %v", f, err)
	}
	if _, err := Factor(J, None); err == nil {
		t.Fatal("J has an LU factorization without pivoting")
	}
	rng := rand.New(rand.NewSource(4))
	for _, n := range []int{5, 20, 100} {
		B := Gaussian(n, rng)
		A := mat.Add(B, B.T())
		f, err := BunchKaufman(A)
		if err != nil {
			t.Fatal(err)
		}
		R := mat.Mul(mat.Mul(f.L, f.D), f.L.T())
		r := maxAbsDiff(R, Permuted(A, f.P)) / A.NormMax()
		two := 0
		for _, s := range f.Size {
			if s == 2 {
				two++
			}
		}
		t.Logf("n=%d: residual %.2g, %d blocks of order 2, growth %.3g", n, r, two, f.Growth)
		if r > 1e-13*float64(n) {
			t.Fatalf("n=%d: residual %g", n, r)
		}
	}
}

// TestHager compares Hager's estimate of the 1-norm of the inverse with the exact value on the Hilbert matrices.
func TestHager(t *testing.T) {
	for n := 2; n <= 12; n++ {
		H := norms.Hilbert(n)
		f, _ := Factor(H, Partial)
		est, steps := f.InvNorm1Estimate()
		exact, _ := norms.NormInfRat(norms.InverseRat(norms.HilbertRat(n))).Float64() // H is symmetric
		r := est / exact
		t.Logf("n=%d: estimate %.6g exact %.6g ratio %.6f steps %d", n, est, exact, r, steps)
		if math.Abs(r-1) > 1e-6*math.Pow(10, float64(n)/2) {
			t.Fatalf("n=%d: ratio %g", n, r)
		}
	}
	// Random matrices: the estimate is never above the norm, and the test logs the smallest ratio.
	rng := rand.New(rand.NewSource(5))
	worst, mean, exact := 1.0, 0.0, 0
	for trial := 0; trial < 200; trial++ {
		A := Gaussian(20, rng)
		f, _ := Factor(A, Partial)
		est, _ := f.InvNorm1Estimate()
		Ai, _ := mat.Inverse(A)
		worst = math.Min(worst, est/Ai.Norm1())
		mean += est / Ai.Norm1() / 200
		if est >= Ai.Norm1()*(1-1e-12) {
			exact++
		}
		if est > Ai.Norm1()*(1+1e-10) {
			t.Fatalf("estimate above the norm: %g > %g", est, Ai.Norm1())
		}
	}
	t.Logf("random n=20: smallest ratio %.3f, mean ratio %.3f, exact in %d of 200", worst, mean, exact)
}

// TestRefine runs refinement with LU in single precision and the residual in double precision on matrices of
// order 100 with kappa_2 = 10^2, 10^6 and 10^10.
func TestRefine(t *testing.T) {
	n := 100
	for _, k := range []float64{2, 6, 10} {
		rng := rand.New(rand.NewSource(int64(k)))
		s := make([]float64, n)
		for i := range s {
			s[i] = math.Pow(10, -k*float64(i)/float64(n-1))
		}
		A := WithSingularValues(s, rng)
		x := make([]float64, n)
		for i := range x {
			x[i] = rng.NormFloat64()
		}
		b := A.MulVec(x)
		xs, err := Refine(A, b, 10)
		if err != nil {
			t.Fatal(err)
		}
		errs := make([]float64, len(xs))
		for i, y := range xs {
			e := 0.0
			for j := range y {
				e = math.Max(e, math.Abs(y[j]-x[j]))
			}
			errs[i] = e / mat.NormInfVec(x)
		}
		t.Logf("kappa=1e%g: errors %.2g", k, errs)
		f, err := Factor(A, Partial)
		if err != nil {
			t.Fatal(err)
		}
		y := f.Solve(b)
		e := 0.0
		for j := range y {
			e = math.Max(e, math.Abs(y[j]-x[j]))
		}
		e /= mat.NormInfVec(x)
		t.Logf("kappa=1e%g: LU in double precision, error %.2g", k, e)
		if k < 10 && (errs[10] > 10*e+1e-15 || errs[10] < e/100) {
			t.Fatalf("refined %g against double LU %g", errs[10], e)
		}
		switch k {
		case 2:
			if errs[3] > 1e-14 {
				t.Fatal(errs)
			}
		case 6:
			if errs[10] > 1e-9 || errs[0] < 1e-4 {
				t.Fatal(errs)
			}
		case 10:
			if errs[10] < 1e-2 {
				t.Fatal(errs)
			}
		}
	}
}

// TestExerciseNumbers checks the numbers of the exercises.
func TestExerciseNumbers(t *testing.T) {
	A := mat.FromRows([][]float64{{4, 3}, {6, 3}})
	f, _ := Factor(A, None)
	if f.F.At(1, 0) != 1.5 || f.F.At(1, 1) != -1.5 {
		t.Fatalf("no pivoting %v", f.F)
	}
	g, _ := Factor(A, Partial)
	if g.P[0] != 1 || math.Abs(g.F.At(1, 0)-2.0/3) > 1e-16 || g.F.At(1, 1) != 1 {
		t.Fatalf("partial %v", g.F)
	}
	f4, _ := Factor(Wilkinson(4), Partial)
	if f4.Growth != 8 {
		t.Fatal(f4.Growth)
	}
}

// TestBlockedFlops counts the flops of the three parts of right-looking blocked LU and checks that the panels do
// about n^2 b/2 flops, the triangular solves about n^2 b/2 and the updates about 2n^3/3, so that the fraction
// outside level 3 is about 3b/(4n).
func TestBlockedFlops(t *testing.T) {
	n, b := 1000, 64
	var panel, solve, update float64
	for k := 0; k < n; k += b {
		e := min(k+b, n)
		for j := k; j < e; j++ {
			m := float64(n - j - 1)         // rows below the pivot
			panel += m + 2*m*float64(e-j-1) // the multipliers and the update inside the panel
		}
		w := float64(e - k)
		r := float64(n - e)
		solve += w * (w - 1) * r // forward substitution with L11, r right sides
		update += 2 * w * r * r
	}
	total := panel + solve + update
	nf := float64(n)
	t.Logf("panel %.4g (n^2 b/2 = %.4g), solve %.4g, update %.4g (2n^3/3 = %.4g), total %.4g", panel,
		nf*nf*float64(b)/2, solve, update, 2*nf*nf*nf/3, total)
	t.Logf("fraction outside level 3: %.4f, 3b/(4n) = %.4f", panel/total, 3*float64(b)/(4*nf))
	if math.Abs(total-2*nf*nf*nf/3)/total > 0.01 || panel/total > 0.05 {
		t.Fatal(total, panel/total)
	}
}
