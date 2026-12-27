package steepest

import (
	"math"
	"math/cmplx"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.16g, want %.16g within %.1e", name, got, want, tol)
	}
}

// One side of the peak of Gamma(x+1), Example ex:sdpt-one-side.
func TestCoefficients(t *testing.T) {
	p := []float64{1.0 / 2, -1.0 / 3, 1.0 / 4, -1.0 / 5, 1.0 / 6}
	q := []float64{1, 0, 0, 0, 0}
	c := Coefficients(2, 1, p, q)
	near(t, "c_0", c[0], 1/math.Sqrt2, 1e-15)
	near(t, "c_1", c[1], 2.0/3, 1e-15)
	near(t, "c_2", c[2], math.Sqrt2/12, 1e-15)
	near(t, "three terms", Laplace(2, 1, c[:3], 10), 0.466302, 5e-7)
	near(t, "five terms", Laplace(2, 1, c, 10), 0.466021568, 1e-5)
	// The two sides together give Stirling's series 1 + 1/(12x) + 1/(288x^2).
	near(t, "A", math.Sqrt(math.Pi)*c[2]/math.Sqrt(2*math.Pi), 1.0/12, 1e-15)
	near(t, "next", 2*math.Gamma(2.5)*c[4]/math.Sqrt(2*math.Pi), 1.0/288, 1e-14)
}

// The formula for A with g = e^(t/2) (1+t), phi = t^2/2 + t^3/9 + t^4/5.
func TestInterior(t *testing.T) {
	p := []float64{1.0 / 2, 1.0 / 9, 1.0 / 5}
	q := []float64{1, 1.5, 0.625}
	c := Coefficients(2, 1, p, q)
	f2, f3, f4, g1, g2 := 1.0, 6.0/9, 24.0/5, 1.5, 1.25
	a := g2/(2*f2) - g1*f3/(2*f2*f2) - f4/(8*f2*f2) + 5*f3*f3/(24*f2*f2*f2)
	near(t, "A", math.Sqrt(0.5)*c[2], a, 1e-15)
}

func TestAiry(t *testing.T) {
	const ai5 = 1.0834442813607442e-4
	near(t, "Ai(5), 5 nodes", real(Airy(5, 0.15, 5))/ai5, 1, 4e-7)
	near(t, "Ai(5), 10 nodes", real(Airy(5, 0.1, 10))/ai5, 1, 3e-11)
	near(t, "Ai(5), 20 nodes", real(Airy(5, 0.05, 20))/ai5, 1, 5e-15)
	near(t, "Ai(1), 20 nodes", real(Airy(1, 0.08, 20)), 0.13529241631288142, 1e-15)
	want := complex(0.0016977668572654568, -0.040718017053223981)
	for i, tol := range []float64{1e-4, 2e-7, 4e-13} {
		h, n := []float64{0.17, 0.1, 0.06}[i], []int{5, 10, 20}[i]
		near(t, "Ai(2+i)", cmplx.Abs(Airy(2+1i, h, n)-want)/cmplx.Abs(want), 0, tol)
	}
}

// The path for e^z - z is the curve a = ln(b / sin b), and the path for
// t^3/3 - t from 1 is the hyperbola a^2 - b^2/3 = 1.
func TestTrace(t *testing.T) {
	exp := func(z complex128) (w, d1, d2 complex128) {
		e := cmplx.Exp(z)
		return e - z, e - 1, e
	}
	path := Trace(exp, 0, 1i, 0.02, 150)
	last := path[len(path)-1]
	if len(path) != 151 || imag(last) < 2 || real(last) < 0.8 {
		t.Errorf("the path ends at %v", last)
	}
	for _, z := range path[1:] {
		b := imag(z)
		near(t, "curve", real(z), math.Log(b/math.Sin(b)), 1e-10)
	}
	airy := func(z complex128) (w, d1, d2 complex128) {
		return z*z*z/3 - z, z*z - 1, 2 * z
	}
	for _, z := range Trace(airy, 1, -1i, 0.05, 100) {
		near(t, "hyperbola", real(z)*real(z)-imag(z)*imag(z)/3, 1, 1e-10)
		if imag(z) > 0 {
			t.Errorf("wrong side: %v", z)
		}
	}
}
