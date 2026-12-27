package local

import (
	"math"
	"math/rand/v2"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %.6f, want %g", name, got, want)
	}
}

const four = 0.00005 // half a unit of the fourth decimal place

// The table and the numbers of Section 10.1.
func TestCoin(t *testing.T) {
	for _, c := range []struct {
		n, k          int
		fixed, moving float64
	}{
		{25, 18, 0.2591, 0.6571},
		{100, 59, 0.6415, 0.6415},
		{400, 217, 0.9916, 0.6400},
		{10000, 5083, 1, 0.6388},
	} {
		coin := NewCoin(c.n, 0.05)
		if coin.K != c.k {
			t.Errorf("n = %d: rejects from %d, want %d", c.n, coin.K, c.k)
		}
		near(t, "size", coin.Power(0.5), 0.05, 1e-9)
		near(t, "power at 0.6", coin.Power(0.6), c.fixed, four)
		near(t, "power at 1/2 + 1/sqrt n", coin.Power(0.5+1/math.Sqrt(float64(c.n))), c.moving, four)
	}
	coin := NewCoin(100, 0.05)
	near(t, "size without a random choice", Tail(100, 59, 0.5), 0.0443, four)
	near(t, "power without a random choice", Tail(100, 59, 0.6), 0.6225, four)
	near(t, "chance for 58 heads", coin.Gamma, 0.2551, four)
	near(t, "limit", LimitPower(2, 1, 0.05), 0.6388, four)
	near(t, "z", Quantile(0.95), 1.6449, four)
}

// The logarithm of the likelihood ratio of 100 tosses for p = 0.6 has nearly
// the mean -2 and the standard deviation 2 of the limit law.
func TestLogRatio(t *testing.T) {
	m, v := 0.0, 0.0
	for s := 0; s <= 100; s++ {
		l := float64(s)*math.Log(1.2) + float64(100-s)*math.Log(0.8)
		q := binomial(100, s, 0.5)
		m += q * l
		v += q * l * l
	}
	near(t, "mean", m, -2.041, 0.0005)
	near(t, "standard deviation", math.Sqrt(v-m*m), 2.027, 0.0005)
}

func normal(x float64) float64 { return math.Exp(-x*x/2) / math.Sqrt(2*math.Pi) }

// The slopes and efficiencies of Sections 10.7 and 10.9.
func TestSlopes(t *testing.T) {
	for _, c := range []struct {
		name             string
		f                func(float64) float64
		end              float64
		mean, sign, w    float64
		signE, wilcoxonE float64
	}{
		{"normal", normal, 60, 1, 0.7979, 0.9772, 2 / math.Pi, 3 / math.Pi},
		{"logistic", func(x float64) float64 { return 1 / math.Pow(2*math.Cosh(x/2), 2) }, 60,
			0.5513, 0.5, 0.5774, math.Pi * math.Pi / 12, math.Pi * math.Pi / 9},
		{"Laplace", func(x float64) float64 { return math.Exp(-x) / 2 }, 60, 0.7071, 1, 0.8660, 2, 1.5},
		{"uniform", func(float64) float64 { return 0.5 }, 1, 1.7321, 1, 1.7321, 1. / 3, 1},
	} {
		m, s, w := Slopes(c.f, c.end)
		near(t, c.name+" t test", m, c.mean, four)
		near(t, c.name+" sign test", s, c.sign, four)
		near(t, c.name+" Wilcoxon", w, c.w, four)
		near(t, c.name+" efficiency of the sign test", s*s/m/m, c.signE, 1e-5)
		near(t, c.name+" efficiency of Wilcoxon's test", w*w/m/m, c.wilcoxonE, 1e-5)
	}
	_, s, w := Slopes(func(x float64) float64 {
		return 2 / (math.Pi * math.Sqrt(3) * math.Pow(1+x*x/3, 2))
	}, 200)
	near(t, "t law, sign test", s, 0.735, 0.0005)
	near(t, "t law, Wilcoxon", w, 0.796, 0.0005)
}

// The sample sizes of Section 10.10.
func TestSampleSize(t *testing.T) {
	m, s, w := Slopes(normal, 60)
	near(t, "t test", SampleSize(m, 0.2, 0.05, 0.8), 154.6, 0.05)
	near(t, "Wilcoxon", SampleSize(w, 0.2, 0.05, 0.8), 161.9, 0.05)
	near(t, "sign test", SampleSize(s, 0.2, 0.05, 0.8), 242.8, 0.05)
}

func drawNormal(r *rand.Rand) float64 { return r.NormFloat64() }

func logNormal(x, t float64) float64 { return x*t - t*t/2 }

// The table of Section 10.10: the sign test for 100 normal values.
func TestWeightedSign(t *testing.T) {
	k := NewCoin(100, 0.05).K
	reject := func(x []float64) bool {
		s := 0
		for _, v := range x {
			if v > 0 {
				s++
			}
		}
		return s >= k
	}
	for _, c := range []struct{ h, power, se, trueSE, exact, limit float64 }{
		{1, 0.180, 0.008, 0.0078, 0.1825, 0.1985},
		{2, 0.451, 0.040, 0.0503, 0.4559, 0.4804},
		{3, 0.695, 0.137, 0.6361, 0.7522, 0.7730},
	} {
		p, se := Weighted(rand.New(rand.NewPCG(10, 1)), drawNormal, logNormal, reject, 100, 20000, c.h)
		near(t, "estimate", p, c.power, 0.0005)
		near(t, "estimated standard error", se, c.se, 0.0005)
		exact := Tail(100, k, Phi(c.h/10))
		near(t, "exact", exact, c.exact, four)
		// The mean of the squares of weight times test is exp(h^2) times the power at 2h.
		square := math.Exp(c.h*c.h) * Tail(100, k, Phi(2*c.h/10))
		near(t, "true standard error", math.Sqrt((square-exact*exact)/20000), c.trueSE, four)
		near(t, "limit", LimitPower(math.Sqrt(2/math.Pi), c.h, 0.05), c.limit, four)
	}
}

// The solution of the exercise on weights for the signed-rank test.
func TestWeightedSignedRank(t *testing.T) {
	for _, c := range []struct {
		n, w                 int
		size, p1, s1, p2, s2 float64
	}{
		{10, 45, 0.0420, 0.206, 0.004, 0.545, 0.028},
		{20, 150, 0.0487, 0.238, 0.004, 0.593, 0.018},
		{40, 534, 0.0486, 0.243, 0.004, 0.593, 0.020},
	} {
		w, size := SignedRankCritical(c.n, 0.05)
		if w != c.w {
			t.Errorf("n = %d: critical value %d, want %d", c.n, w, c.w)
		}
		near(t, "size", size, c.size, four)
		reject := func(x []float64) bool { return SignedRank(x) >= w }
		p, se := Weighted(rand.New(rand.NewPCG(10, 1)), drawNormal, logNormal, reject, c.n, 100000, 1)
		near(t, "estimate for h = 1", p, c.p1, 0.0005)
		near(t, "standard error for h = 1", se, c.s1, 0.0005)
		p, se = Weighted(rand.New(rand.NewPCG(10, 1)), drawNormal, logNormal, reject, c.n, 100000, 2)
		near(t, "estimate for h = 2", p, c.p2, 0.0005)
		near(t, "standard error for h = 2", se, c.s2, 0.0005)
	}
	near(t, "limit for h = 1", LimitPower(math.Sqrt(3/math.Pi), 1, 0.05), 0.2522, four)
	near(t, "limit for h = 2", LimitPower(math.Sqrt(3/math.Pi), 2, 0.05), 0.6216, four)
}
