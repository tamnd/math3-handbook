package normal

import (
	"math"
	"math/cmplx"
	"math/rand"
	"sort"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A2/cmat"
	"github.com/tamnd/math3-handbook/examples/A2/cqr"
)

const tol = 1e-12

func randomUnitary(rng *rand.Rand, n int) cmat.Matrix {
	a := cmat.Zero(n, n)
	for i := range a {
		for j := range a[i] {
			a[i][j] = complex(rng.NormFloat64(), rng.NormFloat64())
		}
	}
	q, _, err := cqr.GramSchmidt(a, 1e-12)
	if err != nil {
		panic(err)
	}
	return q
}

// u diag(d) u^*
func build(u cmat.Matrix, d []complex128) cmat.Matrix {
	n := len(u)
	t := cmat.Zero(n, n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			for k := 0; k < n; k++ {
				t[i][j] += u[i][k] * d[k] * cmplx.Conj(u[j][k])
			}
		}
	}
	return t
}

func checkDiagonal(t *testing.T, a, u cmat.Matrix, lambda []complex128) {
	t.Helper()
	if !cmat.IsUnitary(u, 1e-10) {
		t.Fatal("u is not unitary")
	}
	if d := cmat.Dist(build(u, lambda), a); d > 1e-10*(1+frobenius(a)) {
		t.Fatalf("|U diag U^* - T| = %g", d)
	}
}

func sortedC(z []complex128) []complex128 {
	s := append([]complex128(nil), z...)
	sort.Slice(s, func(i, j int) bool {
		if math.Abs(real(s[i])-real(s[j])) > 1e-9 {
			return real(s[i]) < real(s[j])
		}
		return imag(s[i]) < imag(s[j])
	})
	return s
}

// The example of Section 9.3: T = [[2, i], [i, 2]] has the eigenvalues 2 - i
// and 2 + i, with the eigenvectors (1, -1)/sqrt 2 and (1, 1)/sqrt 2.
func TestExample(t *testing.T) {
	a := cmat.Matrix{{2, 1i}, {1i, 2}}
	lambda, u, err := Diagonalize(a, tol)
	if err != nil {
		t.Fatal(err)
	}
	checkDiagonal(t, a, u, lambda)
	got := sortedC(lambda)
	if cmplx.Abs(got[0]-(2-1i)) > 1e-12 || cmplx.Abs(got[1]-(2+1i)) > 1e-12 {
		t.Fatalf("eigenvalues %v", got)
	}
}

func TestJacobi(t *testing.T) {
	// [[1, i], [-i, 1]] has the eigenvalues 0 and 2.
	vals, v, err := EigHermitian(cmat.Matrix{{1, 1i}, {-1i, 1}}, tol)
	if err != nil || math.Abs(vals[0]) > 1e-14 || math.Abs(vals[1]-2) > 1e-14 || !cmat.IsUnitary(v, 1e-13) {
		t.Fatalf("vals %v, err %v", vals, err)
	}
	rng := rand.New(rand.NewSource(9))
	for _, n := range []int{1, 2, 3, 6, 12, 25} {
		d := make([]complex128, n)
		want := make([]float64, n)
		for k := range d {
			want[k] = math.Round(4*rng.NormFloat64()) / 2 // repeated values happen
			d[k] = complex(want[k], 0)
		}
		h := build(randomUnitary(rng, n), d)
		for i := range h { // make h exactly Hermitian
			for j := 0; j < i; j++ {
				h[i][j] = cmplx.Conj(h[j][i])
			}
			h[i][i] = complex(real(h[i][i]), 0)
		}
		vals, v, err := EigHermitian(h, tol)
		if err != nil {
			t.Fatal(err)
		}
		sort.Float64s(want)
		for k := range want {
			if math.Abs(vals[k]-want[k]) > 1e-10 {
				t.Fatalf("n=%d: eigenvalue %d is %g, want %g", n, k, vals[k], want[k])
			}
		}
		lam := make([]complex128, n)
		for k := range lam {
			lam[k] = complex(vals[k], 0)
		}
		checkDiagonal(t, h, v, lam)
	}
}

func TestRandomNormal(t *testing.T) {
	rng := rand.New(rand.NewSource(4))
	for _, n := range []int{1, 2, 4, 7, 15} {
		d := make([]complex128, n)
		for k := range d {
			d[k] = complex(math.Round(2*rng.NormFloat64()), math.Round(2*rng.NormFloat64()))
		}
		a := build(randomUnitary(rng, n), d)
		lambda, u, err := Diagonalize(a, 1e-11)
		if err != nil {
			t.Fatal(err)
		}
		checkDiagonal(t, a, u, lambda)
		got, want := sortedC(lambda), sortedC(d)
		for k := range got {
			if cmplx.Abs(got[k]-want[k]) > 1e-9 {
				t.Fatalf("n=%d: %v, want %v", n, got, want)
			}
		}
	}
}

// The unitary Fourier matrix of order 8 has the eigenvalues 1, -1, i and -i
// only, with the multiplicities 3, 2, 2 and 1.
func TestFourier(t *testing.T) {
	const n = 8
	f := cmat.Zero(n, n)
	for j := 0; j < n; j++ {
		for k := 0; k < n; k++ {
			f[j][k] = cmplx.Exp(complex(0, 2*math.Pi*float64(j*k)/n)) / complex(math.Sqrt(n), 0)
		}
	}
	lambda, u, err := Diagonalize(f, 1e-11)
	if err != nil {
		t.Fatal(err)
	}
	checkDiagonal(t, f, u, lambda)
	count := map[complex128]int{}
	for _, z := range lambda {
		r := complex(math.Round(real(z)), math.Round(imag(z)))
		if cmplx.Abs(z-r) > 1e-9 {
			t.Fatalf("eigenvalue %v", z)
		}
		count[r]++
	}
	if count[1] != 3 || count[-1] != 2 || count[1i] != 2 || count[-1i] != 1 {
		t.Fatalf("multiplicities %v", count)
	}
}

func TestNotNormal(t *testing.T) {
	if _, _, err := Diagonalize(cmat.Matrix{{1, 1}, {0, 1}}, tol); err != ErrNotNormal {
		t.Fatalf("err = %v, want ErrNotNormal", err)
	}
}

// The example of Section 9.6: the square root of [[5, 4], [4, 5]] is [[2, 1], [1, 2]].
func TestSqrt(t *testing.T) {
	r, err := Sqrt(cmat.Matrix{{5, 4}, {4, 5}}, tol)
	if err != nil || cmat.Dist(r, cmat.Matrix{{2, 1}, {1, 2}}) > 1e-13 {
		t.Fatalf("r = %v, err %v", r, err)
	}
	if _, err := Sqrt(cmat.Matrix{{1, 2}, {2, 1}}, tol); err != ErrNotPositive {
		t.Fatalf("err = %v, want ErrNotPositive", err)
	}
	rng := rand.New(rand.NewSource(5))
	n := 6
	d := make([]complex128, n)
	for k := range d {
		d[k] = complex(rng.Float64()*3, 0)
	}
	d[0] = 0 // a positive matrix that is not invertible
	p := build(randomUnitary(rng, n), d)
	r, err = Sqrt(p, tol)
	if err != nil {
		t.Fatal(err)
	}
	r2, _ := cmat.Mul(r, r)
	if !cmat.IsHermitian(r, 1e-12) || cmat.Dist(r2, p) > 1e-11 {
		t.Fatal("the square root is wrong")
	}
}
