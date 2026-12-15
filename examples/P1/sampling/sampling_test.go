package sampling

import (
	"math"
	"math/rand/v2"
	"slices"
	"testing"
)

func newRNG(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func meanVar(x []float64) (float64, float64) {
	m := 0.0
	for _, v := range x {
		m += v
	}
	m /= float64(len(x))
	s := 0.0
	for _, v := range x {
		s += (v - m) * (v - m)
	}
	return m, s / float64(len(x)-1)
}

func TestSeedReproducible(t *testing.T) {
	a, b := newRNG(1), newRNG(1)
	for range 1000 {
		if a.Uint64() != b.Uint64() {
			t.Fatal("same seed, different numbers")
		}
	}
	c := rand.New(rand.NewChaCha8([32]byte{1}))
	t.Logf("PCG(1, 2026) first: %.6f; ChaCha8 first: %.6f", newRNG(1).Float64(), c.Float64())
}

func TestInverseExponential(t *testing.T) {
	rng := newRNG(1)
	n := 100000
	x := make([]float64, n)
	for i := range x {
		x[i] = Inverse(rng, ExpQuantile(2))
	}
	m, v := meanVar(x)
	d := KS(x, func(y float64) float64 { return 1 - math.Exp(-2*y) })
	t.Logf("exponential(2): mean %.4f (0.5), variance %.4f (0.25), KS %.5f, 1.36/sqrt(n) = %.5f", m, v, d, 1.36/math.Sqrt(float64(n)))
	if math.Abs(m-0.5) > 0.01 || d > 1.36/math.Sqrt(float64(n)) {
		t.Fatal("the exponential sample is off")
	}
}

var law = []float64{0.30, 0.25, 0.20, 0.15, 0.10}

func TestAliasLaw(t *testing.T) {
	a, err := NewAlias(law)
	if err != nil {
		t.Fatal(err)
	}
	q := a.Law()
	for i := range law {
		if math.Abs(q[i]-law[i]) > 1e-12 {
			t.Fatalf("value %d: %v, want %v", i, q[i], law[i])
		}
	}
	t.Logf("alias table: prob %.2f, alias %v", a.Prob, a.Alias)
}

func TestAliasAndTableChiSquared(t *testing.T) {
	rng := newRNG(3)
	a, _ := NewAlias(law)
	tb, _ := NewTable(law)
	n := 100000
	ca, ct := make([]int, len(law)), make([]int, len(law))
	for range n {
		ca[a.Sample(rng)]++
		ct[tb.Sample(rng)]++
	}
	xa, xt := ChiSquared(ca, law), ChiSquared(ct, law)
	t.Logf("alias counts %v chi2 %.2f; table counts %v chi2 %.2f; 95%% point for 4 degrees 9.49", ca, xa, ct, xt)
	if xa > 20 || xt > 20 {
		t.Fatal("chi-squared too large")
	}
}

func TestAliasRejectsBadLaw(t *testing.T) {
	if _, err := NewAlias([]float64{0.5, 0.6}); err == nil {
		t.Fatal("accepted a law with sum 1.1")
	}
}

// beta24 is the Beta(2, 4) density 20 x (1-x)^3, at most 2.109375 at x = 1/4.
func beta24(x float64) float64 {
	if x < 0 || x > 1 {
		return 0
	}
	return 20 * x * math.Pow(1-x, 3)
}

func TestRejectionBeta(t *testing.T) {
	rng := newRNG(4)
	M := 2.109375
	n := 100000
	x := make([]float64, n)
	tries := 0
	for i := range x {
		y, k := Reject(rng, beta24, func(float64) float64 { return 1 }, func(r *rand.Rand) float64 { return r.Float64() }, M)
		x[i] = y
		tries += k
	}
	m, v := meanVar(x)
	t.Logf("Beta(2,4) by rejection: mean %.4f (1/3), variance %.5f (%.5f), mean proposals %.4f (M = %.4f), acceptance %.4f",
		m, v, 2.0/63, float64(tries)/float64(n), M, float64(n)/float64(tries))
	if math.Abs(m-1.0/3) > 0.005 || math.Abs(float64(tries)/float64(n)-M) > 0.03 {
		t.Fatal("rejection is off")
	}
}

func TestRejectionNormalFromExponential(t *testing.T) {
	// the half-normal density from the exponential(1) density, M = sqrt(2e/pi)
	rng := newRNG(5)
	f := func(x float64) float64 { return math.Sqrt(2/math.Pi) * math.Exp(-x*x/2) }
	g := func(x float64) float64 { return math.Exp(-x) }
	M := math.Sqrt(2 * math.E / math.Pi)
	n := 100000
	x := make([]float64, n)
	tries := 0
	for i := range x {
		y, k := Reject(rng, f, g, func(r *rand.Rand) float64 { return r.ExpFloat64() }, M)
		if rng.IntN(2) == 0 {
			y = -y
		}
		x[i] = y
		tries += k
	}
	d := KS(x, NormalCDF)
	t.Logf("normal from exponential: M = %.4f, acceptance %.4f (1/M = %.4f), KS %.5f", M, float64(n)/float64(tries), 1/M, d)
	if d > 1.36/math.Sqrt(float64(n)) {
		t.Fatal("KS too large")
	}
}

func TestBoxMuller(t *testing.T) {
	rng := newRNG(6)
	n := 100000
	x, y := make([]float64, n), make([]float64, n)
	for i := range x {
		x[i], y[i] = BoxMuller(rng)
	}
	mx, vx := meanVar(x)
	my, vy := meanVar(y)
	c := 0.0
	for i := range x {
		c += (x[i] - mx) * (y[i] - my)
	}
	c /= float64(n-1) * math.Sqrt(vx*vy)
	dx := KS(append([]float64(nil), x...), NormalCDF)
	t.Logf("Box-Muller: means %.4f %.4f, variances %.4f %.4f, correlation %.4f, KS %.5f", mx, my, vx, vy, c, dx)
	if math.Abs(vx-1) > 0.02 || math.Abs(c) > 0.02 || dx > 1.36/math.Sqrt(float64(n)) {
		t.Fatal("Box-Muller is off")
	}
}

func TestMonteCarloError(t *testing.T) {
	// E[e^U] = e - 1, Var(e^U) = (e^2 - 1)/2 - (e - 1)^2
	want := math.E - 1
	sigma := math.Sqrt((math.E*math.E-1)/2 - want*want)
	rng := newRNG(7)
	cover := 0
	for _, n := range []int{100, 1000, 10000, 100000, 1000000} {
		e := MonteCarlo(rng, math.Exp, n)
		t.Logf("n = %7d: estimate %.5f, SE %.5f (sigma/sqrt n = %.5f), error %.5f", n, e.Mean, e.SE, sigma/math.Sqrt(float64(n)), e.Mean-want)
	}
	for range 1000 {
		lo, hi := MonteCarlo(rng, math.Exp, 1000).Interval(1.96)
		if lo <= want && want <= hi {
			cover++
		}
	}
	t.Logf("sigma = %.5f; 95%% intervals that cover e - 1: %d of 1000", sigma, cover)
	if cover < 930 || cover > 970 {
		t.Fatal("coverage is off")
	}
}

func TestVarianceReduction(t *testing.T) {
	rng := newRNG(8)
	n := 100000
	p := MonteCarlo(rng, math.Exp, n)
	a := Antithetic(rng, math.Exp, n)
	c := Control(rng, math.Exp, func(u float64) float64 { return u }, 0.5, n)
	t.Logf("plain %.6f SE %.6f; antithetic %.6f SE %.6f; control %.6f SE %.6f; e-1 = %.6f", p.Mean, p.SE, a.Mean, a.SE, c.Mean, c.SE, math.E-1)
	t.Logf("variance ratios: antithetic %.1f, control %.1f", p.SE*p.SE/(a.SE*a.SE), p.SE*p.SE/(c.SE*c.SE))
	if a.SE > p.SE/5 || c.SE > p.SE/5 {
		t.Fatal("no variance reduction")
	}
}

// twoHumps is the density of the mixture of N(-2, 1) and N(2, 1) with equal
// weights, without its constant 1/(2 sqrt(2 pi)).
func twoHumps(x float64) float64 {
	return math.Exp(-(x-2)*(x-2)/2) + math.Exp(-(x+2)*(x+2)/2)
}

func TestMetropolis(t *testing.T) {
	for _, w := range []float64{0.5, 2.5, 20} {
		rng := newRNG(9)
		xs, acc := Metropolis(rng, twoHumps, 0, w, 200000)
		m, v := meanVar(xs[1000:])
		pos := 0
		for _, x := range xs[1000:] {
			if x > 0 {
				pos++
			}
		}
		t.Logf("w = %4.1f: acceptance %.3f, mean %.3f (0), E[X^2] %.3f (5), fraction > 0 %.3f", w, acc, m, v+m*m, float64(pos)/float64(len(xs)-1000))
		if w == 2.5 && (math.Abs(m) > 0.15 || math.Abs(v+m*m-5) > 0.3) {
			t.Fatal("Metropolis is off")
		}
	}
}

func TestMetropolisErrorBars(t *testing.T) {
	for _, w := range []float64{0.5, 2.5} {
		rng := newRNG(9)
		xs, _ := Metropolis(rng, twoHumps, 0, w, 200000)
		xs = xs[1000:]
		naive := estimate(xs)
		batch := BatchMeans(xs, 20)
		t.Logf("w = %.1f: mean %.3f, naive SE %.4f, batch SE %.4f (20 batches)", w, naive.Mean, naive.SE, batch.SE)
		if batch.SE < 2*naive.SE {
			t.Fatal("the batch error should be larger than the naive one for a chain")
		}
	}
}

// farHumps is the density with the humps at -4 and 4, without its constant.
func farHumps(x float64) float64 {
	return math.Exp(-(x-4)*(x-4)/2) + math.Exp(-(x+4)*(x+4)/2)
}

func TestMetropolisStuck(t *testing.T) {
	for _, w := range []float64{0.5, 2.5} {
		rng := newRNG(11)
		stuck := 0
		for range 100 {
			xs, _ := Metropolis(rng, farHumps, 4, w, 10000)
			if slices.Min(xs) >= 0 {
				stuck++
			}
		}
		t.Logf("humps at -4 and 4, w = %.1f: %d of 100 runs of 10^4 steps from 4 never go below 0", w, stuck)
		if w == 2.5 && stuck > 5 {
			t.Fatal("most chains with w = 2.5 should cross")
		}
	}
}

func TestChiSquaredDie(t *testing.T) {
	rng := newRNG(10)
	die := []float64{1.0 / 6, 1.0 / 6, 1.0 / 6, 1.0 / 6, 1.0 / 6, 1.0 / 6}
	fair, loaded := make([]int, 6), make([]int, 6)
	for range 6000 {
		fair[rng.IntN(6)]++
		k := rng.IntN(6)
		if k == 0 && rng.Float64() < 0.1 { // a die that shows 6 in place of 1 one time in ten
			k = 5
		}
		loaded[k]++
	}
	t.Logf("fair %v chi2 %.2f; loaded %v chi2 %.2f; 95%% point for 5 degrees 11.07", fair, ChiSquared(fair, die), loaded, ChiSquared(loaded, die))
}

// beta24CDF is the distribution function of Beta(2, 4),
// 1 - (1-x)^5 - 5 x (1-x)^4 on [0, 1].
func beta24CDF(x float64) float64 {
	if x <= 0 {
		return 0
	}
	if x >= 1 {
		return 1
	}
	return 1 - math.Pow(1-x, 5) - 5*x*math.Pow(1-x, 4)
}

// TestWrongEnvelope runs the rejection sampler of Beta(2, 4) with the right
// constant M = 2.109375 and with M = 1.5, which is too small near the mode.
// The Kolmogorov-Smirnov test sees the fault.
func TestWrongEnvelope(t *testing.T) {
	n := 100000
	bound := 1.36 / math.Sqrt(float64(n))
	for _, M := range []float64{2.109375, 1.5} {
		rng := newRNG(16)
		x := make([]float64, n)
		for i := range x {
			x[i], _ = Reject(rng, beta24, func(float64) float64 { return 1 }, func(r *rand.Rand) float64 { return r.Float64() }, M)
		}
		m, _ := meanVar(x)
		d := KS(x, beta24CDF)
		t.Logf("M = %.4f: mean %.4f (1/3), KS %.5f (bound %.5f)", M, m, d, bound)
		if (M > 2) != (d <= bound) {
			t.Fatal("the test does not separate the right and the wrong envelope")
		}
	}
}

// TestImportanceTail estimates p = P(Z > 4) for a standard normal Z, first
// with plain Monte Carlo and then with importance sampling from N(4, 1),
// where the weight f(y)/g(y) is exp(8 - 4y).
func TestImportanceTail(t *testing.T) {
	p := 1 - NormalCDF(4)
	rng := newRNG(15)
	n := 1000000
	plain := make([]float64, n)
	for i := range plain {
		if rng.NormFloat64() > 4 {
			plain[i] = 1
		}
	}
	e := estimate(plain)
	t.Logf("plain, n = %d: %.4g, SE %.2g, relative SE %.3f", n, e.Mean, e.SE, e.SE/p)
	m := 10000
	is := make([]float64, m)
	for i := range is {
		y := 4 + rng.NormFloat64()
		if y > 4 {
			is[i] = math.Exp(8 - 4*y)
		}
	}
	f := estimate(is)
	t.Logf("importance, n = %d: %.4g, SE %.2g, relative SE %.4f; p = %.4g", m, f.Mean, f.SE, f.SE/p, p)
	if math.Abs(f.Mean-p) > 3*f.SE || f.SE/p > 0.05 {
		t.Fatal("importance sampling is off")
	}
}
