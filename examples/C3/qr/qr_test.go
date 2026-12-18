package qr

import (
	"math"
	"math/rand"
	"sort"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C3/mat"
	"github.com/tamnd/math3-handbook/examples/C3/norms"
)

const u = 0x1p-53

func TestHouse(t *testing.T) {
	for _, c := range []struct {
		x            []float64
		v1, beta, al float64
	}{
		{[]float64{3, 4}, 0.5, 1.6, -5},
		{[]float64{-3, 4}, -0.5, 1.6, 5},
	} {
		v, beta, alpha := House(c.x)
		if v[0] != 1 || v[1] != c.v1 || beta != c.beta || alpha != c.al {
			t.Fatalf("House(%v) = %v %v %v", c.x, v, beta, alpha)
		}
		y := append([]float64(nil), c.x...)
		applyRefl(v, beta, 0, y)
		if y[0] != alpha || math.Abs(y[1]) > 1e-15 {
			t.Fatalf("H x = %v", y)
		}
	}
}

func TestGivens(t *testing.T) {
	c, s, r := Givens(3, 4)
	if c != 0.6 || s != 0.8 || r != 5 {
		t.Fatalf("Givens(3, 4) = %v %v %v", c, s, r)
	}
	if math.Abs(-s*3+c*4) > 1e-15 {
		t.Fatalf("second entry %v", -s*3+c*4)
	}
	// The textbook formula r = sqrt(a^2 + b^2) overflows here; Givens does not.
	a, b := 3e200, 4e200
	naive := math.Sqrt(a*a + b*b)
	c, s, r = Givens(a, b)
	t.Logf("a, b = 3e200, 4e200: naive r = %v, Givens r = %v, c = %v, s = %v", naive, r, c, s)
	if !math.IsInf(naive, 1) || math.Abs(r-5e200) > 1e185 || c != 0.6 || s != 0.8 {
		t.Fatal("overflow test")
	}
	c, s, r = Givens(3e-200, 4e-200)
	t.Logf("a, b = 3e-200, 4e-200: naive r = %v, Givens r = %v", math.Sqrt(3e-200*3e-200+4e-200*4e-200), r)
	if math.Abs(r-5e-200) > 1e-214 {
		t.Fatal("underflow test")
	}
}

func gaussian(m, n int, rng *rand.Rand) *mat.Dense {
	A := mat.New(m, n)
	for i := range A.Data {
		A.Data[i] = rng.NormFloat64()
	}
	return A
}

func TestHouseholderQR(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	worstO, worstR := 0.0, 0.0
	for trial := 0; trial < 10; trial++ {
		m, n := 30+trial*5, 10+trial*2
		A := gaussian(m, n, rng)
		h := HouseholderQR(A)
		Q := h.Q()
		o := OrthLoss(Q) / (float64(n) * u)
		r := mat.Sub(A, mat.Mul(Q, h.R)).NormFro() / A.NormFro() / (float64(n) * u)
		worstO, worstR = math.Max(worstO, o), math.Max(worstR, r)
		if o > 10 || r > 10 {
			t.Fatalf("m=%d n=%d: ||I-QtQ||/(nu) = %.2f, ||A-QR||/(nu||A||) = %.2f", m, n, o, r)
		}
	}
	t.Logf("10 random matrices: largest ||I-QtQ||_2/(nu) = %.3f, largest ||A-QR||_F/(nu||A||_F) = %.3f", worstO, worstR)
}

func TestWY(t *testing.T) {
	rng := rand.New(rand.NewSource(2))
	m, n := 12, 4
	A := gaussian(m, n, rng)
	h := HouseholderQR(A)
	Y, T := h.WY()
	Qwy := mat.Sub(mat.Identity(m), mat.Mul(mat.Mul(Y, T), Y.T()))
	Q := h.Q()
	d := 0.0
	for i := 0; i < m; i++ {
		for j := 0; j < n; j++ {
			d = math.Max(d, math.Abs(Qwy.At(i, j)-Q.At(i, j)))
		}
	}
	o := OrthLoss(Qwy)
	t.Logf("compact WY: max |Q_WY - Q| = %.2e, ||I - Q_WYᵀQ_WY||_2 = %.2e", d, o)
	if d > 1e-14 || o > 1e-14 {
		t.Fatal("compact WY")
	}
	for i := 0; i < n; i++ {
		for j := 0; j < i; j++ {
			if T.At(i, j) != 0 {
				t.Fatal("T not upper triangular")
			}
		}
	}
}

