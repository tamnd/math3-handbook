package largedev

import (
	"math"
	"math/rand/v2"
	"testing"
)

func newRNG(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Fatalf("%s: got %.8g, want %.8g within %g", what, got, want, tol)
	}
}

func rel(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got/want-1) > tol {
		t.Fatalf("%s: got %.8g, want %.8g within relative %g", what, got, want, tol)
	}
}

// The exact coin tails of Section 8.1, and the bounds
// e^{-n I} / (n + 1) <= P(S_n >= x n) <= e^{-n I}.
func TestCoinTail(t *testing.T) {
	rel(t, "n=100", CoinTail(100, 0.6), 0.028443966820490, 1e-9)
	rel(t, "n=1000", CoinTail(1000, 0.6), 1.3642e-10, 1e-4)
	for _, x := range []float64{0.6, 0.75, 0.8} {
		I := RateBernoulli(0.5, x)
		for _, n := range []int{10, 50, 100, 200, 500, 1000, 5000} {
			p := CoinTail(n, x)
			if p > math.Exp(-float64(n)*I) || p < math.Exp(-float64(n)*I)/float64(n+1) {
				t.Fatalf("x=%g n=%d: %g outside the bounds", x, n, p)
			}
		}
	}
	near(t, "I(0.6)", RateBernoulli(0.5, 0.6), 0.0201355, 1e-7)
}

// Rate agrees with the closed forms of the rate table.
func TestRateTable(t *testing.T) {
	for _, x := range []float64{0.1, 0.3, 0.5, 0.6, 0.9} {
		got, _ := Rate(CGFBernoulli(0.5), x, -60, 60)
		near(t, "Bernoulli", got, RateBernoulli(0.5, x), 1e-9)
	}
	for _, x := range []float64{0.2, 1, 2.5, 4} {
		got, th := Rate(CGFPoisson(1), x, -60, 20)
		near(t, "Poisson", got, RatePoisson(1, x), 1e-9)
		near(t, "Poisson theta", th, math.Log(x), 1e-5)
		got, _ = Rate(CGFNormal(1, 1), x, -60, 60)
		near(t, "normal", got, RateNormal(1, 1, x), 1e-9)
		got, th = Rate(CGFExponential(1), x, -60, 1)
		near(t, "exponential", got, RateExponential(1, x), 1e-9)
		near(t, "exponential theta", th, 1-1/x, 1e-5)
	}
}

// The tilted estimate has a small relative error where the plain one sees
// no hit, and both agree with the exact tail.
func TestTilted(t *testing.T) {
	for _, n := range []int{100, 500, 1000} {
		exact := CoinTail(n, 0.6)
		est, re := TiltedCoinTail(newRNG(uint64(n)), n, 0.6, 0.5, 10000)
		if math.Abs(est/exact-1) > 4*re || re > 0.05 {
			t.Fatalf("n=%d: tilted %g (rel err %g), exact %g", n, est, re, exact)
		}
	}
	est, _ := PlainCoinTail(newRNG(1000), 1000, 0.6, 0.5, 10000)
	if est != 0 {
		t.Fatalf("plain estimate at n=1000 should see no hit, got %g", est)
	}
}

// The Gibbs law of a die with mean 4 attains the rate of the die at 4: the
// contraction principle on a finite alphabet.
func TestGibbsContraction(t *testing.T) {
	values := []float64{1, 2, 3, 4, 5, 6}
	mu := []float64{1. / 6, 1. / 6, 1. / 6, 1. / 6, 1. / 6, 1. / 6}
	nu, beta := Gibbs(values, mu, 4)
	I, th := Rate(CGFFinite(values, mu), 4, -20, 20)
	near(t, "H(nu|mu) = I(4)", RelEntropy(nu, mu), I, 1e-10)
	near(t, "beta = theta", beta, th, 1e-5)
	// Any other law with mean 4 has a larger relative entropy.
	other := []float64{0, 0, 0.5, 0, 0.5, 0}
	if RelEntropy(other, mu) <= I {
		t.Fatal("Gibbs law is not the minimum")
	}
	for _, n := range []int{10, 100, 1000} {
		p := DieTail(n, 4)
		if p > math.Exp(-float64(n)*I) {
			t.Fatalf("die n=%d: %g above the Chernoff bound", n, p)
		}
	}
}

