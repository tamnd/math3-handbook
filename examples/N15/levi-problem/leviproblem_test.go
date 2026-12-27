package leviproblem

import (
	"math"
	"math/cmplx"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s is %v, want %v", name, got, want)
	}
}

// The table of the values E_m(α) in the chapter.
func TestTable(t *testing.T) {
	for _, c := range []struct {
		name  string
		alpha float64
		m     int
		want  float64
		tol   float64 // half a unit of the last digit
	}{
		{"E_0(π/2)", math.Pi / 2, 0, 1.000, 5e-4},
		{"E_5(π/2)", math.Pi / 2, 5, 0.213, 5e-4},
		{"E_10(π/2)", math.Pi / 2, 10, 0.0377, 5e-5},
		{"E_20(π/2)", math.Pi / 2, 20, 0.00118, 5e-6},
		{"E_0(3π/4)", 3 * math.Pi / 4, 0, 1.000, 5e-4},
		{"E_5(3π/4)", 3 * math.Pi / 4, 5, 0.854, 5e-4},
		{"E_10(3π/4)", 3 * math.Pi / 4, 10, 0.579, 5e-4},
		{"E_20(3π/4)", 3 * math.Pi / 4, 20, 0.262, 5e-4},
	} {
		low, high := Approx(Arc(c.alpha, 801), c.m, 1e-3)
		if high > low*(1+1e-3) {
			t.Errorf("%s: no end, the bounds are %v and %v", c.name, low, high)
		}
		near(t, c.name, low, c.want, c.tol+1e-3*c.want)
		near(t, c.name, high, c.want, c.tol+1e-3*c.want)
		if c.m >= 10 {
			s := math.Sin(c.alpha / 2)
			f := (1 + math.Cos(c.alpha/2)) * math.Pow(s, float64(c.m+1))
			near(t, c.name+" by the formula", f, c.want, c.tol)
		}
	}
}

// On the full circle no polynomial is better than 0.
func TestCircle(t *testing.T) {
	low, high := Approx(Arc(math.Pi, 801), 6, 1e-2)
	if low < 0.99 || high > 1.01 {
		t.Errorf("the bounds are %v and %v, want about 1", low, high)
	}
}

func line(z, w complex128) complex128 { return w - z - 1 }

func TestWinding(t *testing.T) {
	jump := 2 * math.Pi / 3
	// A function without zeros on the torus.
	free := func(z, w complex128) complex128 { return z * w * cmplx.Exp(z+w*w) }
	for _, c := range []struct {
		theta      float64
		line, free int
	}{
		{0.1, 0, 1}, {math.Pi / 2, 0, 1}, {0.99 * jump, 0, 1}, {1.01 * jump, 1, 1},
		{5 * math.Pi / 6, 1, 1}, {1.99 * jump, 1, 1}, {2.01 * jump, 0, 1}, {6, 0, 1},
	} {
		if got := Winding(line, c.theta, 2000); got != c.line {
			t.Errorf("w - z - 1 at θ = %v: %d, want %d", c.theta, got, c.line)
		}
		if got := Winding(free, c.theta, 2000); got != c.free {
			t.Errorf("no zeros at θ = %v: %d, want %d", c.theta, got, c.free)
		}
		both := func(z, w complex128) complex128 { return line(z, w) * free(z, w) }
		if got := Winding(both, c.theta, 2000); got != c.line+c.free {
			t.Errorf("the product at θ = %v: %d, want %d", c.theta, got, c.line+c.free)
		}
	}
}

// The two zeros on the torus are exp(±2πi/3) with w = exp(±πi/3).
func TestZeros(t *testing.T) {
	for _, s := range []float64{1, -1} {
		h := line(cmplx.Rect(1, s*2*math.Pi/3), cmplx.Rect(1, s*math.Pi/3))
		near(t, "the value at a zero", cmplx.Abs(h), 0, 1e-15)
	}
}

// F(1/2) for the function F(z) = sin(πz)/π · Σ (-1)^m m!/(z-m) · (z/m)^(2m),
// where the term for m = 0 is 1/z.
func TestGrowth(t *testing.T) {
	z := 0.5
	s, f := 1/z, 1.0
	for m := 1; m <= 40; m++ {
		k := float64(m)
		f *= -k
		s += f / (z - k) * math.Pow(z/k, 2*k)
	}
	near(t, "F(1/2)", math.Sin(math.Pi*z)/math.Pi*s, 0.794, 5e-4)
}
