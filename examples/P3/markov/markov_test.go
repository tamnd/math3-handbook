package markov

import (
	"math"
	"math/rand/v2"
	"sort"
	"testing"
)

func newRNG(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6f, want %.6f within %g", what, got, want, tol)
	}
}

// Q3 is the three-state Q-matrix of the chapter, with stationary law
// (1/4, 1/2, 1/4).
var Q3 = [][]float64{{-3, 2, 1}, {1, -2, 1}, {1, 2, -3}}

func TestAR1(t *testing.T) {
	_, m2 := AR1Moments(newRNG(1), 0.5, 1000, 1_000_000)
	near(t, "AR(1) a=0.5 mean of X^2", m2, 4.0/3, 0.02)
	x := AR1Path(newRNG(1), 1, 0, 100)
	if len(x) != 101 || x[0] != 0 {
		t.Fatalf("AR1Path length %d start %g", len(x), x[0])
	}
}

func TestKernels(t *testing.T) {
	p := [][]float64{{0.5, 0.5, 0}, {0.25, 0.5, 0.25}, {0, 0.5, 0.5}}
	q := Compose(p, p)
	f := []float64{1, 2, 4}
	a := KernelApply(q, f)
	b := KernelApply(p, KernelApply(p, f))
	mu := []float64{1, 0, 0}
	c := MeasureApply(MeasureApply(mu, p), p)
	for i := range a {
		near(t, "P^2 f against P(Pf)", a[i], b[i], 1e-12)
		near(t, "mu P^2 against (mu P) P", c[i], q[0][i], 1e-12)
	}
	near(t, "HitExact p=0.4 i=3 n=6", HitExact(0.4, 3, 6), 2.375/10.390625, 1e-12)
	near(t, "HitBefore p=0.4 i=3 n=6", HitBefore(newRNG(2), 0.4, 3, 6, 100_000), HitExact(0.4, 3, 6), 0.005)
}

func TestPoisson(t *testing.T) {
	for i, byOrder := range []bool{false, true} {
		mean, v, cov, freq := CountStats(newRNG(uint64(3+i)), 3, 100_000, byOrder)
		near(t, "mean N_1", mean, 3, 0.02)
		near(t, "variance N_1", v, 3, 0.05)
		near(t, "covariance of increments", cov, 0, 0.03)
		for k := range freq {
			near(t, "P(N_1 = k)", freq[k], PoissonPMF(3, k), 0.005)
		}
	}
	m1, v1, m2, v2, cov := ThinStats(newRNG(5), 5, 0.3, 100_000)
	near(t, "thinned mean 1", m1, 1.5, 0.02)
	near(t, "thinned variance 1", v1, 1.5, 0.03)
	near(t, "thinned mean 2", m2, 3.5, 0.02)
	near(t, "thinned variance 2", v2, 3.5, 0.05)
	near(t, "thinned covariance", cov, 0, 0.02)
	cover, first := Inspection(newRNG(6), 1, 10, 100_000)
	near(t, "covering gap", cover, 2-math.Exp(-10), 0.02)
	near(t, "first gap", first, 1, 0.01)
}

func TestSuperposition(t *testing.T) {
	rng := newRNG(10)
	var gaps, count float64
	runs := 100_000
	for r := 0; r < runs; r++ {
		s := append(PoissonByGaps(rng, 1, 1), PoissonByGaps(rng, 2, 1)...)
		sort.Float64s(s)
		count += float64(len(s))
		if len(s) > 0 {
			gaps += s[0]
		} else {
			gaps += 1
		}
	}
	near(t, "superposed mean count", count/float64(runs), 3, 0.02)
	// The mean of min(first arrival, 1) for rate 3 is (1 - e^{-3}) / 3.
	near(t, "superposed first arrival", gaps/float64(runs), (1-math.Exp(-3))/3, 0.005)
}

func TestContinuousTime(t *testing.T) {
	pi := Stationary(Q3)
	want := []float64{0.25, 0.5, 0.25}
	for i := range pi {
		near(t, "stationary law", pi[i], want[i], 1e-12)
	}
	times, states := Gillespie(newRNG(7), Q3, 0, 10_000)
	f := TimeFractions(times, states, 10_000, 3)
	for i := range f {
		near(t, "time fraction", f[i], want[i], 0.01)
	}
	p := ExpQ(Q3, 0.5)
	g := TransitionAt(newRNG(8), Q3, 0, 0.5, 100_000)
	for i := range g {
		near(t, "P_0(X_0.5 = i) against e^{tQ}", g[i], p[0][i], 0.005)
	}
	alpha, beta := 1.0, 2.0
	q2 := [][]float64{{-alpha, alpha}, {beta, -beta}}
	for _, s := range []float64{0.1, 1, 10} {
		e := ExpQ(q2, s)
		d := math.Exp(-(alpha + beta) * s)
		near(t, "two-state P_00(t)", e[0][0], (beta+alpha*d)/(alpha+beta), 1e-12)
		near(t, "two-state P_10(t)", e[1][0], beta*(1-d)/(alpha+beta), 1e-12)
	}
}

