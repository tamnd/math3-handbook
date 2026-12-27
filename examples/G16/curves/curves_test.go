package curves

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.12g, want %.12g", name, got, want)
	}
}

func TestGraphs(t *testing.T) {
	for k := 1; k <= 6; k++ {
		near(t, "graph", Area(Graph(k), 0, 1), float64(1+k)*math.Pi, 1e-6)
	}
	// The energy of z -> z^3 on the unit disc.
	cube := func(z complex128) (u, du []complex128) { return []complex128{z * z * z}, []complex128{3 * z * z} }
	near(t, "cube", Area(cube, 0, 1), 3*math.Pi, 1e-6)
}

func TestQuotient(t *testing.T) {
	last := math.Pi
	for i := 1; i <= 100; i++ {
		s := 0.05 * float64(i)
		q := Quotient(s)
		near(t, "quotient", q, math.Pi*(2-(math.Sqrt(1+4*s*s)-1)/(2*s*s)), 1e-6)
		if q <= last || q >= 2*math.Pi {
			t.Errorf("the quotient does not rise at s = %g", s)
		}
		last = q
	}
	near(t, "s = 0.5", Quotient(0.5)/math.Pi, 1.1716, 5e-5)
	near(t, "s = 1", Quotient(1)/math.Pi, 1.3820, 5e-5)
	near(t, "s = 2", Quotient(2)/math.Pi, 1.6096, 5e-5)
}

func TestProjective(t *testing.T) {
	line := Rational([]complex128{0, 1}, []complex128{1})
	near(t, "line", Energy(line, -20, 20), math.Pi, 1e-6)
	near(t, "half a line", Energy(line, -20, 0), math.Pi/2, 1e-6)
	for _, c := range []struct {
		p, q []complex128
		d    float64
	}{
		{[]complex128{0, 0, 0, 1}, []complex128{1}, 3},
		{[]complex128{1, 0, 1}, []complex128{2, 1}, 2},
		{[]complex128{3, 1i, 0, 2}, []complex128{1, 0, 4}, 3},
	} {
		near(t, "rational map", Energy(Rational(c.p, c.q), -20, 20), c.d*math.Pi, 1e-6)
	}
}

func TestConic(t *testing.T) {
	for _, eps := range []float64{1, 0.1, 0.01, 0.001} {
		u := Conic(eps)
		near(t, "conic", Energy(u, -25, 20), 2*math.Pi, 1e-6)
		near(t, "half", Energy(u, -25, math.Log(eps)/2), math.Pi, 1e-6)
		for _, tau := range []float64{0.05, 1, 3} {
			want := math.Pi * (2*tau*tau + tau) / (tau*tau + tau + eps*eps)
			near(t, "disc", Energy(u, -25, math.Log(tau)/2), want, 1e-6)
		}
		near(t, "peak", Density(u, 0)*eps*eps, 1, 1e-12)
		near(t, "double line", Energy(DoubleLine(eps), -25, 25), 2*math.Pi, 1e-6)
	}
	// The part in the ball |x|^2 + |y|^2 < 0.1 of the chart z = 1, for eps = 0.01.
	eps, s2 := 0.01, 0.1
	root := math.Sqrt(s2*s2 - 4*eps*eps)
	got := Energy(Conic(eps), math.Log((s2-root)/2)/2, math.Log((s2+root)/2)/2)
	near(t, "ball", got, 2*math.Pi*root/(1+s2), 1e-6)
	near(t, "ball, printed", got, 0.5597, 5e-5)
	near(t, "two discs, printed", 2*math.Pi*s2/(1+s2), 0.5712, 5e-5)
}

func TestNeck(t *testing.T) {
	for _, c := range []struct{ eps, want float64 }{{0.1, 6.156239}, {0.01, 6.281929}, {0.001, 6.283173}} {
		got := Neck(c.eps, 1, 200)
		near(t, "neck", got, 2*math.Pi*math.Sqrt(1-4*c.eps*c.eps), 1e-6)
		near(t, "neck, printed", got, c.want, 1.5e-6)
	}
}
