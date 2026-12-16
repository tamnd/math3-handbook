package ode

import (
	"math"
	"testing"
)

// y' = y cos t, y(0) = 1, with the solution exp(sin t).
func fcos(t float64, y []float64) []float64 { return []float64{y[0] * math.Cos(t)} }
func jcos(t float64, y []float64) [][]float64 {
	return [][]float64{{math.Cos(t)}}
}

// The harmonic oscillator y1' = y2, y2' = -y1.
func fosc(t float64, y []float64) []float64 { return []float64{y[1], -y[0]} }
func josc(t float64, y []float64) [][]float64 {
	return [][]float64{{0, 1}, {-1, 0}}
}

// order returns the measured order log2(e(h) / e(h/2)) at t = 1 for y' = y cos t, from n and 2n steps.
func order(step Step, n int) float64 {
	err := func(n int) float64 {
		ys := Solve(step, fcos, 0, []float64{1}, 1/float64(n), n)
		return math.Abs(ys[n][0] - math.Exp(math.Sin(1)))
	}
	return math.Log2(err(n) / err(2*n))
}

func TestOrders(t *testing.T) {
	cases := []struct {
		name string
		step Step
		p    float64
		n    int
	}{
		{"euler", Euler, 1, 200},
		{"heun", Heun, 2, 100},
		{"midpoint", Midpoint, 2, 100},
		{"heun3", Explicit(Heun3Tableau), 3, 50},
		{"rk4", RK4, 4, 20},
		{"rk4-tableau", Explicit(RK4Tableau), 4, 20},
		{"implicit-euler", ImplicitEuler(jcos), 1, 200},
		{"trapezoid", Trapezoid(jcos), 2, 100},
	}
	for _, c := range cases {
		if q := order(c.step, c.n); math.Abs(q-c.p) > 0.1 {
			t.Errorf("%s: measured order %.3f, want %g", c.name, q, c.p)
		}
	}
}

func TestTableauMatches(t *testing.T) {
	y := []float64{0.3, -1.2}
	for _, c := range []struct {
		a, b Step
	}{{RK4, Explicit(RK4Tableau)}, {Heun, Explicit(HeunTableau)}, {Midpoint, Explicit(MidpointTableau)},
		{Euler, Explicit(EulerTableau)}} {
		if d := Diff(c.a(fosc, 0.1, y, 0.2), c.b(fosc, 0.1, y, 0.2)); d > 1e-15 {
			t.Errorf("tableau and direct step differ by %g", d)
		}
	}
}

func TestDoPriTolerance(t *testing.T) {
	problems := []struct {
		name  string
		f     F
		y0    []float64
		t1    float64
		exact []float64
	}{
		{"decay", func(t float64, y []float64) []float64 { return []float64{-y[0]} }, []float64{1}, 5,
			[]float64{math.Exp(-5)}},
		{"cos", fcos, []float64{1}, 10, []float64{math.Exp(math.Sin(10))}},
		{"oscillator", fosc, []float64{1, 0}, 20, []float64{math.Cos(20), -math.Sin(20)}},
	}
	for _, p := range problems {
		for _, tol := range []float64{1e-4, 1e-6, 1e-8, 1e-10} {
			r := DoPri(p.f, 0, p.t1, p.y0, tol, 0.01)
			n := len(r.T) - 1
			if math.Abs(r.T[n]-p.t1) > 1e-12 {
				t.Errorf("%s: ends at %g", p.name, r.T[n])
			}
			// The control bounds the error of each step, so the global error may grow with the length of the
			// interval; we ask for at most tol (1 + t1).
			e := Diff(r.Y[n], p.exact)
			if e > tol*(1+p.t1) {
				t.Errorf("%s tol %g: error %g", p.name, tol, e)
			}
			t.Logf("%s tol %g: error/tol %.3g, evals %d", p.name, tol, e/tol, r.Evals)
		}
	}
}

func TestTrapezoidEnergy(t *testing.T) {
	ys := Solve(Trapezoid(josc), fosc, 0, []float64{1, 0}, 0.1, 10000)
	for _, y := range ys {
		if e := y[0]*y[0] + y[1]*y[1]; math.Abs(e-1) > 1e-12 {
			t.Fatalf("energy %v", e)
		}
	}
}

func TestSymplecticEulerEnergy(t *testing.T) {
	// q' = p, p' = -q with h = 0.1: the energy stays within h/2 of 1/2 for all time.
	q, p := []float64{1}, []float64{0}
	h := 0.1
	force := func(q []float64) []float64 { return []float64{-q[0]} }
	for k := 0; k < 100000; k++ {
		q, p = SymplecticEuler(force, q, p, h)
		if e := (q[0]*q[0] + p[0]*p[0]) / 2; math.Abs(e-0.5) > h/2 {
			t.Fatalf("step %d: energy %v", k, e)
		}
	}
}

func TestImplicitEulerStiff(t *testing.T) {
	// y' = -50 (y - cos t): with h = 0.1 explicit Euler grows and implicit Euler stays near cos t.
	f := func(t float64, y []float64) []float64 { return []float64{-50 * (y[0] - math.Cos(t))} }
	j := func(t float64, y []float64) [][]float64 { return [][]float64{{-50}} }
	ex := Solve(Euler, f, 0, []float64{0}, 0.1, 20)
	im := Solve(ImplicitEuler(j), f, 0, []float64{0}, 0.1, 20)
	if math.Abs(ex[20][0]) < 1e5 {
		t.Errorf("explicit Euler did not grow: %g", ex[20][0])
	}
	if d := math.Abs(im[20][0] - math.Cos(2)); d > 0.02 {
		t.Errorf("implicit Euler error %g", d)
	}
	// The fixed point iteration diverges for h L = 5 and converges for h L = 0.5.
	if z, _ := FixedPointEuler(f, 0, []float64{0}, 0.1, 30); math.Abs(z[0]) < 1e10 {
		t.Errorf("fixed point iteration did not diverge: %g", z[0])
	}
	if _, it := FixedPointEuler(f, 0, []float64{0}, 0.01, 200); it >= 200 {
		t.Errorf("fixed point iteration did not converge")
	}
}

func TestArenstorf(t *testing.T) {
	r := DoPri(Arenstorf, 0, ArenstorfT, ArenstorfY0, 1e-10, 1e-4)
	n := len(r.T) - 1
	if d := Diff(r.Y[n], ArenstorfY0); d > 1e-4 {
		t.Errorf("Arenstorf orbit does not close: %g", d)
	}
	min, max := math.Inf(1), 0.0
	for i := 1; i < n; i++ { // skip the last step, which is cut to end at T
		h := r.T[i] - r.T[i-1]
		min, max = math.Min(min, h), math.Max(max, h)
	}
	if max/min < 100 {
		t.Errorf("step sizes vary only by %g", max/min)
	}
	t.Logf("steps %d evals %d rejected %d hmin %.3g hmax %.3g", n, r.Evals, r.Rejected, min, max)
}
