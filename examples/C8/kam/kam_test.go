package kam

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s = %.12g, want %.12g within %g", name, got, want, tol)
	}
}

// TestJacobian checks that the determinant of the Jacobian matrix is 1 and
// that the matrix agrees with central differences.
func TestJacobian(t *testing.T) {
	for _, k := range []float64{0.5, 0.97, 2} {
		for i := 0; i < 1000; i++ {
			q, p := 2*math.Pi*float64(i)/1000, math.Sin(float64(i))
			_, _, j, _ := Rotor(k, q, p, 1)
			near(t, "det, one step", j[0][0]*j[1][1]-j[0][1]*j[1][0], 1, 1e-12)
		}
		_, _, j, _ := Rotor(k, 0.1, 0, 10)
		size := math.Abs(j[0][0]*j[1][1]) + math.Abs(j[0][1]*j[1][0])
		near(t, "det, ten steps", (j[0][0]*j[1][1]-j[0][1]*j[1][0]-1)/size, 0, 1e-14)
		h := 1e-6
		_, a, _, _ := Rotor(k, 0.7+h, 0.2, 5)
		_, b, _, _ := Rotor(k, 0.7-h, 0.2, 5)
		_, _, j, _ = Rotor(k, 0.7, 0.2, 5)
		near(t, "dp/dq", (a-b)/(2*h)/j[1][0], 1, 1e-7)
	}
}

// TestRotorRange checks the example of the two orbits of 10^5 steps. The orbit
// for K = 2 is chaotic, so only a bound with much room is tested for it.
func TestRotorRange(t *testing.T) {
	for i := -5; i <= 5; i++ {
		_, _, _, top := Rotor(0.5, 0.1+1e-9*float64(i), 0, 100000)
		if top < 1.44 || top > 1.47 {
			t.Errorf("max |p| for K = 0.5 is %g, want 1.44 to 1.47", top)
		}
		_, _, _, top = Rotor(2, 0.1+1e-9*float64(i), 0, 100000)
		if top < 50 {
			t.Errorf("max |p| for K = 2 is %g, want more than 50", top)
		}
	}
}

// TestSeparation checks that two orbits for K = 2 with starts 1e-9 apart are
// more than 1 apart after 40 steps, and those for K = 0.5 are not.
func TestSeparation(t *testing.T) {
	far := func(k float64, n int) float64 {
		worst := 0.0
		for i := 1; i <= n; i++ {
			_, a, _, _ := Rotor(k, 0.1, 0, i)
			_, b, _, _ := Rotor(k, 0.1+1e-9, 0, i)
			worst = math.Max(worst, math.Abs(a-b))
		}
		return worst
	}
	if far(2, 40) < 1 {
		t.Errorf("K = 2: the gap is %g after 40 steps", far(2, 40))
	}
	if far(0.5, 40) > 1e-6 {
		t.Errorf("K = 0.5: the gap is %g after 40 steps", far(0.5, 40))
	}
}

// TestAccelerator checks that for K = 2 pi the orbit from (pi/2, 0) gains
// 2 pi in each step.
func TestAccelerator(t *testing.T) {
	_, p, _, _ := Rotor(2*math.Pi, math.Pi/2, 0, 5)
	near(t, "p after 5 steps", p, 10*math.Pi, 1e-9)
}

// TestIslandWidth checks the table of the widths of the main island.
func TestIslandWidth(t *testing.T) {
	for _, c := range [][3]float64{{0.1, 1.25, 1.26}, {0.3, 2.13, 2.19}, {0.5, 2.69, 2.83}, {0.7, 3.07, 3.35}} {
		near(t, "island width", IslandWidth(c[0], 0.002, 4000), c[1], 0.0065)
		near(t, "4 sqrt K", 4*math.Sqrt(c[0]), c[2], 0.005)
	}
}

