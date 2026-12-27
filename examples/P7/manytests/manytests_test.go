package manytests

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

// The fifteen p-values of Benjamini and Hochberg (1995), Section 3.2.
var trial = []float64{0.0001, 0.0004, 0.0019, 0.0095, 0.0201, 0.0278, 0.0298, 0.0344,
	0.0459, 0.3240, 0.4262, 0.5719, 0.6528, 0.7590, 1.0000}

type rule = func([]float64) []bool

// five are the rules of the table in Section 9.10.
func five(q float64) []rule {
	return []rule{
		func(p []float64) []bool { return Bonferroni(p, q) },
		func(p []float64) []bool { return Hochberg(p, q) },
		func(p []float64) []bool { return BH(p, q) },
		func(p []float64) []bool { return BY(p, q) },
		func(p []float64) []bool { return Storey(p, q, 0.5) },
	}
}

func TestFifteen(t *testing.T) {
	for j, want := range []int{3, 3, 4, 3, 8} {
		if got := Count(five(0.05)[j](trial)); got != want {
			t.Errorf("rule %d keeps %d results, want %d", j, got, want)
		}
	}
	if got := Count(Holm(trial, 0.05)); got != 3 {
		t.Errorf("Holm keeps %d results, want 3", got)
	}
	near(t, "sum for 15", Harmonic(15), 3.3182, 5e-5)
	near(t, "worst chance for 15", 0.05*Harmonic(15), 0.166, 5e-4)
	near(t, "level of BY", 0.05/Harmonic(15), 0.01507, 5e-6)
	near(t, "sum for 10000", Harmonic(10000), 9.788, 5e-4)
	near(t, "share", Share(trial, 0.5), 0.6667, 5e-5)
	near(t, "one of twenty", 1-math.Pow(0.95, 20), 0.6415, 5e-5)
	near(t, "criticism", Criticism(trial), 25.78, 5e-3)
	near(t, "level of the intervals", 1-8*0.05/15, 0.9733, 5e-5)
}

func TestAdjusted(t *testing.T) {
	m := 15.0
	linear := func(c float64) func(int) float64 {
		return func(k int) float64 { return c * m / float64(k) }
	}
	table := []struct {
		name string
		adj  []float64
		want []float64
	}{
		{"Holm", AdjustedHolm(trial), []float64{0.0015, 0.0056, 0.0247, 0.1140, 0.2211, 0.2780, 0.2780, 0.2780, 0.3213}},
		{"Hochberg", Adjusted(trial, func(k int) float64 { return m - float64(k) + 1 }),
			[]float64{0.0015, 0.0056, 0.0247, 0.1140, 0.2211, 0.2682, 0.2682, 0.2752, 0.3213}},
		{"BH", Adjusted(trial, linear(1)), []float64{0.0015, 0.0030, 0.0095, 0.0356, 0.0603, 0.0639, 0.0639, 0.0645, 0.0765}},
		{"BY", Adjusted(trial, linear(Harmonic(15))), []float64{0.0050, 0.0100, 0.0315, 0.1182, 0.2001, 0.2119, 0.2119, 0.2140, 0.2538}},
		{"Storey", Adjusted(trial, linear(Share(trial, 0.5))), []float64{0.0010, 0.0020, 0.0063, 0.0238, 0.0402, 0.0426, 0.0426, 0.0430, 0.0510}},
	}
	for _, row := range table {
		for i, want := range row.want {
			near(t, row.name, row.adj[i], want, 5.0001e-5)
		}
	}
}

// The adjusted p-value of a rule is at most q exactly if the rule rejects.
func TestAdjustedAgrees(t *testing.T) {
	for _, q := range []float64{0.01, 0.05, 0.11, 0.25, 0.3} {
		holm, hoch, bh := Holm(trial, q), Hochberg(trial, q), BH(trial, q)
		a := AdjustedHolm(trial)
		b := Adjusted(trial, func(k int) float64 { return float64(16 - k) })
		c := Adjusted(trial, func(k int) float64 { return 15 / float64(k) })
		for i := range trial {
			if holm[i] != (a[i] <= q) || hoch[i] != (b[i] <= q) || bh[i] != (c[i] <= q) {
				t.Errorf("level %v, place %d: a rule and its adjusted p-value differ", q, i)
			}
		}
	}
}

