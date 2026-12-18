package weakconv

import (
	"math"
	"math/rand/v2"
	"testing"
)

func newRNG(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func TestBinomialMeans(t *testing.T) {
	for _, n := range []int{5, 20, 100, 1000} {
		l := StdBinomial(n, 0.3)
		tot := l.Mean(func(float64) float64 { return 1 })
		if math.Abs(tot-1) > 1e-9 {
			t.Fatal("masses do not add to 1")
		}
		c := l.Mean(math.Cos)
		G := l.CDF()
		t.Logf("n=%d: E cos %.4f  G(0) %.4f  G(1) %.4f  atoms near 0: %.4f %.4f", n, c, G(0), G(1), l.X[int(0.3*float64(n))], l.X[int(0.3*float64(n))+1])
	}
	t.Logf("limits: E cos Z %.4f  Phi(0) %.4f  Phi(1) %.4f", math.Exp(-0.5), Phi(0), Phi(1))
}

func TestMapping(t *testing.T) {
	for _, n := range []int{10, 100, 1000} {
		l := StdBinomial(n, 0.3)
		a := l.Mean(func(x float64) float64 {
			if x*x <= 1 {
				return 1
			}
			return 0
		})
		b := l.Mean(func(x float64) float64 {
			if x*x <= 3.8415 {
				return 1
			}
			return 0
		})
		m := l.Mean(math.Abs)
		v := l.Mean(func(x float64) float64 { return x * x })
		t.Logf("n=%d: P(X^2<=1) %.4f  P(X^2<=3.8415) %.4f  E|X| %.4f  E X^2 %.4f", n, a, b, m, v)
	}
	t.Logf("limits: %.4f %.4f %.4f", Phi(1)-Phi(-1), Phi(1.95997)-Phi(-1.95997), math.Sqrt(2/math.Pi))
}

func TestDistances(t *testing.T) {
	for _, p := range []float64{0.5, 0.3, 0.1} {
		for _, n := range []int{10, 100, 1000, 10000} {
			l := StdBinomial(n, p)
			k := KolmogorovDistance(l, Phi)
			lv := LevyDistance(Phi, l.CDF(), LatticePoints(l))
			if lv > k+1e-12 {
				t.Fatal("Levy above Kolmogorov")
			}
			t.Logf("p=%.1f n=%5d: Kolmogorov %.5f (x sqrt n %.4f)  Levy %.5f (x sqrt n %.4f)", p, n, k, k*math.Sqrt(float64(n)), lv, lv*math.Sqrt(float64(n)))
		}
	}
}

func TestLevyShifts(t *testing.T) {
	step := func(a float64) CDF {
		return func(x float64) float64 {
			if x >= a {
				return 1
			}
			return 0
		}
	}
	for _, a := range []float64{0.3, 0.05, 2} {
		xs := Grid(-3, 3, 60000)
		xs = append(xs, a, a-1e-9, -1e-9, 0)
		d := LevyDistance(step(0), step(a), xs)
		want := math.Min(a, 1)
		t.Logf("delta_0 against delta_%g: Levy %.6f", a, d)
		if math.Abs(d-want) > 1e-4 {
			t.Fatal("shift of point masses")
		}
	}
	for _, a := range []float64{0.5, 1} {
		G := func(x float64) float64 { return Phi(x - a) }
		d := LevyDistance(Phi, G, Grid(-10, 10, 40000))
		k := 0.0
		for _, x := range Grid(-10, 10, 40000) {
			k = max(k, math.Abs(Phi(x)-G(x)))
		}
		t.Logf("N(0,1) against N(%g,1): Levy %.4f  Kolmogorov %.4f", a, d, k)
		if d > a {
			t.Fatal("Levy above the shift")
		}
	}
}

func TestSkorokhod(t *testing.T) {
	for _, n := range []int{10, 100, 1000} {
		l := StdBinomial(n, 0.3)
		w := Wasserstein(Phi, l.CDF(), -12, 12, 400000)
		t.Logf("n=%d: E|X_n - X| %.4f (x sqrt n %.3f)  quantiles at 0.1 0.5 0.9: %.4f %.4f %.4f", n, w, w*math.Sqrt(float64(n)), l.Quantile(0.1), l.Quantile(0.5), l.Quantile(0.9))
	}
	t.Logf("normal quantiles: %.4f %.4f %.4f", -1.28155, 0.0, 1.28155)
}

func TestT(t *testing.T) {
	for _, n := range []int{5, 30, 200} {
		f := TTail(newRNG(7), n, 100000, 1.96)
		t.Logf("n=%d: P(|T|>1.96) simulated %.4f, Student %.4f", n, f, StudentTail(n-1, 1.96))
	}
	t.Logf("normal: %.4f", 2*(1-Phi(1.96)))
}