func TestMM1(t *testing.T) {
	meanQ, meanW, rate, frac := MM1(newRNG(9), 2, 3, 1_000_000)
	near(t, "M/M/1 mean number", meanQ, 2, 0.05)
	near(t, "M/M/1 mean time", meanW, 1, 0.03)
	near(t, "arrival rate", rate, 2, 0.01)
	near(t, "Little's law", meanQ, rate*meanW, 0.01)
	rho := 2.0 / 3
	for k := range frac {
		near(t, "stationary geometric law", frac[k], (1-rho)*math.Pow(rho, float64(k)), 0.005)
	}
}

func TestPrint(t *testing.T) {
	for _, a := range []float64{0.5, 1} {
		x := AR1Path(newRNG(1), a, 0, 1000)
		t.Logf("seed 1 AR(1) a=%g: X_10 %.4f X_100 %.4f X_1000 %.4f", a, x[10], x[100], x[1000])
	}
	m, m2 := AR1Moments(newRNG(1), 0.5, 1000, 1_000_000)
	t.Logf("seed 1 AR(1) a=0.5 time averages: X %.4f X^2 %.4f exact 4/3", m, m2)
	p := [][]float64{{0.5, 0.5, 0}, {0.25, 0.5, 0.25}, {0, 0.5, 0.5}}
	t.Logf("P^2 = %v", Compose(p, p))
	t.Logf("P f for f = (1,2,4): %v; P^2 f: %v", KernelApply(p, []float64{1, 2, 4}), KernelApply(Compose(p, p), []float64{1, 2, 4}))
	for _, i := range []int{1, 3, 5} {
		t.Logf("seed 2 hit 6 before 0 from %d, p=0.4: %.4f exact %.5f", i, HitBefore(newRNG(2), 0.4, i, 6, 100_000), HitExact(0.4, i, 6))
	}
	for i, byOrder := range []bool{false, true} {
		mean, v, cov, freq := CountStats(newRNG(uint64(3+i)), 3, 100_000, byOrder)
		t.Logf("seed %d order=%v lambda=3: mean %.4f var %.4f cov %.4f freq %.4f", 3+i, byOrder, mean, v, cov, freq)
	}
	var pmf [6]float64
	for k := range pmf {
		pmf[k] = PoissonPMF(3, k)
	}
	t.Logf("Poisson(3) pmf %.4f", pmf)
	m1, v1, m2b, v2, cov := ThinStats(newRNG(5), 5, 0.3, 100_000)
	t.Logf("seed 5 thinning lambda=5 p=0.3: mean %.4f var %.4f, mean %.4f var %.4f, cov %.4f", m1, v1, m2b, v2, cov)
	cover, first := Inspection(newRNG(6), 1, 10, 100_000)
	t.Logf("seed 6 inspection lambda=1 t=10: covering gap %.4f exact %.5f first gap %.4f", cover, 2-math.Exp(-10), first)
	times, states := Gillespie(newRNG(7), Q3, 0, 10_000)
	t.Logf("seed 7 Gillespie T=10^4: jumps %d fractions %.4f", len(times)-1, TimeFractions(times, states, 10_000, 3))
	for _, s := range []float64{0.1, 0.5, 1, 2} {
		t.Logf("e^{tQ} t=%g row 0: %.4f", s, ExpQ(Q3, s)[0])
	}
	t.Logf("seed 8 P_0(X_0.5 = i) from 10^5 runs: %.4f", TransitionAt(newRNG(8), Q3, 0, 0.5, 100_000))
	for _, T := range []float64{1000, 1_000_000} {
		meanQ, meanW, rate, frac := MM1(newRNG(9), 2, 3, T)
		t.Logf("seed 9 M/M/1 lambda=2 mu=3 T=%g: L %.4f W %.4f rate %.4f lambda W %.4f frac %.4f", T, meanQ, meanW, rate, rate*meanW, frac)
	}
}