// TestDuffing checks the table of the frequencies and the bounds of the
// proposition.
func TestDuffing(t *testing.T) {
	for _, c := range [][5]float64{
		{0.01, 1, 1.003742, 1.003750, 0.000008}, {0.1, 1, 1.036717, 1.037500, 0.000783},
		{0.1, 2, 1.138908, 1.150000, 0.011092}, {0.1, 3, 1.289811, 1.337500, 0.047689},
		{1, 1, 1.317776, 1.375000, 0.057224},
	} {
		nu := DuffingFrequency(c[0], c[1], 200)
		near(t, "nu", nu, c[2], 5.1e-7)
		near(t, "first order", Lindstedt(c[0], c[1]), c[3], 5.1e-7)
		near(t, "difference", Lindstedt(c[0], c[1])-nu, c[4], 6e-7)
		near(t, "nu by the integral", DuffingExact(c[0], c[1], 200), nu, 5e-9)
		d := c[0] * c[1] * c[1]
		if nu > math.Sqrt(1+3*d/4) || nu < 1+3*d/8-57*d*d/256 {
			t.Errorf("eps = %g, a = %g: the frequency %g is outside the bounds", c[0], c[1], nu)
		}
	}
	d := 1e-3
	near(t, "second coefficient", (DuffingExact(d, 1, 400)-1-3*d/8)/(d*d), -21.0/256, 2e-4)
}

// TestKapitza checks the table of the gap between the pendulum and its
// averaged equation, for d om = 2 and 0 <= t <= 10.
func TestKapitza(t *testing.T) {
	for _, c := range [][2]float64{{20, 0.124}, {40, 0.064}, {80, 0.033}, {160, 0.016}} {
		gap, top := KapitzaGap(2/c[0], c[0], 0.5, 10, int(c[0])*200)
		near(t, "gap", gap, c[1], 5.1e-4)
		if top > 0.5 {
			t.Errorf("om = %g: the angle reaches %g", c[0], top)
		}
	}
}

// TestSlowPendulum checks the example of the pendulum whose length doubles.
func TestSlowPendulum(t *testing.T) {
	near(t, "small action", PendulumAction(1, 1e-6)/1e-6, 1, 1e-6)
	e0, e1, i0, change := SlowPendulum(0.01, 1, 20000)
	near(t, "energy at the start", e0, 0.4597, 5e-5)
	near(t, "energy at the end", e1, 0.3329, 5e-5)
	near(t, "action at the start", i0, 0.4742, 5e-5)
	near(t, "change for 0.01", change, 0.0083, 5e-5)
	_, _, _, change = SlowPendulum(0.005, 1, 40000)
	near(t, "change for 0.005", change, 0.0041, 5e-5)
	_, _, _, change = SlowPendulum(0.0025, 1, 80000)
	near(t, "change for 0.0025", change, 0.0021, 5e-5)
}

// TestDivisors checks the least divisors of the golden ratio.
func TestDivisors(t *testing.T) {
	g := (math.Sqrt(5) - 1) / 2
	c := (3 - math.Sqrt(5)) / 2
	for m := 1; m <= 1000; m++ {
		if v, z := LeastDivisor(g, m); v*float64(m) < c-1e-9 {
			t.Errorf("z = %v gives %g", z, v*float64(m))
		}
	}
	for _, w := range []struct {
		m    int
		v, r float64
	}{{1, 0.381966, 0.381966}, {2, 0.236068, 0.472136}, {3, 0.145898, 0.437694}, {5, 0.090170, 0.450850}, {8, 0.055728, 0.445825}, {13, 0.034442, 0.447744}} {
		v, _ := LeastDivisor(g, w.m)
		near(t, "divisor", v, w.v, 5.1e-7)
		near(t, "divisor times m", v*float64(w.m), w.r, 5.1e-7)
	}
	if v, z := LeastDivisor(0.6, 5); v > 1e-12 || z != [2]int{-3, 5} && z != [2]int{3, -5} {
		t.Errorf("0.6: %g at %v", v, z)
	}
}