// The Chernoff information of two coins is symmetric under swapping them, and
// it is below both relative entropies.
func TestChernoffInformation(t *testing.T) {
	a, b := []float64{0.5, 0.5}, []float64{0.4, 0.6}
	c1, t1 := ChernoffInformation(a, b)
	c2, t2 := ChernoffInformation(b, a)
	near(t, "symmetric", c1, c2, 1e-12)
	near(t, "t", t1+t2, 1, 1e-6)
	if c1 <= 0 || c1 > RelEntropy(a, b) || c1 > RelEntropy(b, a) {
		t.Fatalf("C=%g out of range", c1)
	}
}

// The type classes of a three-letter alphabet: their number, their total
// probability and the bounds of the method of types.
func TestTypes(t *testing.T) {
	mu := []float64{0.5, 0.3, 0.2}
	for _, n := range []int{5, 20, 60} {
		near(t, "count", TypeCount(n, 3), float64((n+1)*(n+2)/2), 0)
		total := 0.0
		for a := 0; a <= n; a++ {
			for b := 0; a+b <= n; b++ {
				c := []int{a, b, n - a - b}
				p := TypeProb(c, mu)
				total += p
				nu := []float64{float64(a) / float64(n), float64(b) / float64(n), float64(n-a-b) / float64(n)}
				h := RelEntropy(nu, mu)
				up := math.Exp(-float64(n) * h)
				lo := up / math.Pow(float64(n+1), 3)
				if p > up*(1+1e-12) || p < lo {
					t.Fatalf("type %v: %g outside [%g, %g]", c, p, lo, up)
				}
			}
		}
		near(t, "total", total, 1, 1e-12)
	}
}

// The simulated ruin probabilities agree with the exact formula and lie
// under Lundberg's bound exp(-R u).
func TestRuin(t *testing.T) {
	c, lam := 1.2, 1.0
	R := LundbergExponent(c, lam)
	near(t, "R", R, 1.0/6, 1e-15)
	rng := newRNG(7)
	for _, u := range []float64{0, 5, 10, 20} {
		runs, hit := 20000, 0
		for i := 0; i < runs; i++ {
			if Ruined(rng, u, c, lam, u+150) {
				hit++
			}
		}
		p := float64(hit) / float64(runs)
		ex := RuinExact(u, c, lam)
		se := math.Sqrt(ex * (1 - ex) / float64(runs))
		if math.Abs(p-ex) > 4*se || ex > math.Exp(-R*u) {
			t.Fatalf("u=%g: simulated %g, exact %g", u, p, ex)
		}
	}
}

