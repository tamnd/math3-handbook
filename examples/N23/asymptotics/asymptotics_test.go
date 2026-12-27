package asymptotics

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.16g, want %.16g within %.1e", name, got, want, tol)
	}
}

func TestSeries(t *testing.T) {
	s := make(Series, 6)
	for n := range s {
		s[n] = Euler(1)(n)
	}
	for n, want := range []float64{1, -2, 5, -16, 64, -312} {
		near(t, "S^2", Mul(s, s)[n], want, 0)
	}
	one := Series{1, 0, 0, 0, 0, 0}
	inv := Div(one, s)
	for n, want := range []float64{1, 1, -1, 3, -13, 71} {
		near(t, "1/S", inv[n], want, 0)
	}
	for n, c := range Mul(inv, s) {
		near(t, "product", c, one[n], 0)
	}
}

func TestS(t *testing.T) {
	for _, c := range [][2]float64{
		{0, 1}, {0.05, 0.9543709099192168}, {0.1, 0.9156333393978808},
		{0.2, 0.852110881423661}, {0.5, 0.722657233776445}, {1, 0.596347362323194},
	} {
		near(t, "S", S(c[0]), c[1], 1e-14)
	}
}

// The tables of Sections 5.1 and 5.8.
func TestTable(t *testing.T) {
	errs := map[int]float64{1: 8.44e-2, 2: -1.56e-2, 5: 7.67e-4, 9: 1.86e-4, 10: -1.77e-4, 11: 1.86e-4, 15: 5.15e-4, 20: -8.02e-3}
	sum := 0.0
	for n := 0; n <= 20; n++ {
		if want, ok := errs[n]; ok {
			near(t, "s_N - S", sum-S(0.1), want, 0.005*math.Abs(want))
		}
		sum += Euler(0.1)(n)
	}
	for _, c := range []struct {
		x        float64
		n        int
		err, om  float64
		majorant float64
	}{
		{0.2, 5, 1.83e-2, 3.84e-2, 4.10e-2},
		{0.1, 10, 1.77e-4, 3.63e-4, 3.90e-4},
		{0.05, 20, 1.15e-8, 2.32e-8, 2.51e-8},
	} {
		sum, n, omitted := SumBest(Euler(c.x))
		// The terms with the numbers 1/x - 1 and 1/x have the same size, so
		// rounding decides between N and N - 1 terms.
		if n != c.n && n != c.n-1 {
			t.Errorf("x = %g: %d terms, want %d", c.x, n, c.n)
		}
		if n == c.n-1 {
			sum += Euler(c.x)(n)
		}
		near(t, "error", math.Abs(S(c.x)-sum), c.err, 0.005*c.err)
		near(t, "omitted", omitted, c.om, 0.005*c.om)
		near(t, "bound", math.Exp(1-1/c.x)/math.Sqrt(c.x), c.majorant, 0.005*c.majorant)
	}
}

func TestFormal(t *testing.T) {
	rho, a := Formal([]float64{1, 0, -0.25}, -1, 4)
	near(t, "rho", rho, 0, 0)
	for k, want := range []float64{1, -1.0 / 8, 9.0 / 128, -75.0 / 1024} {
		near(t, "a_k", a[k], want, 1e-16)
	}
	rho, a = Formal([]float64{1, 2}, 1, 5) // w = x e^x
	near(t, "rho", rho, 1, 0)
	for k, want := range []float64{1, 0, 0, 0, 0} {
		near(t, "a_k", a[k], want, 0)
	}
	rho, a = Formal([]float64{1, 2}, -1, 3)
	near(t, "rho", rho, -1, 0)
	for k, want := range []float64{1, -1, 1.5} {
		near(t, "a_k", a[k], want, 0)
	}
	_, a = Formal([]float64{1, 0, 6}, -1, 6) // a = 2·3, so the series ends
	for k, want := range []float64{1, 3, 3, 0, 0, 0} {
		near(t, "a_k", a[k], want, 0)
	}
}

func TestRoots(t *testing.T) {
	for k, want := range map[int]float64{1: 3.4256184594817, 2: 6.4372981791719, 5: 15.771284874816} {
		x, steps := TangentRoot(k)
		near(t, "root of x tan x = 1", x, want, 1e-12)
		if steps > 15 {
			t.Errorf("k = %d: %d steps", k, steps)
		}
	}
	for y, want := range map[float64]float64{1000: 5.2496028524016, 1e6: 11.38335808614, 1e100: 224.84310644512} {
		w, _ := Lambert(y)
		near(t, "W", w, want, 1e-11)
		near(t, "W e^W", w+math.Log(w), math.Log(y), 1e-12*w)
	}
}
