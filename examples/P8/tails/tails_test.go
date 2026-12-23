package tails

import (
	"math"
	"math/big"
	"testing"
)

// near fails if got differs from want by more than the relative error rel.
func near(t *testing.T, name string, got, want, rel float64) {
	t.Helper()
	if !(math.Abs(got-want) <= rel*math.Abs(want)) {
		t.Errorf("%s = %.6g, want %.6g", name, got, want)
	}
}

func binomialTail(n, k int, p float64) float64 { return math.Exp(LogBinomialTail(n, k, p)) }
func poissonTail(mu float64, k int) float64    { return math.Exp(LogPoissonTail(mu, k)) }

// exactCoinTail returns P(H >= k) for n fair coins as a quotient of integers.
func exactCoinTail(n, k int64) float64 {
	sum := new(big.Int)
	for j := k; j <= n; j++ {
		sum.Add(sum, new(big.Int).Binomial(n, j))
	}
	all := new(big.Int).Lsh(big.NewInt(1), uint(n))
	f, _ := new(big.Rat).SetFrac(sum, all).Float64()
	return f
}

// Section 1.1: 1,000 coins, against a sum of exact integers.
func TestCoins(t *testing.T) {
	for _, k := range []int64{500, 550, 600, 700, 1000} {
		near(t, "the coin tail", binomialTail(1000, int(k), 0.5), exactCoinTail(1000, k), 1e-10)
	}
	near(t, "P(H >= 600)", binomialTail(1000, 600, 0.5), 1.3642e-10, 1e-4)
	near(t, "P(H >= 550)", binomialTail(1000, 550, 0.5), 8.65e-4, 1e-3)
	near(t, "Chebyshev", Chebyshev(250, 100), 0.025, 1e-12)
	near(t, "Hoeffding", Hoeffding(1000, 100), 2.061e-9, 1e-3)
	near(t, "Bennett", Bennett(250, 0.5, 100), 6.94e-9, 1e-3)
	near(t, "Bernstein", Bernstein(250, 0.5, 100), 7.19e-9, 1e-3)
	// The norm of a sign has K^2 = 1/log 2. The exponent is 10 log 2.
	near(t, "SubGaussian", SubGaussian(1000/math.Ln2, 200), 1.0/1024, 1e-9)
}

// Section 1.1: the table for the sum of 1,000 exponential variables.
func TestExponentialSum(t *testing.T) {
	rows := []struct{ t, exact, gauss float64 }{
		{50, 5.9e-2, 5.7e-2}, {100, 1.1e-3, 7.8e-4}, {200, 1.3e-9, 1.3e-10},
		{400, 8.0e-30, 5.7e-37}, {1000, 6.8e-136, 9.0e-220},
	}
	for _, r := range rows {
		near(t, "the exact tail", math.Exp(LogGammaTail(1000, 1000+r.t)), r.exact, 0.05)
		near(t, "the Gaussian tail", GaussianTail(r.t/math.Sqrt(1000)), r.gauss, 0.05)
	}
}

// Section 1.6: the chi-squared law with 100 degrees of freedom.
func TestChiSquared(t *testing.T) {
	tail := func(s float64) float64 { return math.Exp(LogChiSquaredTail(100, 100+s)) }
	near(t, "t = 10", tail(10), 0.2322, 1e-3)
	near(t, "t = 100", tail(100), 1.18e-8, 5e-3)
	near(t, "the Gaussian tail at 10", GaussianTail(10/math.Sqrt(200)), 0.2398, 1e-3)
	near(t, "the Gaussian tail at 100", GaussianTail(100/math.Sqrt(200)), 7.7e-13, 1e-2)
	// The bound of the example is SubExponential with K_i^2 = 2 and M = 4.
	for s := 1.0; s <= 600; s++ {
		if b := SubExponential(200, 4, s); tail(s) > b {
			t.Errorf("t = %v: the tail %g is above the bound %g", s, tail(s), b)
		}
	}
}