// TestPrint logs the numbers quoted in the chapter.
func TestPrint(t *testing.T) {
	t.Log("coin tails: n, exact, -log p / n, normal, Chernoff")
	for _, x := range []float64{0.6, 0.8} {
		for _, n := range []int{10, 50, 100, 200, 500, 1000} {
			p := CoinTail(n, x)
			t.Logf("x=%.2f n=%4d p=%.5g rate=%.4f normal=%.5g chernoff=%.5g ratio=%.4g", x, n, p, -math.Log(p)/float64(n), NormalCoinTail(n, x), math.Exp(-float64(n)*RateBernoulli(0.5, x)), NormalCoinTail(n, x)/p)
		}
		t.Logf("I(%.2f)=%.6f, normal exponent 2(x-1/2)^2=%.6f", x, RateBernoulli(0.5, x), 2*(x-0.5)*(x-0.5))
	}
	t.Log("plain and tilted estimates, 10^4 samples")
	for _, n := range []int{100, 500, 1000} {
		pe, pr := PlainCoinTail(newRNG(uint64(n)), n, 0.6, 0.5, 10000)
		te, tr := TiltedCoinTail(newRNG(uint64(n)), n, 0.6, 0.5, 10000)
		t.Logf("n=%4d exact=%.5g plain=%.5g (rel %.3g) tilted=%.5g (rel %.3g)", n, CoinTail(n, 0.6), pe, pr, te, tr)
	}
	values := []float64{1, 2, 3, 4, 5, 6}
	mu := []float64{1. / 6, 1. / 6, 1. / 6, 1. / 6, 1. / 6, 1. / 6}
	nu, beta := Gibbs(values, mu, 4)
	t.Logf("die Gibbs law mean 4: beta=%.6f nu=%.4f H=%.6f", beta, nu, RelEntropy(nu, mu))
	for _, n := range []int{10, 100, 1000} {
		p := DieTail(n, 4)
		t.Logf("die n=%4d P(S_n >= 4n)=%.5g -log p/n=%.4f bound=%.5g", n, p, -math.Log(p)/float64(n), math.Exp(-float64(n)*RelEntropy(nu, mu)))
	}
	for _, x := range []float64{0.5, 2} {
		I, th := Rate(CGFPoisson(1), x, -60, 20)
		t.Logf("Poisson(1) I(%.1f)=%.6f theta=%.6f", x, I, th)
	}
	for _, n := range []int{100, 1000} {
		k := Threshold(n, 0.6)
		t.Logf("tilted coin q=0.6 n=%4d P(S_n >= 0.6n)=%.5f P(0.6n <= S_n < 0.65n)=%.5f", n, BinomialTail(n, k, 0.6), BinomialTail(n, k, 0.6)-BinomialTail(n, Threshold(n, 0.65), 0.6))
	}
	ci, ct := ChernoffInformation([]float64{0.5, 0.5}, []float64{0.4, 0.6})
	t.Logf("Chernoff information of coins 0.5 and 0.6: C=%.6f at t=%.4f", ci, ct)
	t.Logf("I_0.1(0.2)=%.6f", RateBernoulli(0.1, 0.2))
	t.Logf("types n=10 k=6: %.0f; n=100 k=6: %.0f", TypeCount(10, 6), TypeCount(100, 6))
	c, lam := 1.2, 1.0
	rng := newRNG(7)
	for _, u := range []float64{0, 5, 10, 20} {
		runs, hit := 20000, 0
		for i := 0; i < runs; i++ {
			if Ruined(rng, u, c, lam, u+150) {
				hit++
			}
		}
		t.Logf("ruin u=%2.0f simulated=%.4f exact=%.4f Lundberg=%.4f", u, float64(hit)/float64(runs), RuinExact(u, c, lam), math.Exp(-LundbergExponent(c, lam)*u))
	}
}

// TestExerciseHelpers checks the helpers used by the exercises against
// closed forms.
func TestExerciseHelpers(t *testing.T) {
	// P(N <= 1) for Poisson(2) is 3 e^{-2}.
	near(t, "PoissonCDF", PoissonCDF(2, 1), 3*math.Exp(-2), 1e-14)
	near(t, "PoissonTail", PoissonTail(2, 2), 1-3*math.Exp(-2), 1e-14)
	near(t, "PoissonTail above the mean", PoissonTail(2, 5), 1-PoissonCDF(2, 4), 1e-14)
	// The geometric rate at x = 4 for p = 1/2 equals 4 I_coin(1/4).
	I, _ := Rate(CGFGeometric(0.5), 4, -20, math.Log(2)-1e-12)
	near(t, "geometric rate", I, 4*RateBernoulli(0.5, 0.25), 1e-9)
	// P(K_3 >= 2) = 1/2 + 1/6.
	near(t, "cycles", CyclesTail(3, 2), 2.0/3, 1e-14)
	// Tilting to q = x is the same estimator as TiltedCoinTail.
	a, _ := TiltedCoinTail(newRNG(5), 100, 0.6, 0.5, 1000)
	b, _ := TiltedCoinTailWith(newRNG(5), 100, 0.6, 0.5, 0.6, 1000)
	near(t, "same tilt", a, b, 1e-12*a)
}