func TestHessenbergQR(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	n := 8
	H := mat.New(n, n)
	for i := 0; i < n; i++ {
		for j := max(0, i-1); j < n; j++ {
			H.Set(i, j, rng.NormFloat64())
		}
	}
	R, cs, sn := HessenbergQR(H)
	// H = G_1ᵀ ... G_{n-1}ᵀ R: undo the rotations in reverse order.
	B := R.Copy()
	for k := n - 2; k >= 0; k-- {
		for j := 0; j < n; j++ {
			x, y := B.At(k, j), B.At(k+1, j)
			B.Set(k, j, cs[k]*x-sn[k]*y)
			B.Set(k+1, j, sn[k]*x+cs[k]*y)
		}
	}
	e := mat.Sub(H, B).NormFro() / H.NormFro()
	t.Logf("Hessenberg n=%d: %d rotations, ||H - QR||_F/||H||_F = %.2e", n, len(cs), e)
	if e > 1e-15 {
		t.Fatal("Hessenberg QR")
	}
	// R Q is again upper Hessenberg: apply the rotations from the right.
	RQ := R.Copy()
	for k := 0; k < n-1; k++ {
		for i := 0; i < n; i++ {
			x, y := RQ.At(i, k), RQ.At(i, k+1)
			RQ.Set(i, k, cs[k]*x+sn[k]*y)
			RQ.Set(i, k+1, -sn[k]*x+cs[k]*y)
		}
	}
	for i := 2; i < n; i++ {
		for j := 0; j < i-1; j++ {
			if RQ.At(i, j) != 0 {
				t.Fatalf("RQ(%d,%d) = %v", i, j, RQ.At(i, j))
			}
		}
	}
}

// lossTable returns ||I - QᵀQ||_2 for CGS, MGS, CGS2 and Householder QR on one matrix of condition kappa.
func lossTable(m, n int, kappa float64, seed int64) [4]float64 {
	A := WithCond(m, n, kappa, rand.New(rand.NewSource(seed)))
	Qc, _ := CGS(A)
	Qm, _ := MGS(A)
	Q2, _ := CGS2(A)
	Qh := HouseholderQR(A).Q()
	return [4]float64{OrthLoss(Qc), OrthLoss(Qm), OrthLoss(Q2), OrthLoss(Qh)}
}

func TestOpening(t *testing.T) {
	l := lossTable(60, 12, 1e6, 2)
	t.Logf("m=60 n=12 kappa=1e6: CGS %.1e, MGS %.1e, CGS2 %.1e, Householder %.1e; u kappa^2 = %.1e, u kappa = %.1e",
		l[0], l[1], l[2], l[3], u*1e12, u*1e6)
	if !(l[0] > 1e-6 && l[0] < 1e-3 && l[1] > 1e-12 && l[1] < 1e-9 && l[2] < 2e-15 && l[3] < 2e-15) {
		t.Fatal("orthogonality pattern")
	}
}

func TestOrthogonality(t *testing.T) {
	for e := 1; e <= 14; e++ {
		kappa := math.Pow(10, float64(e))
		l := lossTable(60, 12, kappa, int64(e))
		t.Logf("kappa=1e%02d  CGS %.2e  MGS %.2e  CGS2 %.2e  House %.2e", e, l[0], l[1], l[2], l[3])
		if l[1] > 100*u*kappa || l[3] > 1e-14 {
			t.Fatalf("kappa=1e%d: %v", e, l)
		}
		if kappa < 1e7 && l[0] > 100*u*kappa*kappa {
			t.Fatalf("CGS kappa=1e%d: %v", e, l[0])
		}
		if kappa < 1e7 && l[2] > 1e-14 {
			t.Fatalf("CGS2 kappa=1e%d: %v", e, l[2])
		}
	}
}

