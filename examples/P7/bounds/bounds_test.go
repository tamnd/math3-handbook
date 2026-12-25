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
	near(t, "mean mle", OverPoisson(n*rate, mle), 0, 1)
	near(t, "mean best", OverPoisson(n*rate, best), goal, 1e-12)
	near(t, "mse mle", OverPoisson(n*rate, func(s int) float64 { return square(mle(s) - goal) }), 4.35e-4, 5e-7)
	v := OverPoisson(n*rate, func(s int) float64 { return square(best(s) - goal) })
	near(t, "variance best", v, 3.24e-4, 5e-7)
	near(t, "variance formula", goal*goal*(math.Exp(rate/n)-1), v, 1e-12)
	near(t, "variance share", goal*(1-goal)/n, 0, 1)
	near(t, "bound", rate*goal*goal/n, 2.69e-4, 5e-7)
	hcr, at := DifferenceBound(func(h float64) float64 { return goal * (math.Exp(h) - 1) },
		func(h float64) float64 { return math.Exp(n*h*h/rate) - 1 }, 3)
	near(t, "hcr down", hcr, 0, 1)
	near(t, "hcr down at", at, 0, 1)
	x := []float64{4, 2, 5, 3, 6, 1, 4, 3, 5, 3}
	near(t, "sum", 10*Mean(x), 36, 1e-12)
	f := func(x []float64) float64 { return math.Exp(-Mean(x)) }
	near(t, "jackknife", Jackknife(x, f), 0, 1)
	mean := func(n float64) float64 { return math.Exp(n * rate * (math.Exp(-1/n) - 1)) }
	near(t, "bias mle", mean(10)-goal, 0, 1)
	near(t, "bias jackknife", 10*mean(10)-9*mean(9)-goal, 0, 1)
	vt := VanTrees(func(l float64) float64 { return -math.Exp(-l) }, func(l float64) float64 { return n / l }, rate, 1)
	near(t, "van trees", vt, 0, 1)
	mm := func(g func(l float64) float64) float64 {
		return integral(rate-1, rate+1, func(l float64) float64 { return square(math.Cos(math.Pi*(l-rate)/2)) * g(l) })
	}
	near(t, "mean variance of best", mm(func(l float64) float64 { return math.Exp(-2*l) * (math.Exp(l/n) - 1) }), 0, 1)
	near(t, "mean cr", mm(func(l float64) float64 { return math.Exp(-2*l) * l / n }), 0, 1)
}

func TestProportion(t *testing.T) {
	near(t, "p(1-p)", 7.0*3/(10*9), 0.2333, 5e-5)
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
	for _, c := range []struct{ a, factor float64 }{{1, 2.55}, {2, 4.45}, {5, 10.4}} {
		v := Trigamma(c.a)
		near(t, "v", v, 0, 2)
		near(t, "eff", v-1/c.a, 0, 2)
		near(t, "factor", v/(v-1/c.a), c.factor, 0.05)
	}
	logp := func(p []float64, x float64) float64 {
		g, _ := math.Lgamma(p[0])
		return (p[0]-1)*math.Log(x) - x/p[1] - g - p[0]*math.Log(p[1])
	}
	r := rand.New(rand.NewPCG(3, 7))
	draw := func() float64 { return -math.Log((1 - r.Float64()) * (1 - r.Float64())) }
	mean, info, worst := Information(logp, []float64{2, 1}, draw, 200000, 1e-4)
	t.Log(mean, info, worst)
	near(t, "I11", info[0][0], Trigamma(2), 0.01)
	near(t, "I12", info[0][1], 1, 0.02)
	near(t, "I22", info[1][1], 2, 0.03)
	uniform := func(p []float64, x float64) float64 { return -math.Log(p[0]) }
	mean, info, worst = Information(uniform, []float64{1}, r.Float64, 1000, 1e-4)
	t.Log(mean, info, worst)
}

func TestUniform(t *testing.T) {
	gain := func(u float64) float64 { return u }
	b, at := DifferenceBound(gain, func(u float64) float64 { return math.Pow(1-u, -10) - 1 }, 1)
	near(t, "bound for n = 10", b, 0.005586, 5e-7)
	near(t, "best distance", at, 0.131, 5e-4)
	near(t, "variance", 1.0/120, 0.00833, 5e-6)
	for _, n := range []float64{1, 2, 5, 100, 1000, 10000} {
		b, at = DifferenceBound(gain, func(u float64) float64 { return math.Pow(1-u, -n) - 1 }, min(1, 10/n))
		near(t, "n^2 bound", n*n*b, 0, 1)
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
	for _, r := range dyestuff {
		t.Log(Mean(r))
	}
	for _, c := range []float64{0, 0.05, 0.1, 0.2, 0.3, 0.5, 1, 2} {
		near(t, "chance", NegativeChance(6, 5, c), 0.3, 0.4)
	}
}

func TestInformationLaw(t *testing.T) {
	// Logistic location: 1/3.
	near(t, "logistic", integral(-40, 40, func(x float64) float64 {
		f := math.Exp(-math.Abs(x)) / square(1+math.Exp(-math.Abs(x)))
		return f * square(math.Tanh(x/2))
	}), 1.0/3, 1e-9)
}
