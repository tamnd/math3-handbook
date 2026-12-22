package gaussproc

import (
	"math"
	"math/rand/v2"
	"os"
	"testing"

	"github.com/tamnd/math3-handbook/examples/P4/data"
)

func newRNG(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.8f, want %.8f within %g", what, got, want, tol)
	}
}

func load(t *testing.T) (all []data.Month, train, test Record) {
	t.Helper()
	all, err := data.CO2("../data")
	if err != nil {
		t.Fatal(err)
	}
	train, test = Split(all, 2015)
	return all, train, test
}

// TestRecord checks the numbers of Section 9.1 against the file.
func TestRecord(t *testing.T) {
	all, train, test := load(t)
	near(t, "months", float64(len(all)), 814, 0)
	near(t, "first value", all[0].Average, 315.71, 0)
	near(t, "December 2025", all[813].Average, 427.49, 0)
	near(t, "months to 2015", float64(len(train.Time)), 694, 0)
	near(t, "months after 2015", float64(len(test.Time)), 120, 0)
	m, _ := Center(train.Value)
	near(t, "mean to 2015", m, 351.23, 5e-3)
	hi := all[0]
	for _, x := range all {
		if x.Average > hi.Average {
			hi = x
		}
	}
	if hi.Year != 2025 || hi.Month != 5 || hi.Average != 430.51 {
		t.Errorf("highest month %+v", hi)
	}
	near(t, "September 2025", all[810].Average, 424.37, 0)
}

// TestSample compares covariances of 20000 samples with the covariance function, for a singular and a regular case.
func TestSample(t *testing.T) {
	times := []float64{0, 0.25, 0.5, 1}
	for name, k := range map[string]Cov{"Brownian": Brownian, "bridge": Bridge, "OU": OU(1, 1), "fractional": Fractional(0.8),
		"cosine": func(s, t float64) float64 { return math.Cos(s - t) }} {
		rng := newRNG(1)
		var c [4][4]float64
		const n = 20000
		for range n {
			x, err := Sample(times, k, rng)
			if err != nil {
				t.Fatal(name, err)
			}
			for i := range x {
				for j := range x {
					c[i][j] += x[i] * x[j] / n
				}
			}
		}
		for i := range times {
			for j := range times {
				near(t, name, c[i][j], k(times[i], times[j]), 0.04)
			}
		}
	}
	if _, err := Factor([][]float64{{1, 2}, {2, 1}}, 1e-10); err == nil {
		t.Error("the matrix (1 2; 2 1) must be refused")
	}
	K := [][]float64{{1, 1}, {1, 1}}
	L, err := Factor(K, 1e-10)
	if err != nil || L[1][0] != 1 || L[1][1] != 0 {
		t.Errorf("factor of the matrix of ones: %v, %v", L, err)
	}
}

// obsT and obsY hold the five invented observations of fig:gpr-posterior.
var obsT, obsY = []float64{0.5, 1.2, 2.5, 3.2, 4}, []float64{0.6, 1.1, 0.2, -0.7, -0.5}

func TestPosterior(t *testing.T) {
	p, err := Condition([]float64{0}, []float64{1}, SquaredExp(1, 1), 0)
	if err != nil {
		t.Fatal(err)
	}
	m, v := p.At(0)
	near(t, "mean at the noiseless point", m, 1, 1e-15)
	near(t, "variance at the noiseless point", v, 0, 1e-15)

	// The midpoint of two exact values of the process with the covariance exp(-|s - t|).
	p, _ = Condition([]float64{0, 1}, []float64{1, 0}, OU(1, 1), 0)
	m, v = p.At(0.5)
	near(t, "weight", m, 0.4434, 5e-5)
	near(t, "variance", v, math.Tanh(0.5), 1e-12)
	near(t, "variance", v, 0.4621, 5e-5)
	if _, err := Condition([]float64{0, 1}, []float64{0, 1}, Brownian, 0); err == nil {
		t.Error("the value at time 0 of a Brownian motion is constant, so the matrix is singular")
	}

	// Figure fig:gpr-posterior.
	p, _ = Condition(obsT, obsY, SquaredExp(1, 1), 0.01)
	for _, c := range [][3]float64{{1.2, 1.09, 0.10}, {1.85, 1.00, 0.17}, {2.5, 0.18, 0.10}, {6, 0.08, 0.98}} {
		m, v := p.At(c[0])
		near(t, "posterior mean", m, c[1], 5e-3)
		near(t, "posterior standard deviation", math.Sqrt(v), c[2], 5e-3)
	}
	for _, c := range [][2]float64{{1, -4.23}, {0.1, -5.78}, {10, -34.54}} {
		l, err := LogLikelihood(obsT, obsY, SquaredExp(1, c[0]), 0.01)
		if err != nil {
			t.Fatal(err)
		}
		near(t, "log likelihood", l, c[1], 5e-3)
	}
}

