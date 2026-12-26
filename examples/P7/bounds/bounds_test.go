package bounds

import (
	"math"
	"math/rand/v2"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	t.Logf("%s = %.8g", name, got)
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", name, got, want, tol)
	}
}

func square(x float64) float64 { return x * x }

// Section 3.1: the chance exp(-3.6) of a second without a particle.
func TestSilentSecond(t *testing.T) {
	const n, rate = 10, 3.6
	goal := math.Exp(-rate)
	mle := func(s int) float64 { return math.Exp(-float64(s) / n) }
	best := func(s int) float64 { return math.Pow(1-1.0/n, float64(s)) }
	near(t, "estimate mle", mle(36), 0.0273, 5e-5)
	near(t, "estimate best", best(36), 0.0225, 5e-5)
	near(t, "mean mle", OverPoisson(n*rate, mle), 0.0325, 5e-5)
	near(t, "mean best", OverPoisson(n*rate, best), goal, 1e-12)
	near(t, "mse mle", OverPoisson(n*rate, func(s int) float64 { return square(mle(s) - goal) }), 4.35e-4, 5e-7)
	v := OverPoisson(n*rate, func(s int) float64 { return square(best(s) - goal) })
	near(t, "variance best", v, 3.24e-4, 5e-7)
	near(t, "variance formula", goal*goal*(math.Exp(rate/n)-1), v, 1e-12)
	near(t, "variance share", goal*(1-goal)/n, 26.6e-4, 5e-6)
	near(t, "chance of no silent second", math.Pow(1-goal, n), 0.758, 5e-4)
	near(t, "bound", rate*goal*goal/n, 2.69e-4, 5e-7)
	hcr, at := DifferenceBound(func(h float64) float64 { return goal * (math.Exp(h) - 1) },
		func(h float64) float64 { return math.Exp(n*h*h/rate) - 1 }, 3)
	near(t, "hcr down", hcr, v, 1e-12)
	near(t, "hcr down at", at, 0.36, 1e-5)
	x := []float64{4, 2, 5, 3, 6, 1, 4, 3, 5, 3}
	near(t, "sum", 10*Mean(x), 36, 1e-12)
	f := func(x []float64) float64 { return math.Exp(-Mean(x)) }
	near(t, "jackknife", Jackknife(x, f), 0.0242, 5e-5)
	mean := func(n float64) float64 { return math.Exp(n * rate * (math.Exp(-1/n) - 1)) }
	near(t, "bias mle", mean(10)-goal, 0.00520, 5e-6)
	near(t, "bias jackknife", 10*mean(10)-9*mean(9)-goal, -0.00031, 5e-6)
	vt := VanTrees(func(l float64) float64 { return -math.Exp(-l) }, func(l float64) float64 { return n / l }, rate, 1)
	near(t, "van trees", vt, 0.67e-4, 5e-7)
}

func TestProportion(t *testing.T) {
	heads := []float64{1, 1, 1, 1, 1, 1, 1, 0, 0, 0}
	differ := func(v []float64) float64 { return square(v[0]-v[1]) / 2 }
	near(t, "p(1-p)", UStatistic(heads, 2, differ), 0.2333, 5e-5)
}

// The share of the information that the test of a group of ten items keeps.
func TestGroups(t *testing.T) {
	for _, c := range []struct{ p, share float64 }{{0.01, 0.955}, {0.2, 0.301}} {
		q := 1 - c.p
		all := 10 / (c.p * q)
		some := 100 * math.Pow(q, 8) / (1 - math.Pow(q, 10))
		near(t, "share", some/all, c.share, 5e-4)
	}
}

func TestTanks(t *testing.T) {
	const n = 4
	for _, size := range []int{4, 10, 73, 74} {
		mean, second := 0.0, 0.0
		for m := n; m <= size; m++ {
			w := binomial(m-1, n-1) / binomial(size, n)
			e := float64(m)*(1+1.0/n) - 1
			mean += w * e
			second += w * square(e-float64(size))
		}
		near(t, "mean of the estimate", mean, float64(size), 1e-9)
		near(t, "variance", second, float64((size-n)*(size+1))/(n*(n+2)), 1e-9)
	}
	near(t, "estimate", 60*(1+1.0/n)-1, 74, 0)
	near(t, "sd", math.Sqrt(70*75.0/24), 14.8, 0.05)
}

