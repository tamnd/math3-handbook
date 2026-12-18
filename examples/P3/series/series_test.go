package series

import (
	"math"
	"math/rand/v2"
	"testing"
)

func newRNG(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func TestPaths(t *testing.T) {
	ns := []int{10, 100, 1000, 10000, 100000, 1000000}
	for seed := uint64(1); seed <= 4; seed++ {
		a := PartialSums(newRNG(seed), func(k int) float64 { return 1 / float64(k) }, ns)
		b := PartialSums(newRNG(seed), func(k int) float64 { return 1 / math.Sqrt(float64(k)) }, ns)
		t.Logf("seed %d: 1/k %.4f | 1/sqrt k %.2f", seed, a, b)
	}
}

func TestMaximal(t *testing.T) {
	for _, l := range []float64{1, 2, 3} {
		p, b := MaximalExact(3, l)
		t.Logf("n=3 lambda=%g: exact %.4f bound %.4f", l, p, b)
		if p > b {
			t.Fatal("bound fails")
		}
	}
	p, b := MaximalExact(10, 5)
	t.Logf("n=10 lambda=5: exact %.4f bound %.4f", p, b)
	for _, l := range []float64{0.1, 0.2, 0.3} {
		f, bd := TailExceed(newRNG(5), func(k int) float64 { return 1 / float64(k) }, 100, 10000, l, 10000)
		t.Logf("tail of sum eps_k/k beyond 100: P(max >= %g) ~ %.4f, bound %.4f", l, f, bd)
		if f > bd {
			t.Fatal("tail bound fails")
		}
	}
	for _, l := range []int{2, 4, 6} {
		pm, pe := LevyExact(16, l)
		t.Logf("Levy n=16 lambda=%d: P(max S_k >= l) %.5f, 2 P(S_n >= l) %.5f", l, pm, 2*pe)
		if pm > 2*pe+1e-12 {
			t.Fatal("Levy fails")
		}
	}
	for _, c := range [][2]int{{10, 2}, {100, 2}, {100, 5}, {1000, 20}} {
		p, bd := StayExact(c[0], c[1])
		t.Logf("stay n=%d lambda=%d: P(max |S_k| <= l) %.4g, bound %.4f", c[0], c[1], p, bd)
		if p > bd {
			t.Fatal("lower maximal fails")
		}
	}
}

func TestThreeSeries(t *testing.T) {
	for _, a := range []float64{0.4, 0.6, 1} {
		p, m, v := ThreeSeries(PowerSigns(a), 1, 1000000)
		t.Logf("a=%g: sums to 10^6: %.4f %.4f %.4f", a, p, m, v)
	}
	for _, N := range []int{1000, 1000000} {
		t.Logf("random exponents: variance sum to %d: %.4f, (1/2) log log N = %.4f", N, RandomExponentVar(N), 0.5*math.Log(math.Log(float64(N))))
	}
	for _, b := range []float64{0.5, 0.3} {
		for _, N := range []int{1000, 1000000} {
			p, m, v := ThreeSeries(TableLaw(b), 1, N)
			t.Logf("table b=%g N=%d: %.4f %.4f %.4f", b, N, p, m, v)
		}
		ns := []int{10, 100, 1000, 10000, 100000, 1000000}
		for seed := uint64(14); seed <= 16; seed++ {
			t.Logf("table b=%g seed %d path %.3f", b, seed, SeriesPath(newRNG(seed), TableLaw(b), ns))
		}
	}
	if p, _, _ := ThreeSeries(TableLaw(0.5), 1, 1000000); math.Abs(p-(math.Pi*math.Pi/6-1)/2) > 1e-6 {
		t.Fatalf("first series %.8f", p)
	}
	_, _, v := ThreeSeries(PowerSigns(1), 1, 1000000)
	if math.Abs(v-math.Pi*math.Pi/6) > 2e-6 {
		t.Fatalf("variance series %.8f, want pi^2/6", v)
	}
}

func TestGlivenko(t *testing.T) {
	rng := newRNG(6)
	for _, n := range []int{10, 100, 1000, 10000} {
		xs := make([]float64, n)
		for i := range xs {
			xs[i] = rng.Float64()
		}
		d := KolmogorovDistance(xs, func(x float64) float64 { return x })
		t.Logf("n=%d: D_n = %.4f, sqrt(n) D_n = %.3f", n, d, math.Sqrt(float64(n))*d)
	}
	if d := KolmogorovDistance([]float64{0.5}, func(x float64) float64 { return x }); d != 0.5 {
		t.Fatalf("one point: %g", d)
	}
}

func TestCauchy(t *testing.T) {
	ns := []int{10, 100, 1000, 10000, 100000, 1000000}
	for seed := uint64(7); seed <= 9; seed++ {
		t.Logf("seed %d: Cauchy %.3f | normal %.4f", seed, RunningMeans(newRNG(seed), Cauchy, ns), RunningMeans(newRNG(seed), Normal, ns))
	}
}

func TestPareto(t *testing.T) {
	ns := []int{10, 100, 1000, 10000, 100000, 1000000}
	for _, a := range []float64{1.5, 0.8} {
		for seed := uint64(17); seed <= 19; seed++ {
			t.Logf("Pareto alpha=%g seed %d: %.3f", a, seed, RunningMeans(newRNG(seed), Pareto(a), ns))
		}
	}
}

func TestEntropy(t *testing.T) {
	ns := []int{10, 100, 1000, 10000, 100000, 1000000}
	h := -0.2*math.Log2(0.2) - 0.8*math.Log2(0.8)
	r := EntropyRate(newRNG(20), 0.2, ns)
	t.Logf("entropy H(0.2) = %.4f, rates %.4f", h, r)
	if math.Abs(r[len(r)-1]-h) > 0.01 {
		t.Fatal("entropy rate far from H")
	}
}

func TestRenewal(t *testing.T) {
	ts := []float64{10, 100, 1000, 10000, 100000}
	r := RenewalRate(newRNG(10), 2, ts)
	t.Logf("gamma(2) gaps, mean 2: N_t/t %.4f", r)
	t.Logf("exponential gaps, mean 1: N_t/t %.4f", RenewalRate(newRNG(21), 1, ts))
	if math.Abs(r[len(r)-1]-0.5) > 0.01 {
		t.Fatal("renewal rate far from 1/2")
	}
}

func TestLIL(t *testing.T) {
	ns := []int{100, 1000, 10000, 100000, 1000000, 10000000}
	for seed := uint64(11); seed <= 13; seed++ {
		t.Logf("seed %d: %.3f", seed, LILRatios(newRNG(seed), ns))
	}
}

func TestHarmonic(t *testing.T) {
	xs := HarmonicSample(newRNG(12), 1000, 100000)
	m, v, near0, near2 := 0.0, 0.0, 0, 0
	for _, x := range xs {
		m += x
		v += x * x
		if math.Abs(x) < 0.05 {
			near0++
		}
		if math.Abs(x-2) < 0.05 {
			near2++
		}
	}
	n := float64(len(xs))
	t.Logf("mean %.4f, variance %.4f (pi^2/6 = %.4f), density near 0 %.3f, near 2 %.3f",
		m/n, v/n-(m/n)*(m/n), math.Pi*math.Pi/6, float64(near0)/n/0.1, float64(near2)/n/0.1)
}