// TestEigenvalues checks 1/((k - 1/2)^2 pi^2) for min(s, t) and 1/(k^2 pi^2) for the bridge.
func TestEigenvalues(t *testing.T) {
	w := Eigenvalues(Brownian, 400, 5, newRNG(2))
	b := Eigenvalues(Bridge, 400, 5, newRNG(2))
	for i := range w {
		k := float64(i + 1)
		near(t, "ratio for min(s, t)", w[i]*(k-0.5)*(k-0.5)*math.Pi*math.Pi, 1, 5e-4)
		near(t, "ratio for the bridge", b[i]*k*k*math.Pi*math.Pi, 1, 5e-4)
	}
	near(t, "first eigenvalue", 4/(math.Pi*math.Pi), 0.4053, 5e-5)
	sum := func(n int) (s float64) {
		for k := 1; k <= n; k++ {
			x := (float64(k) - 0.5) * math.Pi
			s += 2 / (x * x)
		}
		return s
	}
	near(t, "share of one term", sum(1), 0.811, 5e-4)
	near(t, "share of four terms", sum(4), 0.950, 5e-4)
	near(t, "share of 50 terms", sum(50), 0.996, 5e-4)
}

// TestSmallNumbers checks single numbers of Sections 9.4 and 9.5.
func TestSmallNumbers(t *testing.T) {
	g := func(h, n float64) float64 {
		return (math.Pow(n+1, 2*h) - 2*math.Pow(n, 2*h) + math.Pow(math.Abs(n-1), 2*h)) / 2
	}
	near(t, "H = 0.8", g(0.8, 1), 0.516, 5e-4)
	near(t, "H = 0.3", g(0.3, 1), -0.242, 5e-4)
	near(t, "H = 0.5", g(0.5, 1), 0, 1e-15)
	near(t, "e^-3", math.Exp(-3), 0.0498, 5e-5)
	near(t, "bridge correlation", Bridge(0.25, 0.75)/Bridge(0.25, 0.25), 1.0/3, 1e-15)
	near(t, "P(|bridge(1/2)| > 1)", math.Erfc(2/math.Sqrt2), 0.0455, 5e-5)
}

// TestMaunaLoa checks the likelihoods and the held-out errors of the two rows of the table in Section 9.7.
func TestMaunaLoa(t *testing.T) {
	_, train, test := load(t)
	_, y := Center(train.Value)
	var cut Record // without the two months that the file marks as filled in, December 1975 and April 1984
	for i, u := range train.Time {
		if math.Abs(u-(1975+11.5/12)) > 0.01 && math.Abs(u-(1984+3.5/12)) > 0.01 {
			cut.Time = append(cut.Time, u)
			cut.Value = append(cut.Value, train.Value[i])
		}
	}
	near(t, "months without the two", float64(len(cut.Time)), 692, 0)
	for _, c := range []struct {
		p                        []float64
		l, mean, abs             float64
		inside                   int
		lastErr, lastHalf        float64
		nextMean, nextAbs, half0 float64
		nextInside               int
	}{
		{Long, -162.09, 2.30, 2.30, 50, 3.98, 3.01, 0.07, 0.29, 0.58, 107},
		{Short, -162.27, 0.98, 1.00, 117, 1.86, 5.72, 0.02, 0.28, 0.58, 109},
	} {
		a := GridLikelihood(y)(c.p)
		b, err := LogLikelihood(train.Time, y, MaunaLoa(c.p), c.p[10]*c.p[10])
		if err != nil {
			t.Fatal(err)
		}
		near(t, "two ways to the likelihood", a, b, 1e-4)
		near(t, "log likelihood", a, c.l, 5e-3)
		s, err := Predict(train, test, c.p)
		if err != nil {
			t.Fatal(err)
		}
		mean, abs, inside := s.Summary()
		near(t, "mean error", mean, c.mean, 5e-3)
		near(t, "mean absolute error", abs, c.abs, 5e-3)
		near(t, "months in the band", float64(inside), float64(c.inside), 0)
		near(t, "last error", s.Err[119], c.lastErr, 5e-3)
		near(t, "last half width", s.Half[119], c.lastHalf, 5e-3)
		next := PredictNext(train, test, c.p)
		mean, abs, inside = next.Summary()
		near(t, "mean error, one month ahead", mean, c.nextMean, 5e-3)
		near(t, "mean absolute error, one month ahead", abs, c.nextAbs, 5e-3)
		near(t, "months in the band, one month ahead", float64(inside), float64(c.nextInside), 0)
		near(t, "half width, one month ahead", next.Half[0], c.half0, 5e-3)
		near(t, "the first prediction both ways", next.Err[0], s.Err[0], 1e-5)
		without, err := Predict(cut, test, c.p)
		if err != nil {
			t.Fatal(err)
		}
		for i := range s.Err {
			near(t, "prediction without the two months", without.Err[i], s.Err[i], 0.004)
		}
	}
	q := Score{Err: Quadratic(train, test), Half: make([]float64, 120)}
	mean, abs, _ := q.Summary()
	near(t, "mean error of the parabola", mean, 2.03, 5e-3)
	near(t, "mean absolute error of the parabola", abs, 2.03, 5e-3)
}