// Section 1.7: the Poisson law, the dice and the degrees.
func TestRareEvents(t *testing.T) {
	near(t, "mean 100, at least 150", poissonTail(100, 150), 1.884e-6, 1e-3)
	near(t, "Bennett", Bennett(100, 1, 50), 2.000e-5, 1e-3)
	near(t, "Bernstein", Bernstein(100, 1, 50), 2.223e-5, 1e-3)
	near(t, "the Gaussian tail", GaussianTail(5), 2.87e-7, 1e-2)
	near(t, "mean 1, at least 10", poissonTail(1, 10), 1.114e-7, 1e-3)
	near(t, "Bennett", Bennett(1, 1, 9), 8.10e-7, 1e-3)
	near(t, "Bernstein", Bernstein(1, 1, 9), 4.01e-5, 1e-3)
	near(t, "mean 1, at least 5", poissonTail(1, 5), 3.66e-3, 1e-3)
	near(t, "Bennett", Bennett(1, 1, 4), 0.01747, 1e-3)
	near(t, "the lower bound", Bennett(1, 1, 4)/(math.E*math.Sqrt(5)), 0.00287, 3e-3)
	near(t, "P(X <= 60)", math.Exp(LogPoissonLower(100, 60)), 1.081e-5, 1e-3)

	near(t, "140 sixes", binomialTail(600, 140, 1.0/6), 1.704e-5, 1e-3)
	near(t, "Chebyshev", Chebyshev(250.0/3, 40), 0.0521, 1e-3)
	near(t, "Hoeffding", Hoeffding(600, 40), 4.83e-3, 1e-3)
	near(t, "Bernstein", Bernstein(250.0/3, 5.0/6, 40), 2.095e-4, 1e-3)
	near(t, "Bennett", Bennett(250.0/3, 5.0/6, 40), 1.980e-4, 1e-3)

	p := 5.0 / 999
	near(t, "isolated vertices", 1000*math.Pow(1-p, 999), 6.654, 1e-3)
	near(t, "degrees of at least 13", 1000*binomialTail(999, 13, p), 1.959, 1e-3)
	near(t, "boosting", binomialTail(691, 346, 0.4), 5.39e-8, 2e-3)
}

// Each bound is above the exact tail, for binomial and Poisson laws on a grid.
func TestBoundsAreBounds(t *testing.T) {
	const slack = 1 + 1e-9
	for _, n := range []int{1, 5, 50, 400} {
		for _, p := range []float64{0.01, 0.1, 0.5, 0.8} {
			mean, v := float64(n)*p, float64(n)*p*(1-p)
			m := math.Max(p, 1-p)
			psi := Psi2([]float64{-p, 1 - p}, []float64{1 - p, p})
			psi1 := Psi1([]float64{-p, 1 - p}, []float64{1 - p, p})
			for k := int(math.Ceil(mean)); k <= n; k++ {
				s := float64(k) - mean
				if s <= 0 {
					continue
				}
				exact := binomialTail(n, k, p)
				for name, b := range map[string]float64{
					"Chebyshev": Chebyshev(v, s), "Hoeffding": Hoeffding(float64(n), s),
					"Bernstein": Bernstein(v, m, s), "Bennett": Bennett(v, 1-p, s),
					"SubGaussian":    SubGaussian(float64(n)*psi*psi, s),
					"SubExponential": SubExponential(float64(n)*psi1*psi1, psi1, s),
				} {
					if exact > b*slack {
						t.Errorf("%s: n = %d, p = %v, k = %d: %g > %g", name, n, p, k, exact, b)
					}
				}
			}
		}
	}
	// The Poisson law: both sides of the proposition, and h(u) >= u^2/(2 + 2u/3).
	for _, mu := range []float64{0.2, 1, 7.5, 100} {
		for k := int(math.Max(1, math.Ceil(mu))); float64(k) <= 6*mu+30; k++ {
			b := Bennett(mu, 1, float64(k)-mu)
			x := poissonTail(mu, k)
			if x > b*slack || x < b/(math.E*math.Sqrt(float64(k)))/slack {
				t.Errorf("mean %v, k = %d: %g is not in the interval below %g", mu, k, x, b)
			}
			if c := Bernstein(mu, 1, float64(k)-mu); b > c*slack {
				t.Errorf("mean %v, k = %d: Bennett %g is above Bernstein %g", mu, k, b, c)
			}
		}
		for k := 0; float64(k) <= mu; k++ {
			s := mu - float64(k)
			if x := math.Exp(LogPoissonLower(mu, k)); x > math.Exp(-s*s/(2*mu))*slack {
				t.Errorf("mean %v: P(X <= %d) = %g is above the bound", mu, k, x)
			}
		}
	}
}

