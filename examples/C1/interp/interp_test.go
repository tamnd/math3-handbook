package interp

import (
	"fmt"
	"math"
	"math/rand"
	"testing"
)

func runge(x float64) float64 { return 1 / (1 + 25*x*x) }

func values(f func(float64) float64, x []float64) []float64 {
	y := make([]float64, len(x))
	for i, xi := range x {
		y[i] = f(xi)
	}
	return y
}

// maxErr returns the largest error of the interpolant of f at the points x on
// a grid of 2001 points of [-1, 1], by the barycentric formula.
func maxErr(f func(float64) float64, x, w []float64) float64 {
	y, e := values(f, x), 0.0
	for k := 0; k <= 2000; k++ {
		t := -1 + float64(k)/1000
		e = math.Max(e, math.Abs(Barycentric(x, w, y, t)-f(t)))
	}
	return e
}

func TestReproducesPolynomials(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	for _, n := range []int{1, 2, 5, 10} {
		a := make([]float64, n+1)
		for i := range a {
			a[i] = rng.NormFloat64()
		}
		p := func(t float64) float64 { // Horner's method
			s := 0.0
			for i := n; i >= 0; i-- {
				s = s*t + a[i]
			}
			return s
		}
		for _, x := range [][]float64{Equispaced(n, -1, 1), Chebyshev(n)} {
			y, w, c := values(p, x), Weights(x), Divided(x, values(p, x))
			for k := 0; k <= 100; k++ {
				s := -1 + float64(k)/50
				if e := math.Abs(Barycentric(x, w, y, s) - p(s)); e > 1e-12 {
					t.Errorf("n=%d: barycentric error %g at %g", n, e, s)
				}
				if e := math.Abs(NewtonEval(x, c, s) - p(s)); e > 1e-12 {
					t.Errorf("n=%d: Newton error %g at %g", n, e, s)
				}
			}
			if e := math.Abs(c[n] - a[n]); e > 1e-10 {
				t.Errorf("n=%d: top divided difference %g, want %g", n, c[n], a[n])
			}
		}
	}
}

func TestBarycentricEqualsNewton(t *testing.T) {
	x := Chebyshev(12)
	y := values(math.Exp, x)
	w, c := Weights(x), Divided(x, y)
	for k := 0; k <= 200; k++ {
		s := -1 + float64(k)/100 + 0.003
		if e := math.Abs(Barycentric(x, w, y, s) - NewtonEval(x, c, s)); e > 1e-13 {
			t.Errorf("at %g the two forms differ by %g", s, e)
		}
	}
}

func TestChebyshevWeights(t *testing.T) {
	for _, n := range []int{1, 4, 9} {
		w, v := Weights(Chebyshev(n)), ChebyshevWeights(n)
		r := w[0] / v[0]
		for j := range w {
			if e := math.Abs(w[j]/v[j]/r - 1); e > 1e-12 {
				t.Errorf("n=%d j=%d: ratio off by %g", n, j, e)
			}
		}
	}
}

func TestLebesgue(t *testing.T) {
	cases := []struct {
		x    []float64
		want float64
	}{
		{Equispaced(9, -1, 1), 17.8486}, // 10 equispaced points
		{Equispaced(10, -1, 1), 29.9000},
		{Chebyshev(10), 2.42097},
		{[]float64{0, 1}, 1},
	}
	for _, c := range cases {
		if lam, _ := Lebesgue(c.x, 400); math.Abs(lam-c.want) > 5e-5*c.want {
			t.Errorf("%d points: Lebesgue constant %.6f, want %g", len(c.x), lam, c.want)
		}
	}
	// the bound (2/pi) log(n + 1) + 1 for Chebyshev points
	for _, n := range []int{5, 20, 80} {
		if lam, _ := Lebesgue(Chebyshev(n), 50); lam > 2/math.Pi*math.Log(float64(n+1))+1 {
			t.Errorf("n=%d: Lebesgue constant %g above the bound", n, lam)
		}
	}
}

func TestSpline(t *testing.T) {
	x := []float64{0, 0.3, 1, 1.5, 2.2, 3}
	p := func(t float64) float64 { return 2 - t + 0.5*t*t*t }
	dp := func(t float64) float64 { return -1 + 1.5*t*t }
	m := Spline(x, values(p, x), true, dp(0), dp(3))
	for k := 0; k <= 300; k++ {
		s := float64(k) / 100
		if e := math.Abs(SplineEval(x, values(p, x), m, s) - p(s)); e > 1e-12 {
			t.Errorf("clamped spline differs from the cubic by %g at %g", e, s)
		}
	}
	// the natural spline of a line is the line, and M_0 = M_n = 0
	l := func(t float64) float64 { return 3*t - 1 }
	m = Spline(x, values(l, x), false, 0, 0)
	for _, mi := range m {
		if math.Abs(mi) > 1e-13 {
			t.Errorf("natural spline of a line has M = %g", mi)
		}
	}
	// the error of the clamped spline of sin is below (5/384) h^4
	for _, n := range []int{10, 20, 40} {
		x := Equispaced(n, 0, math.Pi)
		h := math.Pi / float64(n)
		m := Spline(x, values(math.Sin, x), true, 1, -1)
		e := 0.0
		for k := 0; k <= 1000; k++ {
			s := math.Pi * float64(k) / 1000
			e = math.Max(e, math.Abs(SplineEval(x, values(math.Sin, x), m, s)-math.Sin(s)))
		}
		if e > 5.0/384*math.Pow(h, 4) {
			t.Errorf("n=%d: spline error %g above the bound %g", n, e, 5.0/384*math.Pow(h, 4))
		}
	}
}

// Runge's function on equispaced and Chebyshev points: the largest error on
// [-1, 1] for n = 10, 20, 40, and the Lebesgue constants of the two sets.
func Example() {
	for _, n := range []int{10, 20, 40} {
		xe, xc := Equispaced(n, -1, 1), Chebyshev(n)
		le, _ := Lebesgue(xe, 200)
		lc, _ := Lebesgue(xc, 200)
		fmt.Printf("%2d  %9.3e  %9.3e  %9.3e  %6.4f\n", n, maxErr(runge, xe, Weights(xe)),
			maxErr(runge, xc, ChebyshevWeights(n)), le, lc)
	}
	// Output:
	// 10  1.916e+00  1.322e-01  2.990e+01  2.4210
	// 20  5.982e+01  1.774e-02  1.099e+04  2.8678
	// 40  1.046e+05  3.399e-04  4.692e+09  3.3105
}

func ExampleSpline() {
	x := Equispaced(4, 0, 4)
	y := []float64{0, 1, 0, 1, 0}
	m := Spline(x, y, false, 0, 0)
	fmt.Println(m)
	fmt.Printf("%.4f\n", SplineEval(x, y, m, 0.5))
	// Output:
	// [0 -4.285714285714286 5.142857142857142 -4.285714285714286 0]
	// 0.7679
}