func TestTenThousand(t *testing.T) {
	power := Tail(Cut(0.05) - 3)
	near(t, "true results", 500*power, 456, 0.5)
	near(t, "all results", 475+500*power, 931, 0.5)
	near(t, "false share", 475/(475+500*power), 0.51, 5e-3)
	cut := Cut(0.05 / 10000)
	near(t, "cut of Bonferroni", cut, 4.417, 5e-4)
	near(t, "effects of Bonferroni", 500*Tail(cut-3), 39, 0.5)
}

func TestSimes(t *testing.T) {
	for _, m := range []int{2, 5, 15} {
		c := make([]float64, m)
		for i := range c {
			c[i] = 0.05 * float64(i+1) / float64(m)
		}
		near(t, "chance of Simes", 1-NoResult(c), 0.05, 1e-12)
	}
	c := make([]float64, 10) // ten p-values 0 and ten uniform ones
	for j := range c {
		c[j] = 0.05 * float64(11+j) / 20
	}
	near(t, "rate in the subset", 1-NoResult(c), 0.244, 5e-4)
}

func TestTwoGroups(t *testing.T) {
	g := TwoGroups{0.95, 3}
	z := Root(func(z float64) float64 { return g.TailRate(z) - 0.1 }, 0, 6)
	near(t, "cut for the tail rate 0.1", z, 2.683, 5e-4)
	near(t, "local rate there", g.LocalRate(z), 0.354, 5e-4)
	near(t, "power there", Tail(z-3), 0.625, 5e-4)
	z = Root(func(z float64) float64 { return g.LocalRate(z) - 0.2 }, 0, 6)
	near(t, "cut for the local rate 0.2", z, 2.944, 5e-4)
	near(t, "tail rate there", g.TailRate(z), 0.056, 5e-4)
	near(t, "local rate at 3", g.LocalRate(3), 0.174, 5e-4)
	near(t, "tail rate at 3", g.TailRate(3), 0.049, 5e-4)
	window := func(mu float64) float64 { return Tail(2.9-mu) - Tail(3.1-mu) }
	near(t, "true in the window", 10000*window(0), 8.98, 5e-3)
	near(t, "all in the window", 9500*window(0)+500*window(3), 48.4, 0.05)
	near(t, "estimate of the local rate", 10000*window(0)/48, 0.187, 5e-4)
}

func TestSparse(t *testing.T) {
	want := map[float64][3]float64{0.5: {0.171, 0.130, 0.102}, 1: {0.431, 0.480, 0.500}, 1.5: {0.684, 0.811, 0.874}}
	for r, row := range want {
		for j, m := range []int{100, 10000, 1000000} {
			near(t, "power of the test on the largest value", MaxPower(m, r, 0.05), row[j], 5e-4)
		}
	}
	near(t, "boundary at 0.6", Boundary(0.6), 0.1, 1e-12)
	near(t, "boundary at 0.9", Boundary(0.9), 0.468, 5e-4)
}

func TestCoverageAfterChoice(t *testing.T) {
	for theta, want := range map[float64]float64{0: 0, 0.5: 0.596, 1: 0.844, 2: 0.951, 3: 0.971, 4: 0.970} {
		near(t, "coverage after the choice", CoverageAfterChoice(theta, Cut(0.025), Cut(0.025)), want, 5e-4)
	}
}

