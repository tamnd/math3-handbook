package pspec

import (
	"math"
	"math/cmplx"
	"testing"
)

// denseSigmaMin returns the smallest singular value of zI - A from the smallest eigenvalue of the Hermitian
// (zI - A)^H (zI - A), embedded as a real symmetric matrix and diagonalized by Jacobi.
func denseSigmaMin(A [][]float64, z complex128) float64 {
	n := len(A)
	M := czeros(n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			M[i][j] = complex(-A[i][j], 0)
		}
		M[i][i] += z
	}
	S := zeros(2 * n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			var h complex128
			for k := 0; k < n; k++ {
				h += cmplx.Conj(M[k][i]) * M[k][j]
			}
			S[i][j], S[n+i][n+j] = real(h), real(h)
			S[i][n+j], S[n+i][j] = -imag(h), imag(h)
		}
	}
	lam, _ := jacobi(S)
	lo := lam[0]
	for _, l := range lam {
		lo = math.Min(lo, l)
	}
	return math.Sqrt(math.Max(lo, 0))
}

func TestSchurTriangular(t *testing.T) {
	A := Grcar(12)
	T, err := Schur(A)
	if err != nil {
		t.Fatal(err)
	}
	tr := 0.0
	var sum complex128
	for i := range T {
		tr += A[i][i]
		sum += T[i][i]
		for j := 0; j < i; j++ {
			if T[i][j] != 0 {
				t.Fatalf("T[%d][%d] = %v", i, j, T[i][j])
			}
		}
	}
	if cmplx.Abs(sum-complex(tr, 0)) > 1e-12 {
		t.Fatalf("trace %v, sum of eigenvalues %v", tr, sum)
	}
}

func TestSigmaMinAgreesWithDense(t *testing.T) {
	A := Grcar(10)
	T, err := Schur(A)
	if err != nil {
		t.Fatal(err)
	}
	for _, z := range []complex128{0, 1 + 1i, 2 - 0.5i, -0.5 + 2i, 0.3 + 1.7i} {
		got, want := SigmaMin(T, z), denseSigmaMin(A, z)
		if math.Abs(got-want) > 1e-6*math.Max(want, 1e-3) {
			t.Fatalf("z = %v: Schur %g, dense %g", z, got, want)
		}
	}
	if s := SigmaMin(T, 0); math.Abs(s-denseSigmaMin(A, 0)) > 1e-8 {
		t.Fatalf("sigma_min(G) = %g", s)
	}
}

func TestJordanPseudospectrum(t *testing.T) {
	J := Jordan(16, 0)
	T, err := Schur(J)
	if err != nil {
		t.Fatal(err)
	}
	if s := SigmaMin(T, 0.1); s > 1e-16 || s < 0.9e-16 {
		t.Fatalf("sigma_min(0.1 I - J) = %g", s)
	}
	// The pseudospectra of the Jordan block are discs: sigma_min(zI - J) depends on |z| alone.
	for _, r := range []float64{0.3, 0.6, 0.9} {
		a := SigmaMin(T, complex(r, 0))
		b := SigmaMin(T, cmplx.Rect(r, 2.1))
		if math.Abs(a-b) > 1e-6*a {
			t.Fatalf("r = %g: %g and %g", r, a, b)
		}
	}
	// The radius for eps = 1e-8 is 0.318, above eps^(1/16) = 0.316.
	if s := SigmaMin(T, 0.318); s < 0.95e-8 || s > 1.05e-8 {
		t.Fatalf("sigma_min(0.318 I - J) = %g", s)
	}
}

func TestEigenCondition(t *testing.T) {
	for _, c := range []float64{0, 1, 10, 100} {
		A := [][]float64{{1, c}, {0, 2}}
		k, _, _ := EigenCondition(A, 1)
		if want := math.Sqrt(1 + c*c); math.Abs(k-want) > 1e-9*want {
			t.Fatalf("c = %g: kappa %g, want %g", c, k, want)
		}
	}
	k, _, _ := EigenCondition([][]float64{{3, 1}, {1, 3}}, 4)
	if math.Abs(k-1) > 1e-12 {
		t.Fatalf("symmetric kappa %g", k)
	}
}

func TestFieldEllipse(t *testing.T) {
	A := Complex([][]float64{{1, 2}, {0, 3}})
	for _, z := range FieldBoundary(A, 90) {
		u, v := real(z), imag(z)
		if e := (u-2)*(u-2)/2 + v*v; math.Abs(e-1) > 1e-12 {
			t.Fatalf("point %v off the ellipse: %g", z, e)
		}
	}
}

func TestFieldContainsEigenvalues(t *testing.T) {
	r := Lcg(64, 31)
	A := zeros(8)
	for i := 0; i < 8; i++ {
		for j := 0; j < 8; j++ {
			A[i][j] = r[8*i+j] * 2 / math.Sqrt(8)
		}
	}
	T, err := Schur(A)
	if err != nil {
		t.Fatal(err)
	}
	b := FieldBoundary(Complex(A), 180)
	m := len(b)
	for i := range T {
		lam := T[i][i]
		for k := 0; k < m; k++ { // counterclockwise: each eigenvalue lies to the left of every edge
			e := b[(k+1)%m] - b[k]
			w := lam - b[k]
			if real(e)*imag(w)-imag(e)*real(w) < -1e-12 {
				t.Fatalf("eigenvalue %v outside edge %d", lam, k)
			}
		}
	}
}

func TestGrcarCondition(t *testing.T) {
	G := Grcar(32)
	T, err := Schur(G)
	if err != nil {
		t.Fatal(err)
	}
	lo, hi := math.Inf(1), 0.0
	for i := range T {
		k, _, _ := EigenCondition(G, T[i][i])
		lo, hi = math.Min(lo, k), math.Max(hi, k)
	}
	if lo < 15 || lo > 17 || hi < 1.4e4 || hi > 1.5e4 {
		t.Fatalf("condition numbers from %g to %g", lo, hi)
	}
}