// TestPrintExercises logs the numbers quoted in the solutions.
func TestPrintExercises(t *testing.T) {
	I05 := RateBernoulli(0.1, 0.05)
	t.Logf("p=0.1: I(0.05)=%.6f bound P(S_100<=5)<=%.5g exact=%.5g", I05, math.Exp(-100*I05), 1-BinomialTail(100, 6, 0.1))
	I2 := RateBernoulli(0.1, 0.2)
	t.Logf("p=0.1: I(0.2)=%.6f bound P(S_100>=20)<=%.5g Hoeffding=%.5g exact=%.5g", I2, math.Exp(-100*I2), math.Exp(-2), BinomialTail(100, 20, 0.1))
	t.Logf("I_0.5(0.7)=%.6f P(S_100>=70)=%.5g upper=%.5g lower=%.5g", RateBernoulli(0.5, 0.7), CoinTail(100, 0.7), math.Exp(-100*RateBernoulli(0.5, 0.7)), math.Exp(-100*RateBernoulli(0.5, 0.7))/101)
	t.Logf("n for Chernoff < 1e-6 at 0.6: %.2f", math.Log(1e6)/RateBernoulli(0.5, 0.6))
	t.Logf("coin n=100 x=0.6: exact=%.5g Chebyshev=0.25 Chernoff=%.5g Hoeffding=%.5g", CoinTail(100, 0.6), math.Exp(-100*RateBernoulli(0.5, 0.6)), math.Exp(-2))
	Ip, _ := Rate(CGFPoisson(1), 0.5, -60, 20)
	t.Logf("Poisson(20)<=10: exact=%.5g bound=%.5g", PoissonCDF(20, 10), math.Exp(-20*Ip))
	Ip2 := RatePoisson(1, 2)
	t.Logf("Poisson(100)>=200: exact=%.5g bound=%.5g exponent=%.4f", PoissonTail(100, 200), math.Exp(-100*Ip2), 100*Ip2)
	Ie := RateExponential(1, 2)
	for _, n := range []int{10, 100} {
		t.Logf("Gamma(%d)>=%d: exact=%.5g bound=%.5g", n, 2*n, PoissonCDF(float64(2*n), n-1), math.Exp(-float64(n)*Ie))
	}
	Ig, th := Rate(CGFGeometric(0.5), 4, -20, math.Log(2)-1e-12)
	t.Logf("geometric p=1/2: I(4)=%.6f theta=%.6f 4 I_coin(1/4)=%.6f", Ig, th, 4*RateBernoulli(0.5, 0.25))
	for _, n := range []int{10, 100} {
		t.Logf("T_n > 4n for n=%d: P(Bin(4n,1/2) <= n-1)=%.5g bound=%.5g", n, BinomialTail(4*n, 3*n+1, 0.5), math.Exp(-float64(n)*Ig))
	}
	t.Logf("coin type (4,6) n=10: P=%.5f upper=%.5f lower=%.6f", TypeProb([]int{4, 6}, []float64{0.5, 0.5}), math.Exp(-10*RateBernoulli(0.5, 0.6)), math.Exp(-10*RateBernoulli(0.5, 0.6))/121)
	nu := []float64{2. / 15, 2. / 15, 2. / 15, 2. / 15, 2. / 15, 1. / 3}
	u := []float64{1. / 6, 1. / 6, 1. / 6, 1. / 6, 1. / 6, 1. / 6}
	t.Logf("sixes: H=%.6f I_1/6(1/3)=%.6f", RelEntropy(nu, u), RateBernoulli(1.0/6, 1.0/3))
	g, _ := Gibbs([]float64{1, 2, 3, 4, 5, 6}, u, 4)
	t.Logf("entropy of the Gibbs die law: %.6f log 6 = %.6f", math.Log(6)-RelEntropy(g, u), math.Log(6))
	for _, n := range []int{100, 1000} {
		h := 0.0
		for j := 1; j <= n; j++ {
			h += 1 / float64(j)
		}
		k := int(math.Ceil(2 * h))
		t.Logf("cycles n=%d H=%.5f P(K>=%d)=%.5g bound=%.5g", n, h, k, CyclesTail(n, k), math.Exp(-h*(2*math.Log(2)-1)))
	}
	th6 := math.Log(1.5)
	for _, n := range []int{100, 1000} {
		lo := math.Exp(-float64(n)*(RateBernoulli(0.5, 0.6)+th6*0.05)) * (1 - 0.24/(float64(n)*0.0025))
		exact := BinomialTail(n, Threshold(n, 0.55)+1, 0.5) - BinomialTail(n, Threshold(n, 0.65), 0.5)
		t.Logf("window n=%d: lower bound=%.5g exact P(|S-0.6n|<0.05n)=%.5g", n, lo, exact)
	}
	for _, q := range []float64{0.55, 0.6, 0.65, 0.7} {
		e, r := TiltedCoinTailWith(newRNG(500), 500, 0.6, 0.5, q, 10000)
		t.Logf("n=500 tilt q=%.2f estimate=%.5g rel=%.3g", q, e, r)
	}
	for _, q := range []float64{0.55, 0.6, 0.65, 0.7} {
		e, r := TiltedCoinTailWith(newRNG(1000), 1000, 0.6, 0.5, q, 10000)
		t.Logf("n=1000 tilt q=%.2f estimate=%.5g rel=%.3g", q, e, r)
	}
}
