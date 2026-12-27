package local

import (
	"math"
	"math/rand/v2"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.6f, want %.6f", name, got, want)
	}
}

func TestNumbers(t *testing.T) {
	for _, n := range []int{25, 100, 400, 2500, 10000} {
		c := NewCoin(n, 0.05)
		p := 0.5 + 1/math.Sqrt(float64(n))
		t.Logf("n=%d K=%d size=%.4f gamma=%.4f nonrand(.6)=%.4f rand(.6)=%.4f moving nonrand=%.4f rand=%.4f", n, c.K, Tail(n, c.K, 0.5), c.Gamma, Tail(n, c.K, .6), c.Power(.6), Tail(n, c.K, p), c.Power(p))
	}
	for _, n := range []int{25, 100, 400} {
		c := NewCoin(n, 0.05)
		for _, h := range []float64{0.5, 1, 1.5} {
			t.Logf("n=%d h=%g %.4f lim %.4f", n, h, c.Power(0.5+h/math.Sqrt(float64(n))), LimitPower(2, h, 0.05))
		}
	}
	m, v := 0.0, 0.0
	for s := 0; s <= 100; s++ {
		l := float64(s)*math.Log(1.2) + float64(100-s)*math.Log(0.8)
		q := binomial(100, s, 0.5)
		m += q * l
		v += q * l * l
	}
	t.Logf("log ratio %.4f %.4f", m, math.Sqrt(v-m*m))
	fs := map[string]func(float64) float64{
		"normal":   func(x float64) float64 { return math.Exp(-x*x/2) / math.Sqrt(2*math.Pi) },
		"logistic": func(x float64) float64 { return 1 / math.Pow(2*math.Cosh(x/2), 2) },
		"laplace":  func(x float64) float64 { return math.Exp(-x) / 2 },
		"uniform":  func(x float64) float64 { return 0.5 },
		"t3":       func(x float64) float64 { return 2 / (math.Pi * math.Sqrt(3) * math.Pow(1+x*x/3, 2)) },
	}
	for k, f := range fs {
		end := 60.0
		if k == "uniform" {
			end = 1
		}
		if k == "t3" {
			end = 20000
		}
		a, b, c := Slopes(f, end)
		t.Logf("%s slopes %.4f %.4f %.4f eff %.4f %.4f sizes %.2f %.2f %.2f", k, a, b, c, b*b/a/a, c*c/a/a, SampleSize(a, .2, .05, .8), SampleSize(b, .2, .05, .8), SampleSize(c, .2, .05, .8))
	}
	draw := func(r *rand.Rand) float64 { return r.NormFloat64() }
	lr := func(x, t float64) float64 { return x*t - t*t/2 }
	for _, h := range []float64{1, 2, 3} {
		rng := rand.New(rand.NewPCG(10, 1))
		sg := NewCoin(100, 0.05)
		p, se := Weighted(rng, draw, lr, func(x []float64) bool {
			k := 0
			for _, v := range x {
				if v > 0 {
					k++
				}
			}
			return k >= sg.K
		}, 100, 20000, h)
		t.Logf("sign n=100 h=%g est %.4f se %.4f exact %.4f limit %.4f", h, p, se, Tail(100, sg.K, Phi(h/10)), LimitPower(2/math.Sqrt(2*math.Pi), h, .05))
	}
	for _, n := range []int{10, 20, 40} {
		w, size := SignedRankCritical(n, .05)
		for _, h := range []float64{0, 1, 2} {
			rng := rand.New(rand.NewPCG(10, 1))
			p, se := Weighted(rng, draw, lr, func(x []float64) bool { return SignedRank(x) >= w }, n, 100000, h)
			t.Logf("wilcoxon n=%d w=%d size=%.4f h=%g est %.4f se %.4f limit %.4f", n, w, size, h, p, se, LimitPower(math.Sqrt(3/math.Pi), h, .05))
		}
	}
	for _, n := range []int{20, 200} {
		_ = n
	}
}
