package risk

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", name, got, want, tol)
	}
}

// Section 2.1 and Section 2.4: the two risks for ten tosses.
func TestTenTosses(t *testing.T) {
	mm := func(x int) float64 { return MinimaxProportion(10, x) }
	share := func(x int) float64 { return float64(x) / 10 }
	level := 1 / (4 * math.Pow(math.Sqrt(10)+1, 2))
	near(t, "constant risk", level, 0.014430, 5e-7)
	for p := 0.0; p <= 1; p += 0.05 {
		near(t, "minimax rule", ProportionRisk(10, p, mm), level, 1e-14)
		near(t, "share", ProportionRisk(10, p, share), p*(1-p)/10, 1e-14)
	}
	p := (1 - math.Sqrt(1-40*level)) / 2
	near(t, "left crossing", p, 0.1749, 5e-5)
	near(t, "right crossing", 1-p, 0.8251, 5e-5)
	near(t, "estimate from 7 heads", mm(7), 0.6519, 5e-5)
	t.Logf("n=100 level %.6f, half width %.4f", 1/(4*121.0), math.Sqrt(0.25-100/(4*121.0)))
}

func TestJamesStein(t *testing.T) {
	for _, c := range []struct {
		d       int
		s, want float64
	}{{10, 0, 2}, {10, 5, 4.78}, {10, 10, 6.21}, {10, 20, 7.59}, {10, 40, 8.62}, {10, 100, 9.40}, {3, 0, 2}, {3, 3, 2.59}} {
		near(t, "James-Stein", JamesSteinRisk(c.d, c.s), c.want, 0.005)
		t.Logf("d=%d s=%g JS %.4f plus %.4f", c.d, c.s, JamesSteinRisk(c.d, c.s), PositivePartRisk(c.d, c.s))
	}
	for _, a := range []float64{0, 1, 2, 3, math.Sqrt(20), 6, 8} {
		t.Logf("first coordinate d=10 t=%.3f: %.4f", a, FirstCoordinateRisk(10, a))
	}
}

var players = []struct {
	name        string
	first, rest float64
}{
	{"Clemente", 0.400, 0.346}, {"F. Robinson", 0.378, 0.298}, {"F. Howard", 0.356, 0.276},
	{"Johnstone", 0.333, 0.222}, {"Berry", 0.311, 0.273}, {"Spencer", 0.311, 0.270},
	{"Kessinger", 0.289, 0.263}, {"L. Alvarado", 0.267, 0.210}, {"Santo", 0.244, 0.269},
	{"Swoboda", 0.244, 0.230}, {"Unser", 0.222, 0.264}, {"Williams", 0.222, 0.256},
	{"Scott", 0.222, 0.303}, {"Petrocelli", 0.222, 0.264}, {"E. Rodriguez", 0.222, 0.226},
	{"Campaneris", 0.200, 0.285}, {"Munson", 0.178, 0.316}, {"Alvis", 0.156, 0.200},
}

func TestPlayers(t *testing.T) {
	var y, p []float64
	mean := 0.0
	for _, a := range players {
		y, p = append(y, a.first), append(p, a.rest)
		mean += a.first / 18
	}
	z, factor := ShrinkToMean(y, mean*(1-mean)/45)
	near(t, "mean", mean, 0.265, 5e-4)
	near(t, "factor", factor, 0.212, 5e-4)
	near(t, "error of the averages", SquaredError(y, p), 0.075, 5e-4)
	near(t, "error after shrinking", SquaredError(z, p), 0.021, 5e-4)
	better := 0
	for i := range z {
		if math.Abs(z[i]-p[i]) < math.Abs(y[i]-p[i]) {
			better++
		} else {
			t.Logf("worse for %s: %.4f %.4f %.3f", players[i].name, y[i], z[i], p[i])
		}
	}
	if better != 16 {
		t.Errorf("better for %d players, want 16", better)
	}
	t.Logf("mean %.5f factor %.5f errors %.5f %.5f Clemente %.4f Munson %.4f", mean, factor, SquaredError(y, p), SquaredError(z, p), z[0], z[16])
}

func TestCoin(t *testing.T) {
	r := CoinTests(1.0/3, 2.0/3)
	near(t, "value", r[0b1100][0], 7.0/27, 1e-14)
	near(t, "value", r[0b1100][1], 7.0/27, 1e-14)
	for _, n := range []int{10, 100, 1000, 10000, 100000} {
		prior, share, low, high := Play(r, n)
		bound := math.Sqrt(math.Ln2 / (2 * float64(n)))
		if low > 7.0/27+1e-12 || high < 7.0/27-1e-12 || high-low > bound {
			t.Errorf("n = %d: [%v, %v], bound %v", n, low, high, bound)
		}
		t.Logf("n=%d prior %.4f low %.5f high %.5f gap %.5f bound %.5f share %.3f", n, prior[0], low, high, high-low, bound, share)
	}
	r = CoinTests(0.5, 0.75)
	prior, share, low, high := Play(r, 100000)
	t.Logf("1/2 vs 3/4: prior %.4f low %.5f high %.5f share %.4f", prior[0], low, high, share)
}

func TestBoundedMean(t *testing.T) {
	for _, m := range []float64{0.5, 1, 1.05, 1.06, 1.5} {
		rule := func(x float64) float64 { return m * math.Tanh(m*x) }
		end, worst := MeanRisk(m, rule), 0.0
		for i := 0; i <= 200; i++ {
			worst = max(worst, MeanRisk(m*float64(i)/200, rule))
		}
		t.Logf("m=%g end %.5f worst %.5f at0 %.5f linear %.5f", m, end, worst, MeanRisk(0, rule), m*m/(1+m*m))
	}
	w, r := ThreePoints(1.5)
	rule := PriorMean([]float64{-1.5, 0, 1.5}, []float64{(1 - w) / 2, w, (1 - w) / 2})
	worst := 0.0
	for i := 0; i <= 600; i++ {
		worst = max(worst, MeanRisk(1.5*float64(i)/600, rule))
	}
	t.Logf("m=1.5 w=%.5f r=%.5f worst %.5f", w, r, worst)
}
