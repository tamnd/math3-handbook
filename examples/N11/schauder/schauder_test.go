package schauder

import (
	"math"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s: got %.5f, want %.5f", what, got, want)
	}
}

// Two functions with known exponents.
func TestKnownExponents(t *testing.T) {
	root := func(x, y float64) float64 { return math.Sqrt(math.Hypot(x, y)) }
	quarter := func(x, y float64) float64 {
		return math.Pow(math.Hypot(x, y), 0.25) * math.Cos(math.Atan2(y, x)) * (1 + x)
	}
	for k := 4; k < 10; k++ {
		near(t, "root", Exponent(root, k), 0.5, 0.02)
		near(t, "quarter", Exponent(quarter, k), 0.25, 0.02)
	}
}

// The family of ex:esc-gamma-zero, and the function of prop:esc-counterexample.
func TestSecondDerivatives(t *testing.T) {
	for _, g := range []float64{0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9} {
		u := func(x, y float64) float64 {
			return 2 * x * y * math.Pow(math.Hypot(x, y), g) / (g * (4 + g))
		}
		e := Exponent(Hessian(u), 6)
		t.Logf("gamma %.2f: exponent of d_12 u %.4f", g, e)
		near(t, "exponent", e, g, 1e-4)
	}
	u := func(x, y float64) float64 { return x * y * math.Sqrt(-math.Log(math.Hypot(x, y))) }
	f := func(x, y float64) float64 {
		s := -math.Log(math.Hypot(x, y))
		return x * y / (x*x + y*y) * (2/math.Sqrt(s) + 0.25/(s*math.Sqrt(s)))
	}
	for _, k := range []int{3, 6, 12, 24, 48} {
		r := math.Pow(2, -float64(k))
		t.Logf("k %d: osc f %.4f (%.4f), osc d_12 u %.4f (%.4f)", k,
			Oscillation(f, r, 60), Exponent(f, k), Oscillation(Hessian(u), r, 60), Exponent(Hessian(u), k))
	}
	if e := Exponent(f, 48); e < 0 || e > 0.02 {
		t.Errorf("the exponent of f must go to 0, got %.4f", e)
	}
}

func constant(v float64) func(float64) float64 { return func(float64) float64 { return v } }

// solve returns the solution of m u = f by elimination.
func solve(m Matrix, f []float64) []float64 {
	n := len(f)
	a := New(n, func(i, j int) float64 { return m[i][j] })
	u := append([]float64(nil), f...)
	for i := range a {
		for k := i + 1; k < n; k++ {
			q := a[k][i] / a[i][i]
			for j := i; j < n; j++ {
				a[k][j] -= q * a[i][j]
			}
			u[k] -= q * u[i]
		}
	}
	for i := n - 1; i >= 0; i-- {
		for j := i + 1; j < n; j++ {
			u[i] -= a[i][j] * u[j]
		}
		u[i] /= a[i][i]
	}
	return u
}

func TestContinuation(t *testing.T) {
	for _, n := range []int{15, 31, 47} {
		l0 := Operator(n, constant(1), constant(0), constant(0))
		l1 := Operator(n, func(x float64) float64 { return 1 + 2*math.Sqrt(math.Abs(x-0.5)) },
			func(x float64) float64 { return 3 * x }, constant(5))
		f := make([]float64, n)
		for i := range f {
			f[i] = math.Sqrt(float64(i+1) / float64(n+1))
		}
		inv, end, steps := Continue(l0, l1, Green(n), 1000)
		want, d := solve(l1, f), 0.0
		for i := range f {
			u := 0.0
			for j := range f {
				u += inv[i][j] * f[j]
			}
			d = math.Max(d, math.Abs(u-want[i]))
		}
		t.Logf("n %d: end %.3f after %d steps, distance to the direct solution %.2e, middle %.6f", n, end, steps, d, want[n/2])
		near(t, "end", end, 1, 0)
		near(t, "continuation", d, 0, 1e-8)
	}
}

// The walk of ex:esc-walk-stops ends before t = pi^2/20.
func TestWalkStops(t *testing.T) {
	const n = 31
	l0 := Operator(n, constant(1), constant(0), constant(0))
	l1 := Operator(n, constant(1), constant(0), constant(-20))
	for _, steps := range []int{1, 2, 5, 10, 20} {
		inv, end, _ := Continue(l0, l1, Green(n), steps)
		t.Logf("%d steps: t = %.5f, norm of the inverse %.3g", steps, end, inv.Norm())
		if end >= math.Pi*math.Pi/20 {
			t.Error("the walk crossed the point without a bound")
		}
	}
}