// Sections 1.3 and 1.9: norms against their closed forms.
func TestNorms(t *testing.T) {
	half := []float64{0.5, 0.5}
	near(t, "a sign", Psi2([]float64{-1, 1}, half), 1/math.Sqrt(math.Ln2), 1e-12)
	near(t, "a sign, psi_1", Psi1([]float64{-1, 1}, half), 1/math.Ln2, 1e-12)
	near(t, "the values 0 and 1", Psi2([]float64{0, 1}, half), 1/math.Sqrt(math.Log(3)), 1e-12)
	for _, q := range []float64{0.001, 0.05, 1.0 / 3, 0.5} {
		for _, a := range []float64{0.1, 1, 30} {
			got := Psi2([]float64{-a, 0, a}, []float64{q, 1 - 2*q, q})
			near(t, "three points", got, a/math.Sqrt(math.Log(1+1/(2*q))), 1e-12)
		}
	}
	near(t, "three points, q = 0.05", Psi2([]float64{-1, 0, 1}, []float64{0.05, 0.9, 0.05}), 0.6458, 1e-3)
	near(t, "the uniform law", Psi2(UniformLaw(2000)), 0.7727, 1e-4)
	if Psi2([]float64{0}, []float64{1}) != 0 {
		t.Error("the norm of the variable 0 is not 0")
	}
}

// Section 1.8: the table of the largest of N Gaussian variables.
func TestGaussianMaximum(t *testing.T) {
	want := map[int]float64{10: 1.5388, 100: 2.5076, 1000: 3.2414, 10000: 3.8516, 1000000: 4.8629}
	for n, m := range want {
		got := GaussianMaximum(n)
		near(t, "the mean of the maximum", got, m, 1e-4)
		if got > math.Sqrt(2*math.Log(float64(n))) {
			t.Errorf("N = %d: %g is above the bound", n, got)
		}
	}
	near(t, "N = 2", GaussianMaximum(2), 1/math.Sqrt(math.Pi), 1e-9)
}

// The exercise on the ratio of the exact tail to Bennett's bound.
func TestRatioTable(t *testing.T) {
	rows := []struct {
		p, z float64
		want [3]float64
	}{
		{0.5, 2, [3]float64{0.186, 0.172, 0.170}}, {0.5, 4, [3]float64{0.048, 0.075, 0.089}},
		{0.1, 2, [3]float64{0.216, 0.184, 0.173}}, {0.1, 4, [3]float64{0.119, 0.103, 0.097}},
		{0.01, 2, [3]float64{0.294, 0.203, 0.184}}, {0.01, 4, [3]float64{0.205, 0.137, 0.110}},
	}
	for _, r := range rows {
		for i, n := range []int{100, 1000, 10000} {
			mean := float64(n) * r.p
			v := mean * (1 - r.p)
			k := math.Ceil(mean + r.z*math.Sqrt(v) - 1e-9)
			got := binomialTail(n, int(k), r.p) / Bennett(v, 1-r.p, k-mean)
			if math.Abs(got-r.want[i]) > 6e-4 {
				t.Errorf("p = %v, z = %v, n = %d: %.4f, want %.3f", r.p, r.z, n, got, r.want[i])
			}
		}
	}
}
