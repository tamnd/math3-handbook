package laplace

import (
	"math"
	"math/cmplx"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %.17g, want %.17g within %.2g", name, got, want, tol)
	}
}

// sine is the transform of sin t.
func sine(s complex128) complex128 { return 1 / (s*s + 1) }

// heat is the transform of erfc(1/(2 sqrt t)).
func heat(s complex128) complex128 { return cmplx.Exp(-cmplx.Sqrt(s)) / s }

// layer is the transform of the exercise with two methods.
func layer(s complex128) complex128 {
	q := cmplx.Sqrt(s)
	return cmplx.Exp(-q) / (1 + q)
}

func TestTalbot(t *testing.T) {
	near(t, "erfc(1/2)", Talbot(heat, 1, 24), 0.479500122187, 1e-12)
	near(t, "erfc(1/2) again", Talbot(heat, 1, 24), math.Erfc(0.5), 1e-12)
	near(t, "erfc(1) at x = 3", Talbot(func(s complex128) complex128 { return cmplx.Exp(-3*cmplx.Sqrt(s)) / s }, 2.25, 24), math.Erfc(1), 1e-12)
	for _, c := range []struct {
		n         int
		sin, erfc float64
	}{{8, 0.018, 4.0e-5}, {16, 5.5e-6, 8.0e-10}, {24, 1.3e-10, 1e-13}, {32, 1e-12, 1e-12}} {
		near(t, "sin 1", Talbot(sine, 1, c.n), math.Sin(1), c.sin)
		near(t, "erfc(1/2) table", Talbot(heat, 1, c.n), math.Erfc(0.5), c.erfc)
	}
	// The poles are too far from the axis for t = 10 and 24 nodes.
	if e := math.Abs(Talbot(sine, 10, 24) - math.Sin(10)); e < 0.01 {
		t.Errorf("t = 10 with 24 nodes: error %g, expected a wrong value", e)
	}
	near(t, "sin 10 with 48 nodes", Talbot(sine, 10, 48), math.Sin(10), 1e-5)
	near(t, "parabola", math.Abs(Parabola(heat, 1, 8)-math.Erfc(0.5)), 1.06e-7, 0.01e-7)
}

func TestTwoMethods(t *testing.T) {
	// The integral over the cut, with the trapezoidal rule in y.
	cut := func(x, h float64) float64 {
		sum := 0.0
		for k := 1; ; k++ {
			y := float64(k) * h
			e := math.Exp(-x * y * y)
			if e < 1e-30 {
				return sum * h * 2 / math.Pi
			}
			sin, cos := math.Sincos(y)
			sum += e * y * (sin + y*cos) / (1 + y*y)
		}
	}
	near(t, "f(1), contour", Talbot(layer, 1, 24), 0.188940315309, 1e-12)
	near(t, "f(1), cut", cut(1, 0.05), 0.188940315309, 1e-12)
	near(t, "f(100), contour", Talbot(layer, 100, 24), 0.000553183541123, 1e-14)
	near(t, "f(100), cut", cut(100, 0.01), 0.000553183541123, 1e-15)
	two := (math.Pow(100, -1.5) - 2*math.Pow(100, -2.5)) / math.Sqrt(math.Pi)
	near(t, "two terms", two, 5.52906e-4, 1e-9)
}

func TestPostWidder(t *testing.T) {
	near(t, "factor for t^3", PostWidder(Power(3), 1, 10), 1.716, 1e-12)
	near(t, "n = 10", PostWidder(Decay, 1, 10), 0.350494, 5e-7)
	near(t, "n = 100", PostWidder(Decay, 1, 100), 0.366051, 5e-7)
	if a, b := PostWidder(Power(3), 1, 601), PostWidder(Power(3), 1, 602); a <= 1.01 || b >= 1.01 {
		t.Errorf("the error 1 percent: %g for n = 601, %g for n = 602", a, b)
	}
}

func TestAbel(t *testing.T) {
	// Abel's equation of order 1/2 with the right side t^2, in the form I^(1/2) f = t^2/sqrt(pi).
	n := 1000
	f := Abel(0.5, func(t float64) float64 { return t * t / math.Sqrt(math.Pi) }, 1, n)
	mid := 1 - 0.5/float64(n)
	near(t, "8/(3 pi) t^(3/2)", f[n-1], 8/(3*math.Pi)*math.Pow(mid, 1.5), 1e-3)
	// The numbers of the chapter: g = 1, solution 1/sqrt(pi t).
	one := func(float64) float64 { return 1 }
	for _, c := range []struct {
		n    int
		diff float64
	}{{100, 0.0014}, {200, 0.0007}} {
		f := Abel(0.5, one, 1, c.n)
		mid := 1 - 0.5/float64(c.n)
		near(t, "constant right side", f[c.n-1]-1/math.Sqrt(math.Pi*mid), c.diff, 0.6e-4)
	}
	near(t, "last value", Abel(0.5, one, 1, 100)[99], 0.567028, 5e-7)
	// The order 1 gives the difference quotients of g.
	near(t, "order 1", Abel(1, math.Sin, 1, 1000)[999], math.Cos(0.9995), 1e-6)
}
