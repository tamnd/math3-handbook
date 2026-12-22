package drift

import (
	"math"
	"math/rand/v2"
	"testing"
)

func newRNG(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.8f, want %.8f within %g", what, got, want, tol)
	}
}

// TestHitZero checks the example after alg:drift-hitting: the walk with p = 0.6, the bound with psi(x) = 0.8^x, and
// the chain with the up probability 1/2 + 1/(2x), which hits 0 from x with the probability 2/(5x).
func TestHitZero(t *testing.T) {
	up := func(int) float64 { return 0.6 }
	psi := func(x int) float64 { return math.Pow(0.8, float64(x)) }
	for x := 1; x < 80; x++ {
		if d := Drift(StepRow(up), psi, x); d > 0 {
			t.Errorf("0.8^x has drift %g at %d", d, x)
		}
	}
	exact := math.Pow(2.0/3, 5)
	near(t, "(2/3)^5", exact, 0.131687, 5e-7)
	h := HitZero(up, 20)
	near(t, "h_20(5)", h[5], 0.131426, 5e-7)
	upper := h[5] + (1-h[5])*psi(20)
	if h[5] > exact || exact > upper {
		t.Errorf("%g is not in [%g, %g]", exact, h[5], upper)
	}
	near(t, "upper bound at N = 20", upper, 0.141440, 5e-7)
	h = HitZero(up, 60)
	near(t, "h_60(5)", h[5], exact, 1e-10)
	near(t, "bound at N = 60", (1-h[5])*psi(60), 1.33e-6, 0.005e-6)

	h = HitZero(NearHalf(0.5), 100000)
	for _, x := range []int{1, 2, 5, 10} {
		near(t, "hit 0 with c = 1/2", h[x], 2/(5*float64(x)), 1e-5)
	}
	// Recurrent chains: h_N(1) goes to 1, slowly for c = 1/4.
	near(t, "h_N(1), c = 0.1, N = 10^6", HitZero(NearHalf(0.1), 1000000)[1], 1, 0.0005)
	if v := HitZero(NearHalf(0.25), 1000000)[1]; v < 0.7 || v > 0.95 {
		t.Errorf("h_N(1), c = 0.25: %g", v)
	}
}

// TestQueueDrift checks the drifts of x and x^2 for the queue, and the chain with two servers of the exercises.
func TestQueueDrift(t *testing.T) {
	id := func(x int) float64 { return float64(x) }
	sq := func(x int) float64 { return float64(x * x) }
	for _, rho := range []float64{0.5, 0.8, 1, 1.2} {
		row := QueueRow(rho)
		near(t, "drift of x at 0", Drift(row, id, 0), rho, 1e-12)
		near(t, "drift of x^2 at 0", Drift(row, sq, 0), rho+rho*rho, 1e-12)
		for x := 1; x < 40; x++ {
			near(t, "drift of x", Drift(row, id, x), rho-1, 1e-12)
			near(t, "drift of x^2", Drift(row, sq, x), -2*(1-rho)*float64(x)+1-rho+rho*rho, 1e-10)
		}
	}
	row := ServerRow(1.5, 2)
	near(t, "two servers at 0", Drift(row, id, 0), 1.5, 1e-12)
	near(t, "two servers at 1", Drift(row, id, 1), 0.5, 1e-12)
	near(t, "two servers at 2", Drift(row, id, 2), -0.5, 1e-12)
}

// TestQueueGeometric checks the drift of z^x with z = 1/rho.
func TestQueueGeometric(t *testing.T) {
	rho := 0.8
	V := func(x int) float64 { return math.Pow(rho, -float64(x)) }
	lam := rho * math.Exp(1-rho)
	near(t, "lambda", lam, 0.9771, 0.00005)
	for x := 1; x < 20; x++ {
		near(t, "PV/V", Drift(QueueRow(rho), V, x)/V(x)+1, lam, 1e-9)
	}
	near(t, "PV(0)", Drift(QueueRow(rho), V, 0)+1, math.Exp(1-rho), 1e-9)
}

