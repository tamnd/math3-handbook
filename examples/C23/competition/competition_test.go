package competition

import (
	"math"
	"math/rand/v2"
	"testing"
)

// near reports whether got is within tol of want, relative to the size of want when it is above 1.
func near(got, want, tol float64) bool {
	return math.Abs(got-want) <= tol*math.Max(1, math.Abs(want))
}

func check(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !near(got, want, tol) {
		t.Errorf("%s = %.10g, want %.10g", name, got, want)
	}
}

// The four cases of two competitors with rho = 1 on a grid of positive starts.
func TestFourCases(t *testing.T) {
	cases := []struct {
		a, b float64
		want string
	}{{0.5, 1.5, "first"}, {1.5, 0.5, "second"}, {0.5, 0.5, "both"}, {1.5, 1.5, "saddle"}}
	for _, c := range cases {
		if got := Outcome(c.a, c.b); got != c.want {
			t.Errorf("Outcome(%g, %g) = %s, want %s", c.a, c.b, got, c.want)
		}
		ex, ey, _ := Inner(c.a, c.b)
		for i := 1; i <= 9; i++ {
			for j := 1; j <= 9; j++ {
				x0, y0 := 0.2*float64(i), 0.2*float64(j)+0.01
				e := Flow(Competitors(c.a, c.b, 1), []float64{x0, y0}, 0.01, 5000)
				wx, wy := 0.0, 0.0
				switch c.want {
				case "first":
					wx = 1
				case "second":
					wy = 1
				case "both":
					wx, wy = ex, ey
				case "saddle": // for a = b and rho = 1 the line y = x separates the two basins
					if x0 > y0 {
						wx = 1
					} else {
						wy = 1
					}
				}
				if !near(e[0], wx, 1e-4) || !near(e[1], wy, 1e-4) {
					t.Errorf("a=%g b=%g from (%g, %g): %v, want (%g, %g)", c.a, c.b, x0, y0, e, wx, wy)
				}
			}
		}
	}
	l1, l2 := Eig2(Jacobian(0.5, 0.5, 1, 2.0/3, 2.0/3))
	check(t, "eigenvalue at E", real(l1), -1, 1e-12)
	check(t, "eigenvalue at E", real(l2), -1.0/3, 1e-12)
	l1, l2 = Eig2(Jacobian(1.5, 1.5, 1, 0.4, 0.4))
	check(t, "saddle eigenvalue", real(l1), -1, 1e-12)
	check(t, "saddle eigenvalue", real(l2), 0.2, 1e-12)
}

// The slow winner: a = 0.5, b = 1.5, rho = 10 from (0.01, 0.01).
func TestSlowWinner(t *testing.T) {
	f := Competitors(0.5, 1.5, 10)
	x := []float64{0.01, 0.01}
	h := 1e-4
	ymax, tmax, xat := 0.0, 0.0, 0.0
	tc, xc := 0.0, 0.0
	for i := 1; i <= 200000; i++ {
		Step(f, x, h)
		s := float64(i) * h
		if x[1] > ymax {
			ymax, tmax, xat = x[1], s, x[0]
		}
		if tc == 0 && s > 1.2 && x[0] >= x[1] {
			tc, xc = s, x[0]
		}
		switch i {
		case 50000:
			check(t, "x(5)", x[0], 0.141765, 1e-6)
			check(t, "y(5)", x[1], 0.798816, 1e-6)
		case 100000:
			check(t, "x(10)", x[0], 0.828184, 1e-6)
			check(t, "y(10)", x[1], 0.0192257, 1e-6)
		}
	}
	check(t, "largest y", ymax, 0.967089, 1e-6)
	check(t, "time of largest y", tmax, 1.1234, 1e-3)
	check(t, "x at largest y", xat, 0.0219407, 1e-6)
	check(t, "time of equal sizes", tc, 7.5684, 1e-3)
	check(t, "equal size", xc, 0.41936, 1e-4)
	check(t, "x(20)", x[0], 0.99999, 1e-5)
	if x[1] > 1e-22 {
		t.Errorf("y(20) = %g, want about 6.17e-23", x[1])
	}
}

