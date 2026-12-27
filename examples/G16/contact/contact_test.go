package contact

import (
	"math"
	"math/cmplx"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.12g, want %.12g", name, got, want)
	}
}

func TestSideways(t *testing.T) {
	for _, u := range []float64{0.01, 0.3, 1, 2.5} {
		s := Skate{}.Sideways(u)
		near(t, "x", s.X, 0, 1e-14)
		near(t, "y", s.Y, 4*(1-math.Cos(u)), 1e-14)
		near(t, "theta", s.Theta, 0, 1e-14)
	}
	s := Skate{}.Arc(1, 1, 0.5).Arc(1, -1, 0.5)
	near(t, "half x", s.X, 2*math.Sin(0.5), 1e-14)
	near(t, "half y", s.Y, 2*(1-math.Cos(0.5)), 1e-14)
	u := ArcFor(0.01)
	near(t, "angle", u, 0.0707, 5e-5)
	near(t, "length", 4*u, 0.283, 5e-4)
	near(t, "one arc for 1 cm", 4*ArcFor(0.0001), 0.0283, 5e-5)
}

func TestReeb(t *testing.T) {
	// The orbit of z2 = 0 closes after the time a, and that of z1 = 0 after b.
	a, b := 1.0, math.Sqrt2
	z := Reeb(a, b, [2]complex128{complex(math.Sqrt(a/math.Pi), 0), 0}, a)
	near(t, "first orbit", cmplx.Abs(z[0]-complex(math.Sqrt(a/math.Pi), 0)), 0, 1e-12)
	z = Reeb(a, b, [2]complex128{0, complex(math.Sqrt(b/math.Pi), 0)}, b)
	near(t, "second orbit", cmplx.Abs(z[1]-complex(math.Sqrt(b/math.Pi), 0)), 0, 1e-12)
	// An orbit with both coordinates different from zero comes back near its start, but not to it.
	w := [2]complex128{0.3, 0.3}
	for n := 1; n < 2000; n++ {
		v := Reeb(a, b, w, float64(n)*a) // the first coordinate is back at the integer times only
		if cmplx.Abs(v[1]-w[1]) < 1e-5 {
			t.Errorf("the orbit closes after %d turns", n)
		}
	}
	// On E(1, 2) each orbit is closed with the period 2.
	v := Reeb(1, 2, w, 2)
	near(t, "period 2", cmplx.Abs(v[0]-w[0])+cmplx.Abs(v[1]-w[1]), 0, 1e-12)
}

func TestFronts(t *testing.T) {
	for _, c := range []struct {
		name    string
		front   []Event
		tb, rot int
	}{
		{"unknot", Unknot, -1, 0},
		{"unknot with a down zigzag", Zigzag(Unknot, 1, 0, true), -2, 1},
		{"unknot with an up zigzag", Zigzag(Unknot, 1, 0, false), -2, -1},
		{"right trefoil", RightTrefoil, 1, 0},
		{"left trefoil", LeftTrefoil, -6, 1},
	} {
		tb, rot, err := Invariants(c.front)
		if err != nil || tb != c.tb || rot != c.rot {
			t.Errorf("%s: tb = %d, rot = %d, %v", c.name, tb, rot, err)
		}
	}
	for k := 1; k < len(RightTrefoil); k++ {
		for _, down := range []bool{true, false} {
			tb, rot, err := Invariants(Zigzag(RightTrefoil, k, 0, down))
			if err != nil || tb != 0 || rot*rot != 1 {
				t.Errorf("zigzag before event %d: tb = %d, rot = %d, %v", k, tb, rot, err)
			}
		}
	}
	link := []Event{{'L', 0}, {'L', 2}, {'X', 1}, {'X', 1}, {'R', 2}, {'R', 0}}
	if _, _, err := Invariants(link); err == nil {
		t.Error("a front of two curves was accepted")
	}
}

// starts are the six closed characteristics of the averaged problem.
func starts() []Vec {
	r, s := 1/math.Sqrt(math.Pi), 1/math.Sqrt(2*math.Pi)
	return []Vec{{r, 0, 0, 0}, {0, 0, r, 0}, {s, 0, s, 0}, {s, 0, -s, 0}, {s, 0, 0, s}, {s, 0, 0, -s}}
}

func TestClosed(t *testing.T) {
	const eps = 0.1
	h, x := Quartic(eps)
	mean := []float64{0, 0, 3.0 / 32, 3.0 / 32, 1.0 / 32, 1.0 / 32}
	want := []float64{1, 1, 0.99095, 0.99095, 0.99690, 0.99690}
	for i, z := range starts() {
		w, T, worst := Closed(h, x, z, 1)
		if worst > 1e-10 {
			t.Errorf("orbit %d: the error is %g", i, worst)
		}
		a := Area(x, w, T)
		t.Logf("orbit %d: start %.6f, time %.6f, period of the Reeb field %.8f, first order %.6f", i, w, T, a, 1-eps*mean[i])
		near(t, "first order", a, 1-eps*mean[i], 0.02*eps)
		near(t, "period", a, want[i], 5e-6)
	}
}

// TestClosedOrder halves eps. The difference from the first order must fall to about a quarter.
func TestClosedOrder(t *testing.T) {
	diff := func(eps float64, i int, m float64) float64 {
		h, x := Quartic(eps)
		w, T, worst := Closed(h, x, starts()[i], 1)
		if worst > 1e-10 {
			t.Errorf("eps %g, orbit %d: the error is %g", eps, i, worst)
		}
		return Area(x, w, T) - (1 - eps*m)
	}
	for _, c := range []struct {
		i int
		m float64
	}{{2, 3.0 / 32}, {4, 1.0 / 32}} {
		a, b := diff(0.1, c.i, c.m), diff(0.05, c.i, c.m)
		t.Logf("orbit %d: %.4g and %.4g, quotient %.3f", c.i, a, b, a/b)
		near(t, "quotient", a/b, 4, 0.1)
	}
}