// TestStationaryMean checks the mean queue length rho(2-rho)/(2(1-rho)).
func TestStationaryMean(t *testing.T) {
	for _, c := range []struct{ rho, mean float64 }{{0.5, 0.75}, {0.8, 2.4}, {0.9, 4.95}} {
		pi := QueueStationary(c.rho, 400)
		s, m := 0.0, 0.0
		for x, p := range pi {
			s += p
			m += float64(x) * p
		}
		near(t, "mass", s, 1, 1e-6)
		near(t, "mean", m, c.rho*(2-c.rho)/(2*(1-c.rho)), 1e-4)
		near(t, "mean", m, c.mean, 1e-4)
	}
}

// TestLattice checks the test functions |x|^(-1/2) and |x|^(-1) for the walk on Z^3. The first has a negative drift at
// every point with coordinates of size at most 40, except at 0 and at the six points of the form (2, 0, 0).
func TestLattice(t *testing.T) {
	f, g := Power(0.5), Power(1)
	near(t, "drift of f at 0", Drift(WalkRow, f, Point{}), 0, 1e-15)
	near(t, "drift of f at e1", Drift(WalkRow, f, Point{1, 0, 0}), -0.1549, 0.00005)
	near(t, "drift of f at 2 e1", Drift(WalkRow, f, Point{2, 0, 0}), 0.0016, 0.00005)
	pos, neg := 0, 0
	const n = 40
	for a := 0; a <= n; a++ {
		for b := 0; b <= a; b++ {
			for c := 0; c <= b; c++ {
				x := Point{a, b, c}
				if a == 0 {
					continue
				}
				if d := Drift(WalkRow, f, x); d >= 0 && x != (Point{2, 0, 0}) {
					t.Errorf("drift of |x|^(-1/2) at %v is %g", x, d)
				}
				if d := Drift(WalkRow, g, x); d > 1e-13 {
					pos++
				} else if d < -1e-13 {
					neg++
				}
			}
		}
	}
	if pos == 0 || neg == 0 {
		t.Errorf("|x|^(-1): %d positive, %d negative", pos, neg)
	}
	near(t, "drift of 1/|x| at (4,0,0)", Drift(WalkRow, g, Point{4, 0, 0}), 0.00058, 0.000005)
	near(t, "drift of 1/|x| at (2,2,2)", Drift(WalkRow, g, Point{2, 2, 2}), -0.00074, 0.000005)
}

// TestNearHalf checks the drifts of log x at c = 1/4 and of x^(-1/2) at c = 1/2.
func TestNearHalf(t *testing.T) {
	L := func(x int) float64 {
		if x == 0 {
			return 0
		}
		return math.Log(float64(x))
	}
	for x := 2; x < 2000; x++ {
		d := Drift(StepRow(NearHalf(0.25)), L, x)
		if d >= 0 || d < -1/math.Pow(float64(x), 4) {
			t.Errorf("drift of log x at %d is %g", x, d)
		}
	}
	V := func(x int) float64 { return math.Pow(max(float64(x), 1), -0.5) }
	for x := 2; x < 2000; x++ {
		if d := Drift(StepRow(NearHalf(0.5)), V, x); d >= 0 {
			t.Errorf("drift of x^(-1/2) at %d is %g", x, d)
		}
	}
}

// TestTimeToEmpty checks the mean time to empty x/(1-rho): the test of the plan at rho = 0.5, the example at
// rho = 0.8 and the exercise at rho = 0.95.
func TestTimeToEmpty(t *testing.T) {
	m, se := MeanTimeToEmpty(newRNG(1), 0.5, 10, 100000)
	near(t, "rho = 0.5 from 10", m, 19.994, 0.0005)
	near(t, "standard error", se, 0.020, 0.0005)
	m, se = MeanTimeToEmpty(newRNG(2), 0.8, 10, 100000)
	near(t, "rho = 0.8 from 10", m, 50.13, 0.005)
	near(t, "standard error", se, 0.10, 0.005)
	m, se = MeanTimeToEmpty(newRNG(3), 0.95, 50, 10000)
	near(t, "rho = 0.95 from 50", m, 1009.0, 0.05)
	near(t, "standard error", se, 6.4, 0.05)
}