// The velocity of a = b = 0.5, rho = 1 from (0.1, 0.9): y' turns once, and x' stays positive.
func TestVelocity(t *testing.T) {
	f := Competitors(0.5, 0.5, 1)
	x, dx := []float64{0.1, 0.9}, make([]float64, 2)
	h := 1e-4
	turns := 0
	f(x, dx)
	prev := dx[1]
	for i := 1; i <= 100000; i++ {
		Step(f, x, h)
		f(x, dx)
		if dx[0] <= 0 {
			t.Fatalf("x' = %g at t = %g", dx[0], float64(i)*h)
		}
		if prev > 0 && dx[1] <= 0 {
			turns++
			check(t, "turn time", float64(i)*h, 1.0878, 1e-3)
			check(t, "x at turn", x[0], 0.157129, 1e-4)
			check(t, "y at turn", x[1], 0.921437, 1e-4)
			check(t, "x' at turn", dx[0], 0.06005, 1e-4)
		}
		prev = dx[1]
	}
	if turns != 1 {
		t.Errorf("y' changes sign %d times, want 1", turns)
	}
	check(t, "x(10)", x[0], 0.623315, 1e-5)
	check(t, "y(10)", x[1], 0.705491, 1e-5)
}

// The chemostat with q = 1 and the break-even levels 0.2 and 0.5.
func TestChemostat(t *testing.T) {
	f := Chemostat(1, 5, 2)
	want := []struct{ t, r, x1, x2 float64 }{
		{5, 0.20046, 0.7968, 0.0028685},
		{10, 0.20002, 0.79983, 0.00014303},
		{20, 0.20000, 0.8, 3.5457e-07},
		{40, 0.20000, 0.8, 2.1786e-12},
	}
	for _, w := range want {
		z := Flow(f, []float64{1, 0.01, 0.01}, 0.001, int(math.Round(w.t/0.001)))
		check(t, "R", z[0], w.r, 1e-5)
		check(t, "x1", z[1], w.x1, 1e-4)
		if math.Abs(z[2]/w.x2-1) > 1e-4 {
			t.Errorf("x2(%g) = %g, want %g", w.t, z[2], w.x2)
		}
	}
}

// Time averages of x' = x(1 - y), y' = y(x - 1) from (2, 1).
func TestAverages(t *testing.T) {
	lv := func(x, dx []float64) { dx[0] = x[0] * (1 - x[1]); dx[1] = x[1] * (x[0] - 1) }
	av := Average(lv, []float64{2, 1}, 1e-4, 66085)
	check(t, "average x over a period", av[0], 1.000003, 2e-6)
	check(t, "average y over a period", av[1], 1.000000, 2e-6)
	av = Average(lv, []float64{2, 1}, 1e-3, 10000)
	check(t, "average x over [0,10]", av[0], 0.963655, 1e-6)
	check(t, "average y over [0,10]", av[1], 1.149097, 1e-6)
	av = Average(lv, []float64{2, 1}, 1e-3, 100000)
	check(t, "average x over [0,100]", av[0], 1.006526, 1e-6)
	check(t, "average y over [0,100]", av[1], 1.004266, 1e-6)
}

// The weights of the Lyapunov function for a = b = 0.5, rho = 1, and V(1, 1).
func TestLyapunov(t *testing.T) {
	mid, lo, hi := Weights(0.5, 0.5, 1)
	check(t, "mid", mid, 1, 1e-12)
	check(t, "lo", lo, 0.0717968, 1e-6)
	check(t, "hi", hi, 13.9282, 1e-4)
	v := Lyapunov([]float64{1, 1}, []float64{2.0 / 3, 2.0 / 3}, []float64{1, 1})
	check(t, "V(1, 1)", v, 0.1260, 1e-4)
}

// The Rosenzweig-MacArthur model with m = 2 and d = 1.
func TestRosenzweig(t *testing.T) {
	type row struct{ k, d100, d1000, d10000 float64 }
	for _, r := range []row{{1, 0.02427, 0.002764, 0.000282}, {2, 1.594e-6, 6.273e-15, 6.273e-15}, {3, 0.2747, 0.08478, 0.0342}} {
		xh, yh, _ := BreakEven(r.k, 2, 1)
		yh = math.Max(yh, 0)
		x := []float64{0.5, 0.5}
		f := Rosenzweig(r.k, 2, 1)
		for i, w := range []float64{r.d100, r.d1000, r.d10000} {
			n := []int{10000, 90000, 900000}[i]
			for range n {
				Step(f, x, 0.01)
			}
			got := math.Hypot(x[0]-xh, x[1]-yh)
			if w > 1e-10 && math.Abs(got/w-1) > 2e-3 || w <= 1e-10 && got > 1e-13 {
				t.Errorf("K=%g step %d: distance %.4g, want %.4g", r.k, i, got, w)
			}
		}
	}
	p, mn, mx := Cycle(5, 2, 1, 1.5, 0.8, 500, 1e-3)
	check(t, "period K=5", p, 15.409107, 1e-6)
	check(t, "xmin K=5", mn, 0.0465416, 1e-6)
	check(t, "xmax K=5", mx, 4.46662, 1e-5)
	p, mn, mx = Cycle(4, 2, 1, 1.5, 0.8, 1000, 1e-3)
	check(t, "period K=4", p, 13.078099, 1e-6)
	check(t, "xmin K=4", mn, 0.152942, 1e-6)
	check(t, "xmax K=4", mx, 3.13969, 1e-5)
}

