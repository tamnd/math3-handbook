package kepler

import (
	"math"
	"testing"
)

// The running example: GM = 1, m = 1, x0 = (1, 0, 0), v0 = (0, 1.2, 0).
var (
	x0 = Vec{1, 0, 0}
	v0 = Vec{0, 1.2, 0}
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.9g, want %.9g", name, got, want)
	}
}

func TestElements(t *testing.T) {
	el := OrbitElements(1, 1, x0, v0)
	near(t, "E", el.E, -0.28, 1e-12)
	near(t, "a", el.Axis, 1.785714, 5e-7)
	near(t, "e", el.Ecc, 0.44, 1e-12)
	near(t, "T", el.Period, 14.9933, 5e-5)
	near(t, "rmin", el.RMin, 1, 1e-12)
	near(t, "rmax", el.RMax, 2.571429, 5e-7)
	near(t, "|A|/(GMm)", el.A.Norm(), 0.44, 1e-12)
	near(t, "p", el.P, 1.44, 1e-12)
	near(t, "n", 2*math.Pi/el.Period, 0.419066, 5e-7)
}

func TestElementsMass(t *testing.T) {
	// The mass m drops out of p, e, a and T.
	el := OrbitElements(1, 3, x0, v0)
	near(t, "E", el.E, -0.84, 1e-12)
	near(t, "e", el.Ecc, 0.44, 1e-12)
	near(t, "a", el.Axis, 25.0/14, 1e-12)
	near(t, "p", el.P, 1.44, 1e-12)
}

func TestConics(t *testing.T) {
	speeds := []float64{1, 1.2, math.Sqrt2, 1.6}
	eccs := []float64{0, 0.44, 1, 1.56}
	for i, s := range speeds {
		el := OrbitElements(1, 1, x0, Vec{0, s, 0})
		near(t, "e", el.Ecc, eccs[i], 1e-12)
	}
}

func TestTenPeriods(t *testing.T) {
	el := OrbitElements(1, 1, x0, v0)
	const n = 4000
	h := el.Period / n
	s := State{x0, v0}
	f := Newton(1)
	worst := 0.0
	for k := 0; k < 10*n; k++ {
		s = Step(f, s, h)
		a := OrbitElements(1, 1, s.X, s.V).A
		worst = math.Max(worst, a.Add(el.A.Scale(-1)).Norm())
	}
	if worst > 1e-8 {
		t.Errorf("A moved by %g", worst)
	}
	if d := s.X.Add(x0.Scale(-1)).Norm(); d > 1e-7 {
		t.Errorf("after ten periods the point is %g from the start", d)
	}
}

func TestKeplerEquation(t *testing.T) {
	const e = 0.44
	for i := 0; i < 100; i++ {
		l := -10 + 20*float64(i)/99
		u := SolveKepler(l, e)
		if r := u - e*math.Sin(u) - l; math.Abs(r) > 1e-12 {
			t.Errorf("l = %g: residual %g", l, r)
		}
	}
	near(t, "u(pi/2)", SolveKepler(math.Pi/2, e), 1.975289, 5e-7)
}

func TestPositionAgainstRK4(t *testing.T) {
	el := OrbitElements(1, 1, x0, v0)
	nm := 2 * math.Pi / el.Period
	const n = 4000
	h := el.Period / n
	s := State{x0, v0}
	f := Newton(1)
	for k := 1; k <= n; k++ {
		s = Step(f, s, h)
		if k%400 == 0 {
			p := Position(el.Axis, el.Ecc, nm, float64(k)*h)
			if d := p.Add(s.X.Scale(-1)).Norm(); d > 1e-8 {
				t.Errorf("step %d: Kepler's equation and RK4 differ by %g", k, d)
			}
		}
	}
	q := Position(el.Axis, el.Ecc, nm, el.Period/4)
	near(t, "x(T/4)", q[0], -1.488487, 5e-7)
	near(t, "y(T/4)", q[1], 1.474163, 5e-7)
}

func TestPendulum(t *testing.T) {
	near(t, "T(pi/2)", PendulumPeriod(math.Pi/2), 7.416299, 5e-7)
	near(t, "T(1)", PendulumPeriod(1), 6.699976, 5e-7)
	near(t, "T(0.1)", PendulumPeriod(0.1), 6.287115, 5e-7)
}
