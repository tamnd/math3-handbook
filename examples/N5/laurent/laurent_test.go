package laurent

import (
	"math"
	"math/cmplx"
	"testing"
)

// f(z) = 1/(z(z - 1)) has three Laurent series: on 0 < |z| < 1, on |z| > 1
// and on 0 < |z - 1| < 1.
func f(z complex128) complex128 { return 1 / (z * (z - 1)) }

func check(t *testing.T, name string, got []complex128, m int, want func(n int) float64, tol float64) {
	t.Helper()
	for n := -m; n <= m; n++ {
		if d := cmplx.Abs(got[n+m] - complex(want(n), 0)); d > tol {
			t.Errorf("%s: c_%d = %v, want %v", name, n, got[n+m], want(n))
		}
	}
}

func TestThreeAnnuli(t *testing.T) {
	const m = 6
	inner, err := Coefficients(f, 0, 0.5, 64, m)
	if err != nil {
		t.Fatal(err)
	}
	check(t, "0<|z|<1", inner, m, func(n int) float64 {
		if n >= -1 {
			return -1
		}
		return 0
	}, 1e-13)
	outer, _ := Coefficients(f, 0, 2, 64, m)
	check(t, "|z|>1", outer, m, func(n int) float64 {
		if n <= -2 {
			return 1
		}
		return 0
	}, 1e-13)
	near, _ := Coefficients(f, 1, 0.5, 64, m)
	check(t, "0<|z-1|<1", near, m, func(n int) float64 {
		switch {
		case n == -1:
			return 1
		case n >= 0:
			return -math.Pow(-1, float64(n))
		}
		return 0
	}, 1e-13)
}

// The coefficients of exp(1/z) are c_{-n} = 1/n! and c_n = 0 for n > 0.
func TestExpInverse(t *testing.T) {
	g := func(z complex128) complex128 { return cmplx.Exp(1 / z) }
	const m = 8
	c, _ := Coefficients(g, 0, 1, 64, m)
	check(t, "exp(1/z)", c, m, func(n int) float64 {
		if n > 0 {
			return 0
		}
		return 1 / math.Gamma(float64(1-n))
	}, 1e-14)
}

// The coefficients of exp(z + 1/z) are sum_k 1/(k! (|n| + k)!).
func TestBessel(t *testing.T) {
	g := func(z complex128) complex128 { return cmplx.Exp(z + 1/z) }
	const m = 3
	c, _ := Coefficients(g, 0, 1, 32, m)
	check(t, "exp(z+1/z)", c, m, func(n int) float64 {
		if n < 0 {
			n = -n
		}
		s := 0.0
		for k := 0; k < 30; k++ {
			s += 1 / (math.Gamma(float64(k+1)) * math.Gamma(float64(n+k+1)))
		}
		return s
	}, 1e-13)
}

// On |z| = 0.9 the computed c_0 of f is -1 - 0.9^N/(1 - 0.9^N), by the
// aliasing formula.
func TestAliasing(t *testing.T) {
	for _, n := range []int{8, 16, 32} {
		c, _ := Coefficients(f, 0, 0.9, n, 0)
		q := math.Pow(0.9, float64(n))
		want := -1 - q/(1-q)
		if d := cmplx.Abs(c[0] - complex(want, 0)); d > 1e-12 {
			t.Errorf("N = %d: c_0 = %v, want %v", n, c[0], want)
		}
	}
}

func TestBadInput(t *testing.T) {
	if _, err := Coefficients(f, 0, 0, 8, 1); err == nil {
		t.Error("rho = 0 accepted")
	}
	if _, err := Coefficients(f, 0, 1, 8, 4); err == nil {
		t.Error("2m = n accepted")
	}
}
