package impsamp

import (
	"math"
	"math/rand/v2"
	"testing"
)

// The shifted estimator of P(Z > 5) from 10^5 draws lies within 5 standard errors of the exact value. For a
// normal error the chance of a larger deviation is 5.7e-7.
func TestShiftedTail(t *testing.T) {
	p := NormalTail(5)
	w := ShiftedTail(5, 5, 100000, rand.New(rand.NewPCG(11, 4)))
	if math.Abs(w.Mean()-p) > 5*w.StdErr() {
		t.Fatalf("estimate %v, standard error %v, exact %v", w.Mean(), w.StdErr(), p)
	}
	// The sample variance agrees with the exact variance e^25 P(Z > 10) - p^2 to 10 percent.
	v := ShiftedSecondMoment(5, 5) - p*p
	if math.Abs(w.Var()/v-1) > 0.1 {
		t.Fatalf("sample variance %v, exact %v", w.Var(), v)
	}
}

// The exponential proposal: the closed form of the second moment agrees with numerical quadrature.
func TestExpSecondMoment(t *testing.T) {
	a, lam := 5.0, 5.0
	h := 1e-4
	s := 0.0
	for i := range 200000 {
		x := a + (float64(i)+0.5)*h
		g := NormalPdf(x) / (lam * math.Exp(-lam*(x-a)))
		s += g * g * lam * math.Exp(-lam*(x-a)) * h
	}
	if m := ExpSecondMoment(a, lam); math.Abs(s/m-1) > 1e-6 {
		t.Fatalf("quadrature %v, closed form %v", s, m)
	}
}

// The ruin probability of the Gaussian walk with increments N(-1/2, 1) at u = 3: Siegmund's estimator from
// 10^5 runs and the crude estimator from 10^6 walks of 400 steps agree within 5 combined standard errors.
// After 400 steps the walk is near -200, and a later passage of u has a chance below e^(-150).
func TestSiegmundGauss(t *testing.T) {
	mu, u, gamma := 0.5, 3.0, 1.0
	r := rand.New(rand.NewPCG(21, 8))
	var sum, sum2 float64
	n := 100000
	for range n {
		y := Siegmund(u, gamma, func() float64 { return mu + r.NormFloat64() })
		if y > math.Exp(-gamma*u) {
			t.Fatalf("a term %v is above e^(-gamma u)", y)
		}
		sum += y
		sum2 += y * y
	}
	m := sum / float64(n)
	se := math.Sqrt((sum2/float64(n) - m*m) / float64(n))
	c := CrudeRuin(u, 400, 1000000, func() float64 { return -mu + r.NormFloat64() })
	d := math.Abs(m - c.Mean())
	if d > 5*math.Hypot(se, c.StdErr()) {
		t.Fatalf("Siegmund %v +- %v, crude %v +- %v", m, se, c.Mean(), c.StdErr())
	}
}

// For increments uniform on [-1.2, 1]: gamma solves E e^(gamma X) = 1, and every term of Siegmund's estimator
// lies in [e^(-gamma (u + 1)), e^(-gamma u)].
func TestSiegmundUniform(t *testing.T) {
	g := UniformGamma(1.2, 1)
	if m := (math.Exp(g) - math.Exp(-1.2*g)) / (2.2 * g); math.Abs(m-1) > 1e-12 {
		t.Fatalf("E e^(gamma X) = %v", m)
	}
	r := rand.New(rand.NewPCG(5, 5))
	u := 10.0
	for range 10000 {
		y := Siegmund(u, g, func() float64 { return UniformTilted(1.2, 1, g, r) })
		if y > math.Exp(-g*u) || y < math.Exp(-g*(u+1)) {
			t.Fatalf("a term %v is outside the bounds", y)
		}
	}
}

// The balance heuristic is unbiased: the integral of x^2 phi(x) is 1. The mean of 2000 seeded estimates, each
// from 20 draws of N(-3/2, 1) and 20 draws of N(3/2, 1), lies within 5 standard errors of 1. Each term of
// the estimate is bounded, so the normal approximation to the mean of the 2000 estimates is good.
func TestBalanceUnbiased(t *testing.T) {
	qs := []Density{Normal(-1.5, 1), Normal(1.5, 1)}
	g := func(x float64) float64 { return x * x * NormalPdf(x) }
	var sum, sum2 float64
	m := 2000
	for seed := range uint64(m) {
		e := Balance([]int{20, 20}, qs, g, rand.New(rand.NewPCG(seed, 9)))
		sum += e
		sum2 += e * e
	}
	mean := sum / float64(m)
	se := math.Sqrt((sum2/float64(m) - mean*mean) / float64(m))
	if math.Abs(mean-1) > 5*se {
		t.Fatalf("mean %v, standard error %v", mean, se)
	}
}

// The tilted estimator of P(S_100 >= 80) for fair coins: the exact second moment is at most e^(-n I(a)) p, as
// in the proof of the bound of P3, and the estimate from 10^4 runs is within 5 standard errors of the exact tail.
func TestTiltedCoins(t *testing.T) {
	n, k, p, a := 100, 80, 0.5, 0.8
	tail := BinomialTail(n, k, p)
	m2 := TiltedSecondMoment(n, k, p, a)
	if m2 > math.Exp(-float64(n)*CoinRate(a, p))*tail*(1+1e-12) {
		t.Fatalf("second moment %v above the bound", m2)
	}
	w := TiltedCoins(n, k, p, a, 10000, rand.New(rand.NewPCG(3, 1)))
	if math.Abs(w.Mean()-tail) > 5*w.StdErr() {
		t.Fatalf("estimate %v +- %v, exact %v", w.Mean(), w.StdErr(), tail)
	}
}

func TestESS(t *testing.T) {
	if e := ESS([]float64{1, 1, 1, 1}); math.Abs(e-4) > 1e-12 {
		t.Fatalf("ESS %v", e)
	}
	if e := ESS([]float64{3, 0, 0, 0}); math.Abs(e-1) > 1e-12 {
		t.Fatalf("ESS %v", e)
	}
	if e := ESS([]float64{1, 2, 3, 4}); math.Abs(e-10.0/3) > 1e-12 {
		t.Fatalf("ESS %v", e)
	}
}

// The best shift for a = 5 makes the derivative of the second moment vanish.
func TestBestShift(t *testing.T) {
	mu := BestShift(5)
	h := 1e-5
	d := (math.Log(ShiftedSecondMoment(5, mu+h)) - math.Log(ShiftedSecondMoment(5, mu-h))) / (2 * h)
	if math.Abs(d) > 1e-6 {
		t.Fatalf("mu %v, derivative of the log %v", mu, d)
	}
}
