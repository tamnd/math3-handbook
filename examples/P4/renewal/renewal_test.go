package renewal

import (
	"math"
	"math/rand/v2"
	"testing"
	"time"

	"github.com/tamnd/math3-handbook/examples/P4/data"
)

func rng(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.6f, want %.6f", what, got, want)
	}
}

// lamp is the exact renewal function for the gamma law with the shape 2 and the rate 1.
func lamp(t float64) float64 { return t/2 - 0.25 + math.Exp(-2*t)/4 }

func lampF(t float64) float64 { return 1 - (1+t)*math.Exp(-t) }

func lampDensity(t float64) float64 { return t * math.Exp(-t) }

// The table of Section 7.1 and the text after it.
func TestLamp(t *testing.T) {
	count, age, residual := Means(rng(1), Gamma(2, 1), 87.6, 200000)
	near(t, "mean count", count, 43.56, 0.005)
	near(t, "mean age", age, 1.494, 0.0005)
	near(t, "mean residual life", residual, 1.501, 0.0005)
	near(t, "exact mean count", lamp(87.6), 43.55, 1e-9)
}

// The renewal equation on a grid.
func TestEquation(t *testing.T) {
	worst := func(U []float64, h float64, f func(float64) float64) float64 {
		w := 0.0
		for i, u := range U {
			w = max(w, math.Abs(u-f(float64(i)*h)))
		}
		return w
	}
	U := Equation(func(t float64) float64 { return 1 - math.Exp(-t) }, func(t float64) float64 { return math.Exp(-t) }, 0.0025, 4000)
	near(t, "exponential gaps, largest error", worst(U, 0.0025, func(t float64) float64 { return t }), 0, 4e-5)
	for _, c := range []struct{ h, err, tol float64 }{{0.1, 0.0124, 5e-5}, {0.05, 0.0031, 5e-5}, {0.01, 0.00012, 5e-6}} {
		U := Equation(lampF, lampDensity, c.h, int(math.Round(10/c.h)))
		near(t, "lamp, largest error", worst(U, c.h, lamp), c.err, c.tol)
	}
}

// The compute exercise: gamma lifetimes with the shape 3 and the mean 2.
func TestGammaThree(t *testing.T) {
	const r = 1.5
	F := func(t float64) float64 { x := r * t; return 1 - (1+x+x*x/2)*math.Exp(-x) }
	f := func(t float64) float64 { x := r * t; return r * x * x / 2 * math.Exp(-x) }
	U := Equation(F, f, 0.01, 1000)
	for _, c := range []struct {
		t        int
		grid, mc float64
	}{{1, 0.1956, 0.1951}, {2, 0.6646, 0.6639}, {10, 4.6667, 4.6651}} {
		near(t, "U on the grid", U[100*c.t], c.grid, 5e-5)
		m, _, _ := Means(rng(2), Gamma(3, r), float64(c.t), 1000000)
		near(t, "U by simulation", m, c.mc, 5e-5)
	}
	near(t, "the line at 10", U[1000], 5-1.0/3, 5e-5)
}

// The mean residual life for lifetimes uniform on [0, 2] tends to 2/3.
func TestUniform(t *testing.T) {
	_, age, residual := Means(rng(3), Uniform(2), 50, 200000)
	near(t, "age", age, 2.0/3, 0.005)
	near(t, "residual life", residual, 2.0/3, 0.005)
}

// One path gives the age and the residual life, and the count agrees with the times.
func TestSimulate(t *testing.T) {
	times, age, residual := Simulate(rng(1), Constant(3), 10)
	if len(times) != 3 {
		t.Fatalf("%d renewals, want 3", len(times))
	}
	near(t, "last renewal", times[2], 9, 1e-12)
	near(t, "age", age, 1, 1e-12)
	near(t, "residual life", residual, 2, 1e-12)
}

// The table of Section 7.7, and Little's law to 2 digits.
func TestMG1(t *testing.T) {
	for _, c := range []struct {
		law           Law
		m2, L, lW, pk float64
	}{{Constant(1), 1, 2.404, 2.402, 2.4}, {Gamma(1, 1), 2, 3.963, 3.964, 4}, {HalfGamma, 3, 5.609, 5.609, 5.6}} {
		L, W := MG1(rng(4), 0.8, c.law, 1000000)
		near(t, "L", L, c.L, 0.0005)
		near(t, "lambda W", 0.8*W, c.lW, 0.0005)
		near(t, "L against lambda W", L, 0.8*W, 0.005)
		near(t, "formula", MeanLength(0.8, 1, c.m2), c.pk, 1e-9)
	}
	// The exercise on the wait: exponential services, equal services, and services that are 10 percent shorter.
	wait := func(m, m2 float64) float64 { return MeanLength(0.8, m, m2)/0.8 - m }
	near(t, "exponential", wait(1, 2), 4, 1e-9)
	near(t, "equal", wait(1, 1), 2, 1e-9)
	near(t, "shorter", wait(0.9, 1.62), 2.31, 0.005)
}

func TestDice(t *testing.T) {
	p := []float64{0, 1. / 6, 1. / 6, 1. / 6, 1. / 6, 1. / 6, 1. / 6}
	u := Hits(p, 60)
	near(t, "u1", u[1], 0.1667, 5e-5)
	near(t, "u6", u[6], 0.3602, 5e-5)
	near(t, "u7", u[7], 0.2536, 5e-5)
	near(t, "u20", u[20], 0.2856, 5e-5)
	near(t, "u60", u[60], 2.0/7, 1e-6)
}