func TestGamma(t *testing.T) {
	near(t, "v(1)", Trigamma(1), math.Pi*math.Pi/6, 1e-12)
	for _, c := range []struct{ a, all, left, factor float64 }{
		{1, 1.6449, 0.6449, 2.55}, {2, 0.6449, 0.1449, 4.45}, {5, 0.2213, 0.0213, 10.4},
	} {
		v := Trigamma(c.a)
		near(t, "v", v, c.all, 5e-5)
		near(t, "v - 1/a", v-1/c.a, c.left, 5e-5)
		near(t, "factor", v/(v-1/c.a), c.factor, 0.05)
	}
	logp := func(p []float64, x float64) float64 {
		g, _ := math.Lgamma(p[0])
		return (p[0]-1)*math.Log(x) - x/p[1] - g - p[0]*math.Log(p[1])
	}
	near(t, "length of the score", math.Sqrt(Trigamma(2)), 0.803, 5e-4)
	near(t, "length of the efficient score", math.Sqrt(Trigamma(2)-0.5), 0.381, 5e-4)
	r := rand.New(rand.NewPCG(3, 7))
	draw := func() float64 { return -math.Log((1 - r.Float64()) * (1 - r.Float64())) }
	mean, info, worst := Information(logp, []float64{2, 1}, draw, 200000, 1e-4)
	t.Log(mean, info)
	near(t, "worst", worst, 0.21, 0.005)
	near(t, "I11", info[0][0], 0.6449, 5e-5)
	near(t, "I12", info[0][1], 0.9996, 5e-5)
	near(t, "I22", info[1][1], 1.9984, 5e-5)
	uniform := func(p []float64, x float64) float64 { return -math.Log(p[0]) }
	mean, _, worst = Information(uniform, []float64{1}, r.Float64, 1000, 1e-4)
	near(t, "mean score of a uniform law", mean[0], -1, 1e-6)
	if !(worst > 4) {
		t.Errorf("a failed condition is not reported: %v", worst)
	}
}

func TestUniform(t *testing.T) {
	gain := func(u float64) float64 { return u }
	b, at := DifferenceBound(gain, func(u float64) float64 { return math.Pow(1-u, -10) - 1 }, 1)
	near(t, "bound for n = 10", b, 0.005586, 5e-7)
	near(t, "best distance", at, 0.131, 5e-4)
	near(t, "variance", 1.0/120, 0.00833, 5e-6)
	last := 0.0
	for _, n := range []float64{1, 2, 5, 100, 1000, 10000} {
		b, _ = DifferenceBound(gain, func(u float64) float64 { return math.Pow(1-u, -n) - 1 }, min(1, 10/n))
		if n == 1 {
			near(t, "n = 1", b, 0.25, 1e-9)
		}
		if b *= n * n; b <= last || b >= 0.64762 {
			t.Errorf("n^2 times the bound is %v for n = %v", b, n)
		}
		last = b
	}
	c, x := DifferenceBound(gain, math.Expm1, 5)
	near(t, "limit", c, 0.6476, 5e-5)
	near(t, "limit at", x, 1.5936, 5e-5)
}

func TestVanTrees(t *testing.T) {
	one := func(float64) float64 { return 1 }
	for _, c := range []struct{ m, bound float64 }{{1, 0.092}, {3, 0.477}, {5, 0.717}, {10, 0.910}} {
		near(t, "van Trees", VanTrees(one, one, 0, c.m), c.bound, 5e-4)
		near(t, "closed form", VanTrees(one, one, 0, c.m), c.m*c.m/(c.m*c.m+math.Pi*math.Pi), 1e-9)
	}
	ten := func(float64) float64 { return 10 }
	near(t, "ten values", VanTrees(one, ten, 0, 1), 0.0503, 5e-5)
}

