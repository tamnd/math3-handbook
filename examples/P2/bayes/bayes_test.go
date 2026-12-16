package bayes

import (
	"math"
	"math/rand/v2"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6f, want %.6f", name, got, want)
	}
}

func TestSequentialEqualsBatch(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 1))
	seq := Beta{2, 3}
	k := 0
	for i := 0; i < 100; i++ {
		x := 0
		if r.Float64() < 0.3 {
			x = 1
		}
		k += x
		seq = seq.Update(x, 1)
	}
	batch := Beta{2, 3}.Update(k, 100)
	if seq != batch {
		t.Fatalf("sequential %v, batch %v", seq, batch)
	}
	g := Gamma{2, 2}
	gs := g
	counts := []int{0, 1, 2, 0, 0, 3, 1}
	for _, c := range counts {
		gs = gs.UpdatePoisson([]int{c})
	}
	if gs != g.UpdatePoisson(counts) {
		t.Fatalf("gamma sequential %v", gs)
	}
}

func TestSeeds(t *testing.T) {
	post := Beta{2, 2}.Update(14, 20)
	if post != (Beta{16, 8}) {
		t.Fatalf("posterior %v", post)
	}
	near(t, "mean", post.Mean(), 2.0/3, 1e-12)
	near(t, "P(p > 0.5)", 1-post.CDF(0.5), 0.9534, 1e-4)
	lo, hi := EqualTailed(post.Quantile, 0.95)
	near(t, "ET lo", lo, 0.4708, 1e-4)
	near(t, "ET hi", hi, 0.8362, 1e-4)
	lo, hi = HPD(post.Quantile, 0.95)
	near(t, "HPD lo", lo, 0.4811, 1e-4)
	near(t, "HPD hi", hi, 0.8446, 1e-4)
}

func TestHPD(t *testing.T) {
	sym := Beta{5, 5}
	l1, h1 := HPD(sym.Quantile, 0.9)
	l2, h2 := EqualTailed(sym.Quantile, 0.9)
	near(t, "symmetric lo", l1, l2, 1e-6)
	near(t, "symmetric hi", h1, h2, 1e-6)
	skew := Beta{3, 11}
	lo, hi := HPD(skew.Quantile, 0.95)
	near(t, "skew lo", lo, 0.0323, 1e-4)
	near(t, "skew hi", hi, 0.4210, 1e-4)
	pdf := func(x float64) float64 { return math.Pow(x, 2) * math.Pow(1-x, 10) }
	near(t, "equal densities", pdf(lo)/pdf(hi), 1, 1e-4)
}

func TestHorseKicks(t *testing.T) {
	var xs []int
	for k, c := range []int{109, 65, 22, 3, 1} {
		for i := 0; i < c; i++ {
			xs = append(xs, k)
		}
	}
	post := Gamma{2, 2}.UpdatePoisson(xs)
	if post != (Gamma{124, 202}) {
		t.Fatalf("posterior %v", post)
	}
	lo, hi := EqualTailed(post.Quantile, 0.95)
	near(t, "lo", lo, 0.5106, 1e-4)
	near(t, "hi", hi, 0.7265, 1e-4)
	e := Gamma{1, 1}.UpdateExponential([]float64{0.5, 1.5, 2})
	if e != (Gamma{4, 5}) {
		t.Fatalf("exponential %v", e)
	}
}

func TestRice(t *testing.T) {
	xs := []float64{1004.2, 1004.2, 1004.2, 1004.2, 1004.2, 1004.2, 1004.2, 1004.2, 1004.2}
	post := Normal{1000, 9}.UpdateKnownVar(xs, 16)
	near(t, "mean", post.Mean, 1003.507, 1e-3)
	near(t, "var", post.Var, 1.4845, 1e-4)
	pred := post.Predictive(16)
	near(t, "predictive sd", math.Sqrt(pred.Var), 4.181, 1e-3)
}

func TestSleepFlatPrior(t *testing.T) {
	d := []float64{1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6, 1.4}
	lo, hi := FlatPosterior(d).CredibleMu(0.95)
	near(t, "lo", lo, 0.700, 1e-3)
	near(t, "hi", hi, 2.460, 1e-3)
}

func TestPredictiveAndBayesFactor(t *testing.T) {
	sum, tail := 0.0, 0.0
	for j := 0; j <= 10; j++ {
		p := BetaBinomialPMF(j, 10, 16, 8)
		sum += p
		if j >= 8 {
			tail += p
		}
	}
	near(t, "sum", sum, 1, 1e-12)
	near(t, "P(Y >= 8)", tail, 0.3390, 1e-4)
	near(t, "B01 seeds", BayesFactorUniform(14, 20), 0.7763, 1e-4)
	near(t, "B01 Lindley", BayesFactorUniform(5100, 10000), 10.80, 1e-2)
}

func TestBus(t *testing.T) {
	gaps := []float64{6, 9, 12, 4, 10, 8, 7, 11, 9, 9}
	post := Gamma{2, 20}.UpdateExponential(gaps)
	if post != (Gamma{12, 105}) {
		t.Fatalf("posterior %v", post)
	}
	near(t, "mean", post.Mean(), 0.1143, 1e-4)
	lo, hi := EqualTailed(post.Quantile, 0.95)
	near(t, "lo", lo, 0.0591, 1e-4)
	near(t, "hi", hi, 0.1874, 1e-4)
}
