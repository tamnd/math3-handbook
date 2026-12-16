package quad

import (
	"fmt"
	"math"
	"math/big"
	"math/cmplx"
	"testing"
)

func TestDifferences(t *testing.T) {
	d := 1.0 // the derivative of sin at pi/3 is 1/2; of e^x at 1 is e
	if e := math.Abs(Central(math.Sin, math.Pi/3, 1e-3) - 0.5); e > 1e-7 {
		t.Errorf("central error %g", e)
	}
	if e := math.Abs(Forward(math.Exp, d, 1e-8) - math.E); e > 1e-6 {
		t.Errorf("forward error %g", e)
	}
	if e := math.Abs(ComplexStep(cmplx.Exp, 1, 1e-20) - math.E); e > 1e-15 {
		t.Errorf("complex step error %g", e)
	}
}

func TestNewtonCotes(t *testing.T) {
	want := map[int][]string{1: {"1/2", "1/2"}, 2: {"1/3", "4/3", "1/3"}, 4: {"14/45", "64/45", "8/15", "64/45", "14/45"}}
	for n, ws := range want {
		w := NewtonCotesWeights(n)
		for j, s := range ws {
			r, _ := new(big.Rat).SetString(s)
			if w[j].Cmp(r) != 0 {
				t.Errorf("n=%d w_%d = %v, want %s", n, j, w[j], s)
			}
		}
	}
	// the degree of exactness is n for odd n and n + 1 for even n
	for n := 1; n <= 8; n++ {
		d := n
		if n%2 == 0 {
			d = n + 1
		}
		for k := 0; k <= d+1; k++ {
			got := NewtonCotes(func(x float64) float64 { return math.Pow(x, float64(k)) }, 0, 1, n)
			e := math.Abs(got - 1/float64(k+1))
			if k <= d && e > 1e-13 {
				t.Errorf("n=%d not exact for x^%d: %g", n, k, e)
			}
			if k == d+1 && e < 1e-8 {
				t.Errorf("n=%d exact for x^%d", n, k)
			}
		}
	}
	w8 := NewtonCotesWeights(8)
	if w8[2].Sign() >= 0 || w8[4].Sign() >= 0 {
		t.Errorf("n=8 should have negative weights: %v", w8)
	}
}

func TestBernoulli(t *testing.T) {
	B := Bernoulli(12)
	want := []string{"1", "-1/2", "1/6", "0", "-1/30", "0", "1/42", "0", "-1/30", "0", "5/66", "0", "-691/2730"}
	for k, s := range want {
		r, _ := new(big.Rat).SetString(s)
		if B[k].Cmp(r) != 0 {
			t.Errorf("B_%d = %v, want %s", k, B[k], s)
		}
	}
	// the corrected trapezoidal rule for e^x on [0, 1] with 8 panels
	d := []func(float64) float64{math.Exp, math.Exp, math.Exp}
	for m, tol := range []float64{3e-3, 1e-6, 1e-9, 1e-12} {
		if e := math.Abs(TrapezoidCorrected(math.Exp, d, 0, 1, 8, m) - (math.E - 1)); e > tol {
			t.Errorf("m=%d error %g", m, e)
		}
	}
}

func TestGaussLegendre(t *testing.T) {
	x, w := GaussLegendre(5)
	wantX := []float64{0.9061798459386640, 0.5384693101056831, 0}
	wantW := []float64{0.2369268850561891, 0.4786286704993665, 0.5688888888888889}
	for i := 0; i < 3; i++ {
		if math.Abs(x[i]-wantX[i]) > 1e-15 || math.Abs(w[i]-wantW[i]) > 1e-15 {
			t.Errorf("node %d: %v %v", i, x[i], w[i])
		}
	}
	for n := 1; n <= 20; n++ {
		for k := 0; k <= 2*n; k++ {
			got := Gauss(func(x float64) float64 { return math.Pow(x, float64(k)) }, -1, 1, n)
			exact := 0.0
			if k%2 == 0 {
				exact = 2 / float64(k+1)
			}
			e := math.Abs(got - exact)
			if k < 2*n && e > 1e-14 {
				t.Errorf("n=%d not exact for x^%d: %g", n, k, e)
			}
			if k == 2*n && n <= 10 && e < 1e-8 {
				t.Errorf("n=%d exact for x^%d", n, k)
			}
		}
	}
}

func TestClenshawCurtis(t *testing.T) {
	for _, n := range []int{2, 4, 8, 16, 64} {
		w := ClenshawCurtisWeights(n)
		s := 0.0
		for _, v := range w {
			s += v
			if v <= 0 {
				t.Errorf("n=%d nonpositive weight %g", n, v)
			}
		}
		if math.Abs(s-2) > 1e-14 {
			t.Errorf("n=%d weights sum to %v", n, s)
		}
	}
	f := func(x float64) float64 { return 1 / (1 + 16*x*x) }
	exact := math.Atan(4) / 2
	if e := math.Abs(ClenshawCurtis(f, 64) - exact); e > 1e-12 {
		t.Errorf("CC error %g", e)
	}
	w := ClenshawCurtisWeights(64)
	s := 0.0
	for j, v := range w {
		s += v * f(math.Cos(float64(j)*math.Pi/64))
	}
	if math.Abs(s-ClenshawCurtis(f, 64)) > 1e-14 {
		t.Errorf("weights and FFT differ by %g", s-ClenshawCurtis(f, 64))
	}
}

func TestAdaptiveSimpson(t *testing.T) {
	cases := []struct {
		f     func(float64) float64
		a, b  float64
		exact float64
	}{
		{math.Exp, 0, 1, math.E - 1},
		{math.Sqrt, 0, 1, 2.0 / 3},
		{func(x float64) float64 { return 1 / (1 + 16*x*x) }, -1, 1, math.Atan(4) / 2},
		{func(x float64) float64 { return 1 / ((x-0.3)*(x-0.3) + 1e-3) }, 0, 1, (math.Atan(0.7/math.Sqrt(1e-3)) + math.Atan(0.3/math.Sqrt(1e-3))) / math.Sqrt(1e-3)},
		{func(x float64) float64 { return math.Abs(math.Sin(10 * x)) }, 0, math.Pi, 20.0 / 10},
	}
	for i, c := range cases {
		for _, tol := range []float64{1e-6, 1e-10} {
			got, _ := AdaptiveSimpson(c.f, c.a, c.b, tol)
			if e := math.Abs(got - c.exact); e > tol {
				t.Errorf("case %d tol %g: error %g", i, tol, e)
			}
		}
	}
}

func Example() {
	f := func(x float64) float64 { return 1 / (1 + 16*x*x) }
	exact := math.Atan(4) / 2
	for _, n := range []int{4, 8, 16, 32} {
		fmt.Printf("%-3d %.1e  %.1e\n", n, math.Abs(Gauss(f, -1, 1, n)-exact), math.Abs(ClenshawCurtis(f, n)-exact))
	}
	// Output:
	// 4   1.5e-01  2.6e-01
	// 8   2.3e-02  3.1e-02
	// 16  4.4e-04  5.8e-04
	// 32  1.6e-07  2.3e-07
}

// A narrow spike between the first five nodes is missed: its integral is sqrt(pi)/100, but the largest of the
// five values is e^(-25).
func TestSpikeMissed(t *testing.T) {
	f := func(x float64) float64 { return math.Exp(-1e4 * (x - 0.3) * (x - 0.3)) }
	got, calls := AdaptiveSimpson(f, 0, 1, 1e-10)
	if got > 1e-10 || calls != 5 {
		t.Errorf("got %g with %d calls", got, calls)
	}
}