func TestUStatistics(t *testing.T) {
	x := []float64{2, 3, 5, 8, 12}
	gini := func(v []float64) float64 { return math.Abs(v[0] - v[1]) }
	near(t, "Gini", UStatistic(x, 2, gini), 5, 1e-12)
	half := func(v []float64) float64 { return square(v[0]-v[1]) / 2 }
	near(t, "variance", UStatistic(x, 2, half), 16.5, 1e-12)
	positive := func(v []float64) float64 {
		if v[0]+v[1] > 0 {
			return 1
		}
		return 0
	}
	near(t, "pairs with a positive sum", 3*UStatistic([]float64{-1, 2, 4}, 2, positive), 3, 1e-12)
	for _, n := range []int{2, 3, 5, 10, 100} {
		m := float64(n)
		near(t, "uniform Gini", UVariance(n, []float64{0, 1.0 / 180, 1.0 / 18}), (m+3)/(45*m*(m-1)), 1e-12)
		near(t, "signs", UVariance(n, []float64{0, 0, 1}), 2/(m*(m-1)), 1e-12)
		near(t, "wilcoxon", UVariance(n, []float64{0, 1.0 / 12, 1.0 / 4}), (2*m-1)/(6*m*(m-1)), 1e-12)
	}
}

// The yields of dyestuff of six batches, from the R package lme4.
var dyestuff = [][]float64{
	{1545, 1440, 1440, 1520, 1580}, {1540, 1555, 1490, 1560, 1495},
	{1595, 1550, 1605, 1510, 1560}, {1445, 1440, 1595, 1465, 1545},
	{1595, 1630, 1515, 1635, 1625}, {1520, 1455, 1450, 1480, 1445},
}

func TestDyestuff(t *testing.T) {
	b, w := MeanSquares(dyestuff)
	near(t, "between", b, 11271.5, 1e-9)
	near(t, "within", w, 2451.25, 1e-9)
	near(t, "batch variance", (b-w)/5, 1764.05, 1e-9)
	near(t, "F", b/w, 4.60, 0.005)
	near(t, "sd batch", math.Sqrt((b-w)/5), 42.0, 0.05)
	near(t, "sd within", math.Sqrt(w), 49.5, 0.05)
	near(t, "sd of the mean", math.Sqrt(b/30), 19.4, 0.05)
	near(t, "sd without batches", math.Sqrt(w/30), 9.0, 0.05)
}

func TestNegativeChance(t *testing.T) {
	for _, c := range []struct{ ratio, six, fifteen float64 }{
		{0, 0.561, 0.502}, {0.1, 0.348, 0.369}, {0.2, 0.227, 0.267},
		{0.5, 0.084, 0.102}, {1, 0.028, 0.023}, {2, 0.007, 0.002},
	} {
		near(t, "6 batches of 5", NegativeChance(6, 5, c.ratio), c.six, 5e-4)
		near(t, "15 batches of 2", NegativeChance(15, 2, c.ratio), c.fifteen, 5e-4)
	}
	if NegativeChance(6, 5, 0.70) < 0.05 || NegativeChance(6, 5, 0.71) > 0.05 {
		t.Error("the chance for 6 batches does not cross 0.05 between 0.70 and 0.71")
	}
	if NegativeChance(15, 2, 0.73) < 0.05 || NegativeChance(15, 2, 0.74) > 0.05 {
		t.Error("the chance for 15 batches does not cross 0.05 between 0.73 and 0.74")
	}
}

func TestInformationLaw(t *testing.T) {
	// Logistic location: 1/3.
	near(t, "logistic", integral(-40, 40, func(x float64) float64 {
		f := math.Exp(-math.Abs(x)) / square(1+math.Exp(-math.Abs(x)))
		return f * square(math.Tanh(x/2))
	}), 1.0/3, 1e-9)
}