// The divergence with the Dulac function has one sign right of the hump, for 1000 random parameters.
func TestDulac(t *testing.T) {
	rng := rand.New(rand.NewPCG(3, 4))
	for i := 0; i < 1000; i++ {
		m := 0.2 + 5*rng.Float64()
		d := m * (0.05 + 0.9*rng.Float64())
		xh := d / (m - d)
		k := xh + (xh+1)*rng.Float64() // xh <= K < 2 xh + 1
		for j := 0; j < 20; j++ {
			x, y := math.Exp(4*(rng.Float64()-0.5)), math.Exp(4*(rng.Float64()-0.5))
			v := DulacDiv(k, m, d, x, y)
			if v > 0 {
				t.Fatalf("m=%g d=%g K=%g at (%g, %g): divergence %g > 0", m, d, k, x, y, v)
			}
			if e := math.Abs(DulacDivNumeric(k, m, d, x, y)-v) / (1 + math.Abs(v)); e > 1e-6 {
				t.Fatalf("m=%g d=%g K=%g at (%g, %g): formula %g, differences %g", m, d, k, x, y, v, DulacDivNumeric(k, m, d, x, y))
			}
		}
	}
}

// The identity of the cyclic system, its three regimes and the waits near the saddles.
func TestCyclic(t *testing.T) {
	rng := rand.New(rand.NewPCG(1, 2))
	for i := 0; i < 1000; i++ {
		al, be := 3*rng.Float64(), 3*rng.Float64()
		x := []float64{2 * rng.Float64(), 2 * rng.Float64(), 2 * rng.Float64()}
		_, dr := Ratio(al, be, x)
		if e := math.Abs(dr - RatioDot(al, be, x)); e > 1e-14 {
			t.Fatalf("identity off by %g", e)
		}
	}
	x0 := []float64{0.3, 0.2, 0.1}
	e := Flow(Cyclic(0.8, 0.6), x0, 0.01, 20000)
	for i := range 3 {
		check(t, "inner equilibrium", e[i], 1/2.4, 1e-5)
	}
	e = Flow(Cyclic(1.3, 0.7), x0, 0.01, 20000)
	r, _ := Ratio(1.3, 0.7, e)
	check(t, "x1", e[0], 0.29636, 1e-5)
	check(t, "x2", e[1], 0.52516, 1e-5)
	check(t, "x3", e[2], 0.17848, 1e-5)
	check(t, "S", e[0]+e[1]+e[2], 1, 1e-6)
	check(t, "P/S^3 kept", r, 0.006/0.216, 1e-7)
	e = Flow(Cyclic(1.4, 0.8), x0, 0.01, 20000)
	check(t, "x1", e[0], 0.91397, 1e-5)
	check(t, "x2", e[1], 0.074405, 1e-6)
	if math.Abs(e[2]/1.0539e-12-1) > 1e-3 {
		t.Errorf("x3 = %g, want 1.0539e-12", e[2])
	}
	e = Flow(Cyclic(1.4, 0.8), []float64{0.2, 0.2, 0.2}, 0.01, 20000)
	check(t, "diagonal start", e[0], 0.3125, 1e-6)
	who, length := Visits(1.4, 0.8, x0, 400, 0.001)
	wantWho := []int{1, 2, 0, 1, 2, 0, 1}
	wantLen := []float64{9.701, 14.001, 19.066, 28.009, 45.64, 80.867, 151.32}
	if len(who) != len(wantWho) {
		t.Fatalf("visits %v %v", who, length)
	}
	for i := range who {
		if who[i] != wantWho[i] || !near(length[i], wantLen[i], 1e-9) {
			t.Errorf("visit %d: species %d length %g, want %d and %g", i, who[i], length[i], wantWho[i], wantLen[i])
		}
	}
}