func TestKahan(t *testing.T) {
	n, theta := 50, 1.2
	K := Kahan(n, theta, 25)
	R, p := ColumnPivoting(K)
	for j := range p {
		if p[j] != j {
			t.Fatalf("column pivoting moved column %d", p[j])
		}
	}
	sv := norms.SingularValues(K)
	rnn := math.Abs(R.At(n-1, n-1))
	s := math.Sin(theta)
	t.Logf("Kahan n=%d theta=%.1f: |r_nn| = %.3e, s^(n-1) = %.3e, sigma_n = %.3e, sigma_{n-1} = %.3e, ratio = %.2e",
		n, theta, rnn, math.Pow(s, float64(n-1)), sv[n-1], sv[n-2], rnn/sv[n-1])
	if rnn/sv[n-1] < 1e6 || math.Abs(sv[n-1]-1.5561e-8) > 1e-12 {
		t.Fatal("Kahan ratio")
	}
	// A matrix of rank 3: column pivoting finds it.
	rng := rand.New(rand.NewSource(7))
	A := mat.Mul(gaussian(10, 3, rng), gaussian(3, 6, rng))
	R, _ = ColumnPivoting(A)
	d := make([]float64, 6)
	for i := range d {
		d[i] = math.Abs(R.At(i, i))
	}
	t.Logf("rank 3, 10 by 6: |r_ii| = %.2e", d)
	if d[2] < 1e-3 || d[3] > 1e-13 {
		t.Fatal("rank 3")
	}
}

// lsProblem returns A of condition kappa, x with ||x|| = 1, and b = Ax + r with r orthogonal to range(A) and
// ||r|| = rho. The vector r is built from the orthogonal matrix that defines A, not from a QR factorization of A.
func lsProblem(m, n int, kappa, rho float64, seed int64) (A *mat.Dense, x, b []float64) {
	rng := rand.New(rand.NewSource(seed))
	A, Perp := WithCondPerp(m, n, kappa, rng)
	x = make([]float64, n)
	for i := range x {
		x[i] = rng.NormFloat64()
	}
	nx := mat.Norm2(x)
	for i := range x {
		x[i] /= nx
	}
	w := make([]float64, m-n)
	for i := range w {
		w[i] = rng.NormFloat64()
	}
	z := Perp.MulVec(w)
	nz := mat.Norm2(z)
	b = A.MulVec(x)
	for i := range b {
		b[i] += rho * z[i] / nz
	}
	return A, x, b
}

func relErr(y, x []float64) float64 {
	d := make([]float64, len(x))
	for i := range d {
		d[i] = y[i] - x[i]
	}
	return mat.Norm2(d) / mat.Norm2(x)
}

func TestLeastSquares(t *testing.T) {
	for _, rho := range []float64{1e-10, 1} {
		for e := 1; e <= 9; e++ {
			kappa := math.Pow(10, float64(e))
			A, x, b := lsProblem(40, 10, kappa, rho, int64(10*e))
			eq := relErr(LSQR(A, b), x)
			en := math.NaN()
			if xn, err := LSNormal(A, b); err == nil {
				en = relErr(xn, x)
			}
			e1, es := math.NaN(), math.NaN()
			if xa, _, err := LSAugmented(A, b, 1); err == nil {
				e1 = relErr(xa, x)
			}
			if xa, _, err := LSAugmented(A, b, 1/kappa/math.Sqrt2); err == nil {
				es = relErr(xa, x)
			}
			t.Logf("rho=%g kappa=1e%d: QR %.1e  normal %.1e  augmented alpha=1 %.1e  alpha=sigma_n/sqrt2 %.1e", rho, e, eq, en, e1, es)
			bound := u * (kappa + kappa*kappa*rho)
			if eq > 100*bound {
				t.Fatalf("QR error %v > 100 (u kappa + u kappa^2 rho) = %v", eq, 100*bound)
			}
		}
	}
}

