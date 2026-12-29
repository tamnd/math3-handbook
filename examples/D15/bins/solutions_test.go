package bins

import (
	"math"
	"math/big"
	"testing"
)

// The numbers of the text and of the solutions that the other tests do not pin.
func TestSolutions(t *testing.T) {
	// ex:bins-max-load-thousand: the tails of Bin(1000, 1/1000)
	tails := UpperTails(BinomPMF(1000, big.NewRat(1, 1000)))
	rel(t, "P(X >= 5)", F(tails[5]), 0.00363688)
	rel(t, "P(X >= 6)", F(tails[6]), 0.00058807)
	near(t, "P(X >= 7)", F(tails[7]), 8.197e-5, 5e-9)

	// ex:bins-million: the two error bounds
	l := math.Log(1e6)
	near(t, "700 ln^4 n/n^2", 700*math.Pow(l, 4)/1e12, 2.55e-5, 5e-8)
	near(t, "(4 + 648 ln^4 n)/n^2", (4+648*math.Pow(l, 4))/1e12, 2.36e-5, 5e-8)

	// pit:bins-coupon-mean: the die
	near(t, "die P(T > 14)", F(CouponTail(6, 14)), 0.417155, 5e-7)

	// exr:bins-thousand-coins and exr:bins-pairs and exr:bins-heavy
	near(t, "phi(1/5)", 1.2*math.Log(1.2)-0.2, 0.0187859, 5e-8)
	near(t, "253/365", 253.0/365, 0.693, 5e-4)
	near(t, "12 ln 2 - 1", 12*math.Ln2-1, 7.318, 5e-4)

	// cor:bins-max-load-lower and exr:bins-lower-constants, part 4: the first n of each interval with a fixed k,
	// and rho(n) = n/(e ln 2n) there; n = 443 is where the condition starts to hold for k = 4
	for _, c := range []struct {
		n   float64
		k   int
		ok  bool
		rho float64
		tol float64
	}{{94, 4, false, 6.604, 5e-4}, {5504, 5, true, 217.57, 5e-3}, {332106, 6, true, 9113.2, 0.05}, {24128092, 7, true, 501707.6, 0.05}} {
		k, _, b := LowerK(c.n)
		wantInt(t, "k", k, c.k)
		if b != c.ok {
			t.Errorf("n=%g: condition %v, want %v", c.n, b, c.ok)
		}
		if k0, _, _ := LowerK(c.n - 1); k0 != c.k-1 {
			t.Errorf("n=%g: k = %d one step before, want %d", c.n-1, k0, c.k-1)
		}
		near(t, "rho", Rho(c.n), c.rho, c.tol)
	}
	near(t, "rho(443)", Rho(443), 24.013, 5e-4)
	if k, _, b := LowerK(442); k != 4 || b {
		t.Errorf("n = 442: k=%d b=%v, want 4 false", k, b)
	}
	// exr:bins-lower-constants, parts 2 and 3, at ell = 3
	x := math.Exp(3) / 3
	near(t, "x at ell = 3", x, 6.695, 5e-4)
	if 1/x > 0.15 {
		t.Errorf("1/x = %g above 0.15", 1/x)
	}
	near(t, "x(1 + ln 3)", x*(1+math.Log(3)), 14.05, 5e-3)
	near(t, "2.225 + ln 2", 2.225+math.Ln2, 2.918, 5e-4)
	near(t, "derivative bound", x*(2.0/3)*(1+math.Log(3)), 9.37, 5e-3)

	// exr:bins-compute: the rare run with load 13 for n = 10^6 and one choice
	n := 1e6
	p := 1 / n
	tail := 0.0
	for k := 13; k <= 60; k++ {
		lg1, _ := math.Lgamma(n + 1)
		lg2, _ := math.Lgamma(float64(k) + 1)
		lg3, _ := math.Lgamma(n - float64(k) + 1)
		tail += math.Exp(lg1 - lg2 - lg3 + float64(k)*math.Log(p) + (n-float64(k))*math.Log1p(-p))
	}
	near(t, "P(X_j >= 13)", tail, 6.36e-11, 5e-13)
	near(t, "100 runs", 1-math.Pow(1-n*tail, 100), 0.0063, 5e-5)
}
