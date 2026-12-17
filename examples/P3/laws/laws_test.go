package laws

import (
	"math"
	"math/rand/v2"
	"testing"
)

func newRNG(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

// within fails the test when got is more than k standard errors from want.
func within(t *testing.T, name string, got, want, se, k float64) {
	t.Helper()
	if math.Abs(got-want) > k*se {
		t.Fatalf("%s: %.5f, want %.5f within %.1f standard errors (%.5f)", name, got, want, k, se)
	}
}

func TestThreeModels(t *testing.T) {
	pat := []int{1, -1, 0} // a head first and a tail third
	if CylinderProb(pat) != 0.25 || DigitSetLength(pat) != 0.25 {
		t.Fatalf("product %v, digits %v, want 1/4", CylinderProb(pat), DigitSetLength(pat))
	}
	rng := newRNG(1)
	n := 100000
	hit, even := 0, 0
	for range n {
		b := Toss(rng, 64)
		if b[0] == 1 && b[2] == 0 {
			hit++
		}
		if e, ok := FirstHeadEven(b); ok && e {
			even++
		}
	}
	p1, p2 := float64(hit)/float64(n), float64(even)/float64(n)
	within(t, "H?T frequency", p1, 0.25, math.Sqrt(0.25*0.75/float64(n)), 4)
	within(t, "first head even", p2, 1.0/3, math.Sqrt(2.0/9/float64(n)), 4)
	L := FirstHeadEvenLength(60)
	if math.Abs(L-1.0/3) > 1e-15 {
		t.Fatalf("length %v, want 1/3", L)
	}
	t.Logf("H?T: product %.4f, digits %.4f, simulation %.5f; first head even: digits %.6f, simulation %.5f (n = %d)",
		CylinderProb(pat), DigitSetLength(pat), p1, L, p2, n)
}

func TestDiscreteQuantile(t *testing.T) {
	d, err := NewDiscrete([]float64{0, 1, 2, 3}, []float64{1.0 / 8, 3.0 / 8, 3.0 / 8, 1.0 / 8})
	if err != nil {
		t.Fatal(err)
	}
	for k := 1; k < 1000; k++ {
		u := float64(k) / 1000
		for j := -10; j <= 40; j++ {
			x := float64(j) / 10
			if (d.Quantile(u) <= x) != (u <= d.CDF(x)) {
				t.Fatalf("switching rule fails at u = %v, x = %v", u, x)
			}
		}
	}
	if d.Quantile(0.125) != 0 || d.Quantile(0.126) != 1 || d.Quantile(0.5) != 1 || d.Quantile(0.875) != 2 {
		t.Fatal("quantiles at the jumps")
	}
	rng := newRNG(2)
	n := 100000
	xs := make([]float64, n)
	big := 0
	for i := range xs {
		xs[i] = Sample(rng, d.Quantile)
		if xs[i] >= 2 {
			big++
		}
	}
	m, v := MeanVar(xs)
	within(t, "mean", m, 1.5, math.Sqrt(0.75/float64(n)), 4)
	within(t, "P(X >= 2)", float64(big)/float64(n), 0.5, math.Sqrt(0.25/float64(n)), 4)
	t.Logf("heads in three tosses: mean %.4f (1.5), variance %.4f (0.75), P(X >= 2) %.4f (0.5)", m, v, float64(big)/float64(n))
	if _, err := NewDiscrete([]float64{0, 1}, []float64{0.5, 0.6}); err == nil {
		t.Fatal("accepted a law with sum 1.1")
	}
}

func TestExponentialBisect(t *testing.T) {
	F := func(x float64) float64 { return 1 - math.Exp(-max(x, 0)) }
	for k := 1; k < 100; k++ {
		u := float64(k) / 100
		got := QuantileBisect(F, u, -1, 50, 1e-12)
		if math.Abs(got+math.Log1p(-u)) > 1e-11 {
			t.Fatalf("u = %v: %v, want %v", u, got, -math.Log1p(-u))
		}
	}
	rng := newRNG(3)
	n := 100000
	xs := make([]float64, n)
	tail := 0
	for i := range xs {
		xs[i] = Sample(rng, func(u float64) float64 { return QuantileBisect(F, u, -1, 50, 1e-12) })
		if xs[i] > 2 {
			tail++
		}
	}
	m, _ := MeanVar(xs)
	p := float64(tail) / float64(n)
	e2 := math.Exp(-2)
	within(t, "mean", m, 1, 1/math.Sqrt(float64(n)), 4)
	within(t, "P(X > 2)", p, e2, math.Sqrt(e2*(1-e2)/float64(n)), 4)
	t.Logf("exponential by bisection: mean %.4f (1), P(X > 2) %.4f (%.4f)", m, p, e2)
}

func TestCantorCDF(t *testing.T) {
	cases := []struct {
		p, q int64
		want float64
	}{{1, 4, 1.0 / 3}, {1, 3, 0.5}, {2, 3, 0.5}, {3, 4, 2.0 / 3}, {1, 10, 0.2}, {1, 9, 0.25}, {0, 1, 0}}
	for _, c := range cases {
		got := CantorCDFRat(c.p, c.q, 50)
		if math.Abs(got-c.want) > 1e-14 {
			t.Fatalf("F(%d/%d) = %v, want %v", c.p, c.q, got, c.want)
		}
	}
	for k := 1; k < 997; k++ {
		a, b := CantorCDF(float64(k)/997, 20), CantorCDFRat(int64(k), 997, 20)
		if math.Abs(a-b) > 1e-6 {
			t.Fatalf("x = %d/997: float %v, exact %v", k, a, b)
		}
	}
	t.Logf("F(1/4) = %.6f, F(3/4) = %.6f, F(1/10) = %.6f", CantorCDFRat(1, 4, 50), CantorCDFRat(3, 4, 50), CantorCDFRat(1, 10, 50))
}

func TestCantorSample(t *testing.T) {
	rng := newRNG(4)
	for _, n := range []int{100, 1000, 10000, 100000} {
		xs := make([]float64, n)
		for i := range xs {
			xs[i] = CantorSample(rng, 30)
			if xs[i] > 1.0/3 && xs[i] < 2.0/3 {
				t.Fatalf("a sample %v in the removed middle third", xs[i])
			}
		}
		m, v := MeanVar(xs)
		within(t, "Cantor mean", m, 0.5, math.Sqrt(0.125/float64(n)), 4)
		d := SupDistance(xs, func(x float64) float64 { return CantorCDF(x, 30) })
		if math.Sqrt(float64(n))*d > 2 {
			t.Fatalf("n = %d: sqrt(n) D_n = %.3f is too large", n, math.Sqrt(float64(n))*d)
		}
		t.Logf("Cantor law, n = %6d: mean %.4f (0.5), variance %.4f (0.125), D_n %.4f, sqrt(n) D_n %.3f",
			n, m, v, d, math.Sqrt(float64(n))*d)
	}
}

func TestMix(t *testing.T) {
	pts := []struct{ x, want float64 }{{0.999999, 0.2}, {1, 0.5}, {2, 0.7}, {2.25, 0.8}, {2.5, 0.85}, {3, 1}}
	for _, c := range pts {
		if math.Abs(MixCDF(c.x, 50)-c.want) > 1e-5 {
			t.Fatalf("F(%v) = %v, want %v", c.x, MixCDF(c.x, 50), c.want)
		}
	}
	rng := newRNG(5)
	n := 20000
	xs := make([]float64, n)
	atom, mid := 0, 0
	for i := range xs {
		xs[i] = MixSample(rng, 1e-10)
		if math.Abs(xs[i]-1) < 1e-9 {
			atom++
		}
		if xs[i] > 2+1.0/3 && xs[i] < 2+2.0/3 {
			mid++
		}
	}
	m, v := MeanVar(xs)
	within(t, "mean", m, 1.45, math.Sqrt(0.6433/float64(n)), 4)
	within(t, "P(X = 1)", float64(atom)/float64(n), 0.3, math.Sqrt(0.21/float64(n)), 4)
	if mid != 0 {
		t.Fatalf("%d samples in (7/3, 8/3), where F is flat", mid)
	}
	t.Logf("mixed law: mean %.4f (1.45), variance %.4f (0.6433), P(X = 1) %.4f (0.3), n = %d", m, v, float64(atom)/float64(n), n)
}

func TestSplit(t *testing.T) {
	s := Split(11.0/16, 2, 2) // 0.1011 in base 2
	if s[0] != 0.75 || s[1] != 0.25 {
		t.Fatalf("Split(11/16) = %v, want [0.75 0.25]", s)
	}
	rng := newRNG(6)
	n := 100000
	var sv, sw, svw, both float64
	for range n {
		p := Split(rng.Float64(), 2, 26)
		v, w := p[0], p[1]
		sv += v
		sw += w
		svw += v * w
		if v <= 0.5 && w <= 0.5 {
			both++
		}
	}
	N := float64(n)
	mv, mw := sv/N, sw/N
	cov := svw/N - mv*mw
	corr := cov / (1.0 / 12)
	within(t, "mean V", mv, 0.5, math.Sqrt(1.0/12/N), 4)
	within(t, "mean W", mw, 0.5, math.Sqrt(1.0/12/N), 4)
	within(t, "P(V, W <= 1/2)", both/N, 0.25, math.Sqrt(0.1875/N), 4)
	within(t, "correlation", corr, 0, 1/math.Sqrt(N), 4)
	t.Logf("split: means %.4f %.4f, P(V <= 1/2, W <= 1/2) %.4f (0.25), correlation %.4f", mv, mw, both/N, corr)
}

// TestCantorCoarse is the compute exercise of Chapter 1: with k tosses the
// sampler draws a discrete law with 2^k atoms, whose distribution function is
// 2^{-k} from the Cantor function just after each atom. So D_n tends to 2^{-k}
// and not to 0.
func TestCantorCoarse(t *testing.T) {
	rng := newRNG(7)
	n := 100000
	for _, k := range []int{3, 5, 8, 30} {
		xs := make([]float64, n)
		for i := range xs {
			xs[i] = CantorSample(rng, k)
		}
		m, v := MeanVar(xs)
		d := SupDistance(xs, func(x float64) float64 { return CantorCDF(x, 40) })
		bias := math.Ldexp(1, -k)
		if math.Abs(d-bias) > 3/math.Sqrt(float64(n)) {
			t.Fatalf("k = %d: D_n = %.4f, want about 2^-k = %.4f", k, d, bias)
		}
		t.Logf("k = %2d: mean %.4f, variance %.4f, D_n %.4f, 2^-k %.4f", k, m, v, d, bias)
	}
}