// TestMaunaLoaFit repeats the search. The full run with 30 starts takes some minutes: set GPR_FIT=1.
func TestMaunaLoaFit(t *testing.T) {
	_, train, _ := load(t)
	_, y := Center(train.Value)
	p, v := FitMaunaLoa(y, false, 1, newRNG(1))
	near(t, "maximum from the first start", v, -162.27, 5e-3)
	near(t, "its trend length", p[1], 35.65, 0.02)
	if os.Getenv("GPR_FIT") == "" {
		return
	}
	p, v = FitMaunaLoa(y, false, 30, newRNG(1))
	near(t, "best of 30 starts", v, -162.09, 5e-3)
	near(t, "its trend length", p[1], 127.4, 0.2)
	p, v = FitMaunaLoa(y, true, 1, newRNG(1))
	near(t, "maximum with a free shape", v, -160.02, 5e-3)
	if p[7] > 0.01 {
		t.Errorf("free shape %g, want nearly 0", p[7])
	}
}

// TestDecade2006 repeats the test of the text ten years earlier: the months to December 2005 fix the parameters, and
// the ten years after them are held out.
func TestDecade2006(t *testing.T) {
	ms, err := data.CO2("../data")
	if err != nil {
		t.Fatal(err)
	}
	train, rest := Split(ms, 2005)
	test := Record{rest.Time[:120], rest.Value[:120]}
	_, y := Center(train.Value)
	l := GridLikelihood(y)
	if len(y) != 574 {
		t.Fatalf("%d months to 2005, want 574", len(y))
	}
	for _, c := range []struct {
		p                     []float64
		l, mean, err, half    float64
		inside                int
	}{
		{[]float64{81.95, 76.89, 2.729, 127.4, 1.487, 0.6966, 1.143, 1, 0.1934, 0.1333, 0.1935},
			-128.22, 1.84, 4.63, 3.53, 94},
		{[]float64{37.03, 20.08, 2.721, 127.2, 1.484, 0.5384, 0.9103, 1, 0.1879, 0.1287, 0.1929},
			-130.16, -0.72, 0.60, 9.84, 120},
	} {
		s, err := Predict(train, test, c.p)
		if err != nil {
			t.Fatal(err)
		}
		mean, _, inside := s.Summary()
		near(t, "log likelihood to 2005", l(c.p), c.l, 5e-3)
		near(t, "mean error 2006 to 2015", mean, c.mean, 5e-3)
		near(t, "error in December 2015", s.Err[119], c.err, 5e-3)
		near(t, "half width in December 2015", s.Half[119], c.half, 5e-3)
		if inside != c.inside {
			t.Errorf("%d months inside the band, want %d", inside, c.inside)
		}
	}
	if os.Getenv("GPR_FIT") == "" {
		return
	}
	p, v := FitMaunaLoa(y, false, 30, newRNG(1))
	near(t, "best of 30 starts to 2005", v, -128.22, 5e-3)
	near(t, "its trend length", p[1], 76.89, 0.2)
}
