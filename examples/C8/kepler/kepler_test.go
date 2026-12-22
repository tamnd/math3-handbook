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

// tenPeriods runs the running orbit for ten periods with n steps per period.
// It returns the largest changes of A and E along the run and the distance
// from the start at the end.
func tenPeriods(n int) (da, de, dist float64) {
	el := OrbitElements(1, 1, x0, v0)
	h := el.Period / float64(n)
	s := State{x0, v0}
	f := Newton(1)
	for k := 0; k < 10*n; k++ {
		s = Step(f, s, h)
		g := OrbitElements(1, 1, s.X, s.V)
		da = math.Max(da, g.A.Add(el.A.Scale(-1)).Norm())
		de = math.Max(de, math.Abs(g.E-el.E))
	}
	return da, de, s.X.Add(x0.Scale(-1)).Norm()
}

// TestTenPeriods checks the table of the solution of exr:nwtn-compute.
func TestTenPeriods(t *testing.T) {
	rows := []struct {
		n            int
		da, de, dist float64
	}{
		{1000, 2.0e-8, 5.0e-10, 3.4e-7},
		{4000, 7.8e-11, 1.1e-12, 9.1e-10},
	}
	// half a unit in the last printed digit of want
	half := func(want float64) float64 {
		return 0.05 * math.Pow(10, math.Floor(math.Log10(want)))
	}
	for _, r := range rows {
		da, de, dist := tenPeriods(r.n)
		near(t, "change of A", da, r.da, half(r.da))
		near(t, "change of E", de, r.de, half(r.de))
		near(t, "distance", dist, r.dist, half(r.dist))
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
	near(t, "u(5pi/2)", SolveKepler(5*math.Pi/2, e), 8.258475, 5e-7)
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

// quadK is the trapezoid rule with n steps for K(k), the integral of
// 1/sqrt(1 - k^2 sin^2 phi) over [0, pi/2].
func quadK(k float64, n int) float64 {
	h := math.Pi / 2 / float64(n)
	sum := (1 + 1/math.Sqrt(1-k*k)) / 2
	for i := 1; i < n; i++ {
		s := k * math.Sin(float64(i)*h)
		sum += 1 / math.Sqrt(1-s*s)
	}
	return sum * h
}

func TestPendulum(t *testing.T) {
	near(t, "T(pi/2)", PendulumPeriod(math.Pi/2), 7.416299, 5e-7)
	near(t, "T(1)", PendulumPeriod(1), 6.699976, 5e-7)
	near(t, "T(0.1)", PendulumPeriod(0.1), 6.287115, 5e-7)
	near(t, "T(3)", PendulumPeriod(3), 16.155539, 5e-7)
	near(t, "K(sin 0.05)", quadK(math.Sin(0.05), 400), 1.571779, 5e-7)
	near(t, "K(sin 0.5)", quadK(math.Sin(0.5), 400), 1.674994, 5e-7)
	near(t, "K(1/sqrt 2)", quadK(math.Sqrt(0.5), 400), 1.854075, 5e-7)
}

// TestPendulumQuadrature compares the means with the quadrature of K.
func TestPendulumQuadrature(t *testing.T) {
	for i := 1; i <= 30; i++ {
		amp := 0.1 * float64(i)
		k := math.Sin(amp / 2)
		q400 := 4 * quadK(k, 400)
		if d := math.Abs(q400 - 4*quadK(k, 200)); d > 5e-7 {
			t.Errorf("A = %g: 200 and 400 steps differ by %g", amp, d)
		}
		if d := math.Abs(PendulumPeriod(amp) - q400); d > 1e-12 {
			t.Errorf("A = %g: the means and the quadrature differ by %g", amp, d)
		}
	}
}

// TestRosette checks the orbit of fig:nwtn-rosette in U = -1/r - 0.05/r^2:
// the farthest distance 67/33 and the turn 0.230229 of the nearest point.
func TestRosette(t *testing.T) {
	f := func(x Vec) Vec {
		r := x.Norm()
		return x.Scale(-1/(r*r*r) - 0.1/(r*r*r*r))
	}
	const h = 0.01
	s := State{x0, v0}
	rs := []float64{1}
	th := []float64{0}
	for k := 0; k < 1500; k++ {
		s = Step(f, s, h)
		a := math.Atan2(s.X[1], s.X[0])
		for a < th[len(th)-1]-math.Pi {
			a += 2 * math.Pi
		}
		rs = append(rs, s.X.Norm())
		th = append(th, a)
	}
	// peak fits a parabola through the samples i-1, i, i+1 of r and returns
	// r and the angle at its vertex.
	peak := func(i int) (float64, float64) {
		a, b, c := rs[i-1], rs[i], rs[i+1]
		o := (a - c) / (2 * (a - 2*b + c))
		ta, tb, tc := th[i-1], th[i], th[i+1]
		return b - (a-c)*o/4, tb + o*(tc-ta)/2 + o*o*(ta-2*tb+tc)/2
	}
	var rmax, turn float64
	gotMax, gotMin := false, false
	for i := 1; i+1 < len(rs) && !gotMin; i++ {
		switch {
		case !gotMax && rs[i-1] < rs[i] && rs[i] > rs[i+1]:
			rmax, _ = peak(i)
			gotMax = true
		case gotMax && rs[i-1] > rs[i] && rs[i] < rs[i+1]:
			_, a := peak(i)
			turn = a - 2*math.Pi
			gotMin = true
		}
	}
	if !gotMin {
		t.Fatal("no second nearest point in the run")
	}
	near(t, "rmax", rmax, 67.0/33, 5e-7)
	near(t, "turn", turn, 0.230229, 5e-7)
	near(t, "2 pi/gamma - 2 pi", 2*math.Pi*(math.Sqrt(72.0/67)-1), 0.230229, 5e-7)
}