func TestAgeCost(t *testing.T) {
	best, at := math.Inf(1), 0.0
	for i := 1; i < 10000; i++ {
		if v := AgeCost(float64(i)/1000, 5); v < best {
			best, at = v, float64(i)/1000
		}
	}
	near(t, "least cost", best, 2.265, 0.0005)
	near(t, "best age", at, 1.305, 0.0005)
	near(t, "no planned replacement", AgeCost(50, 5), 2.5, 1e-9)
}

// The stock of bulbs: the renewals of the lamp are the even arrivals of a Poisson process of rate 1.
func TestStock(t *testing.T) {
	atMost := func(n int) float64 { // the probability that a Poisson variable of mean 87.6 is at most 2n+1
		s := 0.0
		for k := 0; k <= 2*n+1; k++ {
			g, _ := math.Lgamma(float64(k + 1))
			s += math.Exp(float64(k)*math.Log(87.6) - 87.6 - g)
		}
		return s
	}
	near(t, "52", atMost(52), 0.969, 0.0005)
	near(t, "54", atMost(54), 0.988, 0.0005)
	near(t, "55", atMost(55), 0.993, 0.0005)
	normal := func(n float64) float64 { return math.Erfc(-(n+0.5-43.8)/math.Sqrt(2*21.9)) / 2 }
	near(t, "52 by the normal law", normal(52), 0.968, 0.0005)
	if normal(54) >= 0.99 || normal(55) < 0.99 {
		t.Error("the normal law does not ask for 55 bulbs")
	}
}

// The gaps between the strong earthquakes.
func TestEarthquakes(t *testing.T) {
	qs, err := data.Earthquakes("../data")
	if err != nil {
		t.Fatal(err)
	}
	n, sum, square, short := 0.0, 0.0, 0.0, 0
	for k := 1; k < len(qs); k++ {
		x := qs[k].Time.Sub(qs[k-1].Time).Hours() / 24
		n, sum, square = n+1, sum+x, square+x*x
		if x < 1 {
			short++
		}
	}
	mean := sum / n
	near(t, "gaps", n, 456, 0)
	near(t, "mean gap", mean, 23.79, 0.005)
	near(t, "standard deviation", math.Sqrt(square/n-mean*mean), 25.73, 0.005)
	near(t, "gaps below one day", float64(short), 36, 0)
	near(t, "expected below one day", n*(1-math.Exp(-1/mean)), 18.8, 0.05)
	near(t, "mean wait", square/(2*sum), 25.81, 0.005)
}

// The wet days in a winter: the prediction of the chain, the record, and the chance of so large a variance.
func TestWinters(t *testing.T) {
	a, b := 269.0/2148, 0.5
	v := ChainVariance(a, b)
	p1 := a / (a + b)
	near(t, "pi_1", p1, 0.2003, 5e-5)
	near(t, "mean", 90*p1, 18.0, 0.05)
	near(t, "variance per day", v, 0.3522, 5e-5)
	near(t, "standard deviation", math.Sqrt(90*v), 5.63, 0.005)
	near(t, "independent days", math.Sqrt(90*p1*(1-p1)), 3.8, 0.05)
	l := 1 - a - b
	near(t, "exact standard deviation", math.Sqrt(90*v-2*p1*(1-p1)*l*(1-math.Pow(l, 90))/((1-l)*(1-l))), 5.60, 0.005)

	days, err := data.Rain("../data")
	if err != nil {
		t.Fatal(err)
	}
	var wet []float64
	for k, d := range days {
		if k == 0 || d.Date.Sub(days[k-1].Date) > 24*time.Hour {
			wet = append(wet, 0)
		}
		if d.Wet() {
			wet[len(wet)-1]++
		}
	}
	least, most := wet[0], wet[0]
	for _, w := range wet {
		least, most = min(least, w), max(most, w)
	}
	mean, s2 := spread(wet)
	near(t, "winters", float64(len(wet)), 30, 0)
	near(t, "fewest", least, 5, 0)
	near(t, "most", most, 32, 0)
	near(t, "mean of the record", mean, 17.9, 0.05)
	near(t, "standard deviation of the record", math.Sqrt(s2), 7.07, 0.005)
	near(t, "ratio of the variances", s2/(90*v), 1.6, 0.05)

	r, hits := rng(5), 0
	const runs = 20000
	sim := make([]float64, 30)
	for range runs {
		for i := range sim {
			sim[i] = 0
			rain := r.Float64() < p1
			for range 90 {
				if rain {
					sim[i]++
					rain = r.Float64() >= b
				} else {
					rain = r.Float64() < a
				}
			}
		}
		if _, v := spread(sim); v >= s2 {
			hits++
		}
	}
	t.Logf("%d of %d simulated records have a variance as large", hits, runs)
	near(t, "chance of so large a variance", float64(hits)/runs, 0.025, 0.0005)
}

// spread returns the mean and the sample variance.
func spread(x []float64) (mean, variance float64) {
	for _, v := range x {
		mean += v / float64(len(x))
	}
	for _, v := range x {
		variance += (v - mean) * (v - mean) / float64(len(x)-1)
	}
	return mean, variance
}
