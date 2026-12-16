package hypothesis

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

// Student's sleep data (1908): extra hours of sleep with the two drugs.
var (
	drug1 = []float64{0.7, -1.6, -0.2, -1.2, -0.1, 3.4, 3.7, 0.8, 0.0, 2.0}
	drug2 = []float64{1.9, 0.8, 1.1, 0.1, -0.1, 4.4, 5.5, 1.6, 4.6, 3.4}
)

// Ana's batteries of Chapter 5, simulated with a fixed seed.
var (
	brandA = []float64{18.4, 20.5, 16.2, 22.8, 21.3, 19.4, 19.4, 20.6}
	brandB = []float64{16.7, 16.8, 19.7, 19.0, 17.3, 17.2, 18.0, 15.7, 16.3, 19.1}
)

func TestTTests(t *testing.T) {
	r := PairedT(drug2, drug1)
	near(t, "paired t", r.Stat, 4.0621, 1e-4)
	near(t, "paired p", r.P, 0.0028, 1e-4)
	r = OneSampleT(drug1, 0)
	near(t, "drug 1 t", r.Stat, 1.3257, 1e-4)
	near(t, "drug 1 p", r.P, 0.2176, 1e-4)
	r = TwoSampleT(brandA, brandB)
	near(t, "pooled t", r.Stat, 2.8740, 1e-4)
	near(t, "pooled p", r.P, 0.0110, 1e-4)
	r = Welch(brandA, brandB)
	near(t, "welch t", r.Stat, 2.7460, 1e-4)
	near(t, "welch nu", r.DF, 11.7102, 1e-4)
	near(t, "welch p", r.P, 0.0181, 1e-4)
	r = FVariances(brandA, brandB)
	near(t, "F", r.Stat, 2.2506, 1e-4)
	near(t, "F p", r.P, 0.2555, 1e-4)
}

func TestCounts(t *testing.T) {
	near(t, "coin", BinomialUpper(15, 20, 0.5), 0.0207, 1e-4)
	near(t, "np size", BinomialUpper(9, 10, 0.5), 0.0107, 1e-4)
	// Bortkiewicz's horse kicks, cells 0, 1, 2 and 3 or more, lambda = 0.61.
	lam := 0.61
	p0 := math.Exp(-lam)
	probs := []float64{p0, p0 * lam, p0 * lam * lam / 2}
	probs = append(probs, 1-probs[0]-probs[1]-probs[2])
	r := PearsonFit([]float64{109, 65, 22, 4}, probs, 1)
	near(t, "horse X2", r.Stat, 0.3235, 1e-4)
	near(t, "horse p", r.P, 0.8506, 1e-4)
	r = Independence([][]float64{{44, 35, 21}, {28, 36, 36}})
	near(t, "table X2", r.Stat, 7.5170, 1e-4)
	near(t, "table p", r.P, 0.0233, 1e-4)
}

func TestHolm(t *testing.T) {
	p := []float64{0.001, 0.004, 0.006, 0.009, 0.020, 0.041, 0.12, 0.27, 0.48, 0.81}
	count := func(r []bool) int {
		c := 0
		for _, v := range r {
			if v {
				c++
			}
		}
		return c
	}
	if b, h := count(Bonferroni(p, 0.05)), count(Holm(p, 0.05)); b != 2 || h != 3 {
		t.Errorf("Bonferroni %d and Holm %d rejections, want 2 and 3", b, h)
	}
	rng := rand.New(rand.NewPCG(6, 2026))
	for trial := 0; trial < 2000; trial++ {
		q := make([]float64, 1+rng.IntN(20))
		for i := range q {
			q[i] = math.Pow(rng.Float64(), 3)
		}
		b, h := Bonferroni(q, 0.05), Holm(q, 0.05)
		for i := range q {
			if b[i] && !h[i] {
				t.Fatalf("Holm misses a Bonferroni rejection in %v", q)
			}
		}
	}
}

func TestPower(t *testing.T) {
	near(t, "power n=10 d=1", TPower(1, 10, 0.05), 0.8031, 1e-3)
	near(t, "power n=20 d=0.5", TPower(0.5, 20, 0.05), 0.5645, 1e-3)
	near(t, "size", TPower(0, 10, 0.05), 0.05, 1e-4)
	rng := rand.New(rand.NewPCG(1, 6))
	near(t, "simulated power", TPowerSim(rng, 1, 10, 20000, 0.05), TPower(1, 10, 0.05), 0.01)
}
