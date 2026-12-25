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
	near(t, "level for 100 tosses", 1/(4*121.0), 0.002066, 5e-7)
	near(t, "half width for 100 tosses", math.Sqrt(0.25-100/(4*121.0)), 0.2083, 5e-5)
}

func TestJamesStein(t *testing.T) {
	for _, c := range []struct {
		d           int
		s, js, plus float64
	}{
		{10, 0, 2, 1.2577}, {10, 5, 4.7837, 4.4608}, {10, 10, 6.2091, 6.1093}, {10, 20, 7.5872, 7.5810},
		{10, 40, 8.6172, 8.6172}, {10, 100, 9.3969, 9.3969}, {3, 0, 2, 1.6025}, {3, 3, 2.5903, 2.4521},
	} {
		near(t, "James-Stein", JamesSteinRisk(c.d, c.s), c.js, 6e-5)
		near(t, "positive part", PositivePartRisk(c.d, c.s), c.plus, 6e-5)
	}
	near(t, "first coordinate", FirstCoordinateRisk(10, 0), 0.2, 6e-5)
	near(t, "first coordinate", FirstCoordinateRisk(10, 3), 2.8350, 6e-5)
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
		} else if i != 9 && i != 14 {
			t.Errorf("not better for %s", players[i].name)
		}
	}
	if better != 16 {
		t.Errorf("better for %d players, want 16", better)
	}
	near(t, "Clemente", z[0], 0.294, 5e-4)
	near(t, "Munson", z[16], 0.247, 5e-4)
}

func TestCoin(t *testing.T) {
	r := CoinTests(1.0/3, 2.0/3)
	near(t, "value", r[0b1100][0], 7.0/27, 1e-14)
	near(t, "value", r[0b1100][1], 7.0/27, 1e-14)
	for _, n := range []int{10, 100, 1000, 10000, 100000} {
		_, _, low, high := Play(r, n)
		bound := math.Sqrt(math.Ln2 / (2 * float64(n)))
		if low > 7.0/27+1e-12 || high < 7.0/27-1e-12 || high-low > bound {
			t.Errorf("n = %d: [%v, %v], bound %v", n, low, high, bound)
		}
	}
	r = CoinTests(0.5, 0.75)
	prior, share, low, high := Play(r, 100000)
	near(t, "prior", prior[0], 9.0/17, 2e-4)
	near(t, "low", low, 0.33820, 6e-6)
	near(t, "high", high, 0.33831, 6e-6)
	if v := 23.0 / 68; low > v || high < v {
		t.Errorf("[%v, %v] does not contain %v", low, high, v)
	}
	near(t, "share of m = 2", share[0b1100], 0.569, 5e-4)
	near(t, "share of m = 3", share[0b1000], 0.431, 5e-4)
}

func TestBoundedMean(t *testing.T) {
	for _, c := range []struct{ m, end, zero float64 }{
		{0.5, 0.19899, 0.04338}, {1, 0.44960, 0.39429}, {1.05, 0.46141, 0.45431},
		{1.06, 0.46342, 0.46690}, {1.5, 0.44380, 1.21646},
	} {
		m := c.m
		rule := func(x float64) float64 { return m * math.Tanh(m*x) }
		near(t, "risk at m", MeanRisk(m, rule), c.end, 6e-6)
		near(t, "risk at 0", MeanRisk(0, rule), c.zero, 6e-6)
		worst := 0.0
		for i := 0; i <= 200; i++ {
			worst = max(worst, MeanRisk(m*float64(i)/200, rule))
		}
		near(t, "largest risk", worst, max(c.end, c.zero), 6e-6)
	}
	w, r := ThreePoints(1.5)
	rule := PriorMean([]float64{-1.5, 0, 1.5}, []float64{(1 - w) / 2, w, (1 - w) / 2})
	worst := 0.0
	for i := 0; i <= 600; i++ {
		worst = max(worst, MeanRisk(1.5*float64(i)/600, rule))
	}
	near(t, "weight of 0", w, 0.3117, 5e-5)
	near(t, "Bayes risk", r, 0.5562, 5e-5)
	near(t, "largest risk", worst, r, 1e-5)
}
