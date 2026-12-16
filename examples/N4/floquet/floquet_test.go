package floquet

import (
	"math"
	"testing"
)

// frozen is the matrix of ex:lvar-frozen, with the period pi. Its eigenvalues
// are (-1 +- i sqrt 7)/4 for every t, but it has the solution
// e^{t/2}(-cos t, sin t).
func frozen(t float64) [][]float64 {
	c, s := math.Cos(t), math.Sin(t)
	return [][]float64{{-1 + 1.5*c*c, 1 - 1.5*c*s}, {-1 - 1.5*s*c, -1 + 1.5*s*s}}
}

// TestFrozen checks the multipliers -e^{pi/2} and -e^{-pi} through the
// trace and the determinant of the monodromy matrix.
func TestFrozen(t *testing.T) {
	m := Monodromy(frozen, 2, math.Pi, 2000)
	tr := m[0][0] + m[1][1]
	det := m[0][0]*m[1][1] - m[0][1]*m[1][0]
	if want := -math.Exp(math.Pi/2) - math.Exp(-math.Pi); math.Abs(tr-want) > 1e-8 {
		t.Errorf("trace %.10f, want %.10f", tr, want)
	}
	if want := math.Exp(-math.Pi / 2); math.Abs(det-want) > 1e-10 {
		t.Errorf("det %.12f, want %.12f", det, want)
	}
}

// TestHillConstant checks that q = a gives the trace 2 cos(pi sqrt a).
func TestHillConstant(t *testing.T) {
	for _, a := range []float64{0.25, 2, 3.7} {
		got := HillTrace(func(float64) float64 { return a }, math.Pi, 1000)
		if want := 2 * math.Cos(math.Pi*math.Sqrt(a)); math.Abs(got-want) > 1e-9 {
			t.Errorf("a = %g: trace %.12f, want %.12f", a, got, want)
		}
	}
}

// TestMathieuDet checks det M = 1 for a Mathieu equation, as Abel's formula says.
func TestMathieuDet(t *testing.T) {
	a := func(t float64) [][]float64 { return [][]float64{{0, 1}, {-(1 - 0.2*math.Cos(2*t)), 0}} }
	m := Monodromy(a, 2, math.Pi, 2000)
	if det := m[0][0]*m[1][1] - m[0][1]*m[1][0]; math.Abs(det-1) > 1e-10 {
		t.Errorf("det %.14f, want 1", det)
	}
}

// TestChart checks points inside and outside the first tongues.
func TestChart(t *testing.T) {
	c := MathieuChart(0, 0.05, 81, 0.1, 11, 400)
	at := func(a, q float64) bool { return c[int(math.Round(q/0.1))][int(math.Round(a/0.05))] }
	for _, p := range []struct {
		a, q   float64
		stable bool
	}{{1, 0.1, false}, {0.5, 0.1, true}, {2, 0.5, true}, {4, 0.5, false}, {1, 1, false}, {0.1, 0.5, true}} {
		if got := at(p.a, p.q); got != p.stable {
			t.Errorf("a = %g, q = %g: stable %v, want %v", p.a, p.q, got, p.stable)
		}
	}
}
