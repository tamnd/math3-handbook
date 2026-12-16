package approx

import (
	"fmt"
	"math"
	"testing"
)

func TestSqrtIter(t *testing.T) {
	// The errors of N1 for p(1), p(2), p(4), p(8), and the bound 2/(n+1)
	// of the exercise exr:fs-sqrt-bound.
	ts := Grid(0, 1, 100000)
	want := map[int]float64{1: 0.5, 2: 0.25903, 4: 0.13357, 8: 0.06808, 16: 0.03441, 32: 0.01730, 64: 0.00868}
	for n, w := range want {
		p, worst := SqrtIter(n, ts)
		if math.Abs(worst-w) > 5e-5 {
			t.Errorf("n = %d: error %.5f, want %.5f", n, worst, w)
		}
		if worst > 2/float64(n+1) {
			t.Errorf("n = %d: error %.5f above 2/(n+1)", n, worst)
		}
		for i := 1; i < len(ts); i++ {
			if p[i] < 0 || p[i] > math.Sqrt(ts[i])+1e-15 {
				t.Fatalf("n = %d: p(%g) = %g is not in [0, sqrt t]", n, ts[i], p[i])
			}
		}
	}
}

func TestChebVal(t *testing.T) {
	// T(5)(x) = 16x^5 - 20x^3 + 5x.
	c := []float64{0, 0, 0, 0, 0, 1}
	for _, x := range Grid(-1, 1, 20) {
		if d := ChebVal(c, x) - (16*math.Pow(x, 5) - 20*math.Pow(x, 3) + 5*x); math.Abs(d) > 1e-12 {
			t.Errorf("T5(%g) off by %g", x, d)
		}
	}
}

func TestRemezLine(t *testing.T) {
	// The best line for e^x on [-1, 1] is known in closed form: the slope
	// is sinh 1, and the error is largest at -1, at x0 = ln(sinh 1) and at 1.
	r := Remez(math.Exp, 1, 20000, 1e-9)
	s := math.Sinh(1)
	x0 := math.Log(s)
	E := (1/math.E + s*x0) / 2
	if math.Abs(r.Coef[1]-s) > 1e-6 || math.Abs(r.Level-E) > 1e-6 || math.Abs(r.Ref[1]-x0) > 1e-3 {
		t.Errorf("got %v level %g ref %v; want slope %g, E %g, x0 %g", r.Coef, r.Level, r.Ref, s, E, x0)
	}
}

func TestRemezChebyshev(t *testing.T) {
	// The best approximation to x^4 of degree 3 leaves 2^-3 T(4): the
	// error is 1/8.
	r := Remez(func(x float64) float64 { return x * x * x * x }, 3, 20000, 1e-9)
	if math.Abs(r.Level-0.125) > 1e-9 || math.Abs(r.Err-0.125) > 1e-9 {
		t.Errorf("level %g, error %g, want 1/8", r.Level, r.Err)
	}
}

func TestRemezExp(t *testing.T) {
	// The table of the chapter: best errors for e^x on [-1, 1], and the
	// error of the interpolant at the Chebyshev zeros.
	want := []float64{0, 2.7880e-1, 4.5017e-2, 5.5284e-3, 5.4667e-4, 4.5206e-5, 3.2109e-6}
	xs := Grid(-1, 1, 200000)
	fmt.Println("  n   best error   rounds   interpolant   ratio")
	for n := 1; n <= 6; n++ {
		r := Remez(math.Exp, n, 200000, 1e-9)
		if math.Abs(r.Err-want[n]) > 1e-4*want[n] || r.Err > (1+1e-6)*r.Level {
			t.Errorf("n = %d: error %.4e, level %.4e, want %.4e", n, r.Err, r.Level, want[n])
		}
		ci := MaxErr(math.Exp, ChebInterp(math.Exp, n), xs)
		if ci < r.Err {
			t.Errorf("n = %d: interpolant %.4e beats the best %.4e", n, ci, r.Err)
		}
		fmt.Printf("%3d   %.4e   %4d     %.4e    %.3f\n", n, r.Err, r.Iter, ci, ci/r.Err)
	}
}