func TestAugmentedResidual(t *testing.T) {
	A, x, b := lsProblem(20, 5, 100, 0.5, 99)
	for _, alpha := range []float64{1, 0.01 / math.Sqrt2} {
		xa, r, err := LSAugmented(A, b, alpha)
		if err != nil {
			t.Fatal(err)
		}
		ax := A.MulVec(xa)
		res := make([]float64, len(b))
		for i := range b {
			res[i] = b[i] - ax[i]
		}
		d := make([]float64, len(b))
		for i := range d {
			d[i] = r[i] - res[i]
		}
		t.Logf("augmented alpha=%.4f: ||x - x*||/||x*|| = %.1e, ||r - (b - Ax)|| = %.1e, ||Aᵀr|| = %.1e",
			alpha, relErr(xa, x), mat.Norm2(d), mat.Norm2(A.MulTVec(r)))
		if relErr(xa, x) > 1e-12 || mat.Norm2(A.MulTVec(r)) > 1e-13 || mat.Norm2(d) > 1e-13 {
			t.Fatal("augmented system")
		}
	}
}

func TestAugmentedEigenvalues(t *testing.T) {
	// The eigenvalues of [alpha I, A; Aᵀ, 0] are alpha (m - n times) and alpha/2 ± sqrt(alpha²/4 + sigma_i²).
	m, n, kappa := 8, 3, 100.0
	A := WithCond(m, n, kappa, rand.New(rand.NewSource(4)))
	for _, alpha := range []float64{1, 0.01 / math.Sqrt2} {
		ev := SymEig(Augmented(A, alpha))
		want := []float64{}
		for i := 0; i < m-n; i++ {
			want = append(want, alpha)
		}
		for i := 0; i < n; i++ {
			s := math.Pow(kappa, -float64(i)/float64(n-1))
			d := math.Sqrt(alpha*alpha/4 + s*s)
			want = append(want, alpha/2+d, alpha/2-d)
		}
		sort.Float64s(ev)
		sort.Float64s(want)
		lo, hi := math.Inf(1), 0.0
		for i := range ev {
			if math.Abs(ev[i]-want[i]) > 1e-13 {
				t.Fatalf("alpha=%v: eigenvalue %v, want %v", alpha, ev[i], want[i])
			}
			lo, hi = math.Min(lo, math.Abs(ev[i])), math.Max(hi, math.Abs(ev[i]))
		}
		t.Logf("alpha=%.5f: kappa_2(K) = %.4g, kappa_2(A)^2 = %g, sqrt2 kappa_2(A) = %.4g", alpha, hi/lo, kappa*kappa, math.Sqrt2*kappa)
	}
}

// TestMGSPadded checks Theorem thm:qrl-mgs-householder in floating point: Householder QR of the matrix with an
// n by n block of zeros above A gives -R of modified Gram-Schmidt on A, beta_k = 1, and Householder vectors whose
// lower part is q_k, all bit for bit.
func TestMGSPadded(t *testing.T) {
	m, n := 20, 6
	for _, kappa := range []float64{1e2, 1e8, 1e14} {
		A := WithCond(m, n, kappa, rand.New(rand.NewSource(7)))
		Q, R := MGS(A)
		P := mat.New(n+m, n)
		for i := 0; i < m; i++ {
			for j := 0; j < n; j++ {
				P.Set(n+i, j, A.At(i, j))
			}
		}
		h := HouseholderQR(P)
		for k := 0; k < n; k++ {
			if h.Beta[k] != 1 {
				t.Fatalf("kappa=%g: beta_%d = %v", kappa, k, h.Beta[k])
			}
			v := h.V[k] // rows k .. n+m-1 of the padded matrix
			for i := 1; i < n-k; i++ {
				if v[i] != 0 {
					t.Fatalf("kappa=%g: v_%d has a nonzero in the zero block", kappa, k)
				}
			}
			for i := 0; i < m; i++ {
				if v[n-k+i] != Q.At(i, k) {
					t.Fatalf("kappa=%g: v_%d differs from q_%d in row %d", kappa, k, k, i)
				}
			}
			for j := k; j < n; j++ {
				if h.R.At(k, j) != -R.At(k, j) {
					t.Fatalf("kappa=%g: R_H(%d,%d) = %v, -R_MGS = %v", kappa, k, j, h.R.At(k, j), -R.At(k, j))
				}
			}
		}
		t.Logf("kappa=%.0e: R_H = -R_MGS, beta = 1 and v_k = (e_k, q_k) bit for bit; MGS loss %.2e", kappa, OrthLoss(Q))
	}
}