func TestSimulate(t *testing.T) {
	want := map[float64][5]Rates{
		0:   {{0.041, 0.005, 0, 0.387}, {0.044, 0.006, 0, 0.396}, {0.452, 0.039, 0, 0.716}, {0.077, 0.008, 0, 0.455}, {0.536, 0.049, 0, 0.748}},
		0.5: {{0.023, 0.002, 0, 0.386}, {0.027, 0.002, 0, 0.395}, {0.209, 0.034, 0, 0.677}, {0.061, 0.007, 0, 0.443}, {0.314, 0.121, 0, 0.677}},
	}
	for rho, rows := range want {
		for j, got := range (Model{100, 80, 3, rho}).Simulate(five(0.05), 10000, 1) {
			near(t, "FWER", got.FWER, rows[j].FWER, 5.0001e-4)
			near(t, "FDR", got.FDR, rows[j].FDR, 5.0001e-4)
			near(t, "power", got.Power, rows[j].Power, 5.0001e-4)
			if got.SE > 0.0025 {
				t.Errorf("standard error %v", got.SE)
			}
		}
	}
}

// The model of Dobriban (2026) with the level 0.01.
func TestFactor(t *testing.T) {
	g := []Group{{0.96, 0, 0.3, true}, {0.01, 2.4, -0.3, false}, {0.03, 4.4, -0.72, false}}
	near(t, "limit of the rate", LimitRate(g, 0.01, 20), 0.0116, 5e-5)
	near(t, "the same with half the steps", LimitRate(g, 0.01, 10), 0.0116, 5e-5)
	mean, se := SimulateFactor(g, []int{960, 10, 30}, 0.01, 20000, 1)
	near(t, "rate for 1000 tests", mean, 0.0100, 5e-5)
	near(t, "standard error", se, 0.0003, 5e-5)
}

// between returns P(a < X1, X2 <= b) for standard normal variables with the
// correlation r, by the midpoint rule.
func between(a, b, r float64) float64 {
	const n = 4000
	h, d, sum := (b-a)/n, math.Sqrt(1-r*r), 0.0
	for i := 0; i < n; i++ {
		x := a + (float64(i)+0.5)*h
		sum += h * math.Exp(-x*x/2) / math.Sqrt(2*math.Pi) * (Tail((a-r*x)/d) - Tail((b-r*x)/d))
	}
	return sum
}

func TestSolutions(t *testing.T) {
	near(t, "tests for one half", math.Log(0.5)/math.Log(0.95), 13.51, 5e-3)
	near(t, "tests for 0.9", math.Log(0.1)/math.Log(0.95), 44.89, 5e-3)
	near(t, "level of one of 100 tests", 1-math.Pow(0.95, 0.01), 0.000513, 5e-7)
	six := []float64{0.002, 0.011, 0.012, 0.021, 0.030, 0.6}
	for j, want := range []int{1, 3, 5, 1} {
		if got := Count(five(0.05)[j](six)); got != want {
			t.Errorf("six p-values, rule %d: %d results, want %d", j, got, want)
		}
	}
	if got := Count(Holm(six, 0.05)); got != 1 {
		t.Errorf("six p-values, Holm: %d results, want 1", got)
	}
	a := math.Sqrt(2 * math.Log(1e6))
	near(t, "size of the effect", a, 5.257, 5e-4)
	near(t, "variables above it", 1e6*Tail(a), 0.073, 5e-4)
	near(t, "the largest, usual interval", math.Pow(0.975, 20)-math.Pow(0.025, 20), 0.603, 5e-4)
	near(t, "half width for one of twenty", Cut(0.00125), 3.023, 5e-4)
	near(t, "the largest, wide interval", math.Pow(0.99875, 20), 0.975, 5e-4)
	near(t, "both far", between(Cut(0.025), 9, -0.5), 0.0000046, 5e-8)
	near(t, "both between", between(Cut(0.05), Cut(0.025), -0.5), 0.0000302, 5e-8)
	z := Root(func(z float64) float64 { return TwoGroups{0.95, 3}.TailRate(z) - 0.0475 }, 0, 6)
	near(t, "cut of the best rule", z, 3.011, 5e-4)
	near(t, "its share t*", Tail(z), 0.0013, 5e-5)
	near(t, "its true results", 9500*Tail(z), 12.4, 0.05)
	near(t, "all its results", 9500*Tail(z)+500*Tail(z-3), 260, 0.5)
	near(t, "power of the sum of squares", Tail(Cut(0.05)-3/math.Sqrt2), 0.683, 5e-4)
}
