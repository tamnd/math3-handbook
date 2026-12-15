package fourier

import (
	"math"
	"math/cmplx"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A2/cmat"
)

func near(a, b []complex128, tol float64) bool {
	for k := range a {
		if cmplx.Abs(a[k]-b[k]) > tol {
			return false
		}
	}
	return len(a) == len(b)
}

// Proposition prop:cip-dft-unitary: U^*U = I for every N.
func TestUnitary(t *testing.T) {
	for n := 1; n <= 32; n++ {
		if !cmat.IsUnitary(Basis(n), 1e-12) {
			t.Fatalf("U is not unitary for N = %d", n)
		}
	}
}

// The example of Section 8.7: x = (1, 2, 3, 4) has X = (5, -1 + i, -1, -1 - i).
func TestExample(t *testing.T) {
	X := DFT([]complex128{1, 2, 3, 4})
	if !near(X, []complex128{5, -1 + 1i, -1, -1 - 1i}, 1e-14) {
		t.Fatalf("X = %v", X)
	}
}

// One Fourier vector goes to one coordinate vector, and the length is kept.
func TestBasisAndLength(t *testing.T) {
	n := 8
	u := Basis(n)
	for k := 0; k < n; k++ {
		f := make([]complex128, n)
		for j := range f {
			f[j] = u[j][k]
		}
		X := DFT(f)
		for m := range X {
			want := complex128(0)
			if m == k {
				want = 1
			}
			if cmplx.Abs(X[m]-want) > 1e-14 {
				t.Fatalf("DFT(f_%d)[%d] = %v", k, m, X[m])
			}
		}
	}
	r := rand.New(rand.NewSource(4))
	x := make([]complex128, 50)
	for j := range x {
		x[j] = complex(r.NormFloat64(), r.NormFloat64())
	}
	X := DFT(x)
	if math.Abs(cmat.Norm(X)-cmat.Norm(x)) > 1e-12 || !near(Inverse(X), x, 1e-12) {
		t.Fatal("the DFT does not keep the length, or the inverse fails")
	}
}

func TestFFT(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	for _, n := range []int{1, 2, 4, 8, 64, 1024} {
		x := make([]complex128, n)
		for j := range x {
			x[j] = complex(r.NormFloat64(), r.NormFloat64())
		}
		if !near(FFT(x), DFT(x), 1e-9) {
			t.Fatalf("FFT differs from DFT for N = %d", n)
		}
	}
}

func BenchmarkDFT1024(b *testing.B) {
	x := make([]complex128, 1024)
	for i := 0; i < b.N; i++ {
		DFT(x)
	}
}

func BenchmarkFFT1024(b *testing.B) {
	x := make([]complex128, 1024)
	for i := 0; i < b.N; i++ {
		FFT(x)
	}
}
