package fredholm

import (
	"math"
	"math/cmplx"
	"testing"
)

func bridge(x, y float64) float64 { return math.Min(x, y) - x*y }
func expxy(x, y float64) float64  { return math.Exp(x * y) }
func gauss(x, y float64) float64  { return math.Exp(-(x - y) * (x - y)) }

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.12g, want %.12g", what, got, want)
	}
}

// The table of Section 2.1 and the closed form sin(n s)/(n sin s) with
// sin(s/2) = sqrt(lambda)/(2n).
func TestOpening(t *testing.T) {
	want := map[int]float64{1: 1, 2: 0.875, 4: 0.84955, 8: 0.84347, 16: 0.84197}
	for n, w := range want {
		near(t, "D_n(1)", DetReal(bridge, Riemann(0, 1, n), 1), w, 5.1e-6)
		for _, l := range []float64{1, 7, 30} {
			if s := math.Sqrt(l) / float64(2*n); s < 1 {
				a := 2 * math.Asin(s)
				near(t, "closed form", DetReal(bridge, Riemann(0, 1, n), l),
					math.Sin(float64(n)*a)/(float64(n)*math.Sin(a)), 1e-10)
			}
		}
	}
	near(t, "sin 1", math.Sin(1), 0.84147, 5e-6)
}

// For min(x, y) the determinant is cos sqrt(lambda).
func TestMin(t *testing.T) {
	near(t, "D(1)", DetReal(math.Min, Riemann(0, 1, 200), 1), math.Cos(1), 3e-3)
	near(t, "cos 1", math.Cos(1), 0.5403, 5e-5)
	for _, n := range []int{5, 50} {
		a := 2 * math.Asin(1/float64(2*n))
		near(t, "closed form", DetReal(math.Min, Riemann(0, 1, n), 1),
			math.Cos((float64(n)+0.5)*a)/math.Cos(a/2), 1e-12)
	}
}

// The kernel xy + x^2 y^2 has the determinant 1 - 8 l/15 + l^2/240.
func TestDegenerate(t *testing.T) {
	k := func(x, y float64) float64 { return x*y + x*x*y*y }
	r := Gauss(0, 1, 6)
	for _, l := range []float64{-3, 1, 2, 60} {
		near(t, "D", DetReal(k, r, l), 1-8*l/15+l*l/240, 1e-12)
	}
	near(t, "first zero", Zero(k, r, 0, 60), 64-4*math.Sqrt(241), 1e-9)
}

// A kernel without a characteristic value.
func TestNoZero(t *testing.T) {
	k := func(x, y float64) float64 { return math.Sin(x) * math.Cos(y) }
	r := Gauss(0, 2*math.Pi, 24)
	for _, l := range []complex128{1, -5, 40i} {
		if d := Det(k, r, l); cmplx.Abs(d-1) > 1e-10 {
			t.Errorf("D(%v) = %v, want 1", l, d)
		}
	}
	v := func(x, y float64) float64 { return math.Max(x-y, 0) }
	near(t, "Volterra", DetReal(v, Riemann(0, 1, 40), 25), 1, 1e-12)
}

func TestExp(t *testing.T) {
	want := []float64{0.357987, 0.307424, 0.305825, 0.305786}
	for i, w := range want {
		near(t, "D(1/2)", DetReal(expxy, Gauss(0, 1, i+1), 0.5), w, 5.1e-7)
	}
	c := Coefficients(expxy, Gauss(0, 1, 16), 2, 4)
	near(t, "c1", c[1], -1.4626517459, 1e-9)
	near(t, "c2", c[2], 0.1487071873, 1e-9)
	near(t, "c3", c[3], -0.0005221383, 1e-9)
}

func TestSolve(t *testing.T) {
	// u - Ku = 1 with the kernel min(x, y) - xy: u = cos x + tan(1/2) sin x.
	r := Riemann(0, 1, 100)
	u := Solve(bridge, r, 1, func(float64) float64 { return 1 })
	x := r.X[49]
	near(t, "u(1/2)", u[49], math.Cos(x)+math.Tan(0.5)*math.Sin(x), 2e-5)
}

// The kernel exp(-(x-y)^2) on [0, 1]: the value at 1 and the first two zeros.
func TestGaussKernel(t *testing.T) {
	for _, n := range []int{8, 16} {
		r := Gauss(0, 1, n)
		near(t, "D(1)", DetReal(gauss, r, 1), 0.117043442863, 1e-11)
		near(t, "first zero", Zero(gauss, r, 0, 3), 1.1562810005, 1e-9)
		near(t, "second zero", Zero(gauss, r, 3, 60), 7.92276100, 1e-7)
	}
}
