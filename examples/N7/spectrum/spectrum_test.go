package spectrum

import (
	"math"
	"math/cmplx"
	"testing"
)

func TestNumericalRangeJordan(t *testing.T) {
	j := Matrix{{0, 1}, {0, 0}}
	for k, p := range NumericalRange(j, 24) {
		if math.Abs(cmplx.Abs(p)-0.5) > 1e-9 {
			t.Errorf("point %d: |p| = %v, want 1/2", k, cmplx.Abs(p))
		}
	}
}

func TestNumericalRangeHermitian(t *testing.T) {
	a := Matrix{{2, 1}, {1, 0}}
	lo, hi := math.Inf(1), math.Inf(-1)
	for _, p := range NumericalRange(a, 16) {
		if math.Abs(imag(p)) > 1e-9 {
			t.Errorf("p = %v is not real", p)
		}
		lo, hi = math.Min(lo, real(p)), math.Max(hi, real(p))
	}
	if math.Abs(lo-(1-math.Sqrt2)) > 1e-9 || math.Abs(hi-(1+math.Sqrt2)) > 1e-9 {
		t.Errorf("range [%v, %v], want [1 - sqrt 2, 1 + sqrt 2]", lo, hi)
	}
}

func TestRadiusEstimates(t *testing.T) {
	a := Matrix{{0.5, 1}, {0, 0.5}}
	e := RadiusEstimates(a, 400)
	for _, n := range []int{10, 100, 400} {
		t.Logf("n = %d: %.5f", n, e[n-1])
	}
	// A^n is 2^{-n} times the matrix with the rows (1, 2n) and (0, 1),
	// whose largest singular value is n + sqrt(n^2 + 1).
	for n := 1; n <= 400; n++ {
		m := float64(n)
		want := 0.5 * math.Pow(m+math.Sqrt(m*m+1), 1/m)
		if math.Abs(e[n-1]-want) > 1e-9 {
			t.Errorf("estimate %v at n = %d, want %v", e[n-1], n, want)
		}
	}
	if math.Abs(e[399]-0.5) > 0.01 {
		t.Errorf("estimate %v at n = 400, want near 1/2", e[399])
	}
	for n := 1; n <= 400; n++ {
		if e[n-1] < 0.5-1e-12 {
			t.Errorf("estimate %v at n = %d is below the spectral radius", e[n-1], n)
		}
	}
	if math.Abs(e[0]-Norm(a)) > 1e-12 {
		t.Errorf("first estimate %v is not the norm", e[0])
	}
}

func TestResolventNorms(t *testing.T) {
	d := Matrix{{1, 0}, {0, 2i}}
	zs := []complex128{0, 3, 1 + 1i}
	r := ResolventNorms(d, zs)
	for k, z := range zs {
		want := 1 / math.Min(cmplx.Abs(z-1), cmplx.Abs(z-2i))
		if math.Abs(r[k]-want) > 1e-9 {
			t.Errorf("z = %v: %v, want %v", z, r[k], want)
		}
	}
	if r := ResolventNorms(d, []complex128{1}); !math.IsInf(r[0], 1) {
		t.Errorf("z = 1 is an eigenvalue, got %v", r[0])
	}
	j := Matrix{{0, 1}, {0, 0}}
	r = ResolventNorms(j, []complex128{0.1})
	if r[0] < 100 {
		t.Errorf("Jordan block at 0.1: %v, want above 100", r[0])
	}
}
