package series

import (
	"math"
	"testing"
)

func TestAlternatingHarmonic(t *testing.T) {
	a := func(k int) float64 { return 1 / float64(k) }
	for _, tol := range []float64{1e-1, 1e-2, 1e-3, 1e-4} {
		s, bound, n := AlternatingSum(a, tol)
		if bound > tol {
			t.Errorf("tol %g: bound %g is above the tolerance", tol, bound)
		}
		if got := math.Abs(math.Ln2 - s); got > bound {
			t.Errorf("tol %g: error %g is above the bound %g", tol, got, bound)
		}
		// a(n+1) = 1/(n+1) <= tol first holds for n + 1 = ceil(1/tol)
		if want := int(math.Ceil(1/tol-1e-9)) - 1; n != want {
			t.Errorf("tol %g: n = %d, want %d", tol, n, want)
		}
	}
}

func TestAlternatingSquares(t *testing.T) {
	// 1 - 1/4 + 1/9 - ... = pi^2/12
	a := func(k int) float64 { return 1 / float64(k*k) }
	s, bound, n := AlternatingSum(a, 1e-6)
	if math.Abs(math.Pi*math.Pi/12-s) > bound {
		t.Errorf("error above the bound %g", bound)
	}
	if n != 999 {
		t.Errorf("n = %d, want 999", n)
	}
}

func factorial(k int) float64 {
	f := 1.0
	for i := 2; i <= k; i++ {
		f *= float64(i)
	}
	return f
}

func TestRatioE(t *testing.T) {
	// e = 1/0! + 1/1! + 1/2! + ..., with a(k) = 1/(k-1)!; a(k+1)/a(k) = 1/k <= 1/2 for k >= 2
	a := func(k int) float64 { return 1 / factorial(k-1) }
	s, bound, n := RatioSum(a, 0.5, 2, 1e-10)
	if d := math.E - s; d < -1e-15 || d > bound {
		t.Errorf("e - s = %g, bound %g", d, bound)
	}
	if n != 14 {
		t.Errorf("n = %d, want 14", n)
	}
}

func TestRatioGeometricWeights(t *testing.T) {
	// sum k/2^k = 2; a(k+1)/a(k) = (k+1)/(2k) <= 3/4 for k >= 2
	a := func(k int) float64 { return float64(k) / math.Pow(2, float64(k)) }
	s, bound, _ := RatioSum(a, 0.75, 2, 1e-8)
	if d := 2 - s; d < 0 || d > bound {
		t.Errorf("2 - s = %g, bound %g", d, bound)
	}
}
