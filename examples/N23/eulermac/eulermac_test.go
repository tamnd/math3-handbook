package eulermac

import (
	"math"
	"math/big"
	"math/cmplx"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.16g, want %.16g within %.1e", name, got, want, tol)
	}
}

func TestBernoulli(t *testing.T) {
	b := Bernoulli(30)
	for n, want := range map[int]string{1: "-1/2", 2: "1/6", 3: "0/1", 4: "-1/30", 12: "-691/2730", 30: "8615841276005/14322"} {
		if b[n].String() != want {
			t.Errorf("B_%d = %s, want %s", n, b[n], want)
		}
	}
}

// The sum of 1/k from 100 to 200, and the sum of the first 100 square roots.
func TestCorrected(t *testing.T) {
	f := func(x float64) float64 { return 1 / x }
	d1 := func(x float64) float64 { return -1 / (x * x) }
	d3 := func(x float64) float64 { return -6 / (x * x * x * x) }
	got, bound := Corrected(f, math.Ln2, []func(float64) float64{d1, d3}, 100, 200)
	direct := 0.0
	for k := 200; k >= 100; k-- {
		direct += f(float64(k))
	}
	near(t, "sum of 1/k", got, direct, bound)
	near(t, "bound", bound, 7.8125e-11, 1e-20)
	g1 := func(x float64) float64 { return 0.5 / math.Sqrt(x) }
	g3 := func(x float64) float64 { return 0.375 * math.Pow(x, -2.5) }
	got, bound = Corrected(math.Sqrt, 2.0/3*(1000-1000.0/125), []func(float64) float64{g1, g3}, 4, 100)
	near(t, "square roots", got+1+math.Sqrt2+math.Sqrt(3), 671.4629471031477, bound)
}

// The table of Example ex:eums-zeta-half and the values in the exercises.
func TestZetaApprox(t *testing.T) {
	const half = -1.460354508809587
	for m, want := range []float64{1.3e-3, 8.2e-7, 3.1e-9, 2.8e-11, 4.4e-13, 1.1e-14} {
		z, bound := ZetaApprox(0.5, 10, m)
		near(t, "bound", bound/want, 1, 0.05)
		near(t, "zeta(1/2)", real(z), half, bound+4e-15)
	}
	z, bound := ZetaApprox(-0.5, 4, 1)
	near(t, "zeta(-1/2)", real(z), -0.2078862249773546, bound)
	near(t, "bound", bound, 1.0/(1920*32), 1e-18)
	for _, c := range []struct{ t, abs, tol float64 }{
		{14.1, 0.0274632, 1e-7}, {14.134725, 1.24e-7, 1e-9}, {14.17, 0.0280588, 1e-7},
	} {
		z, bound := ZetaApprox(complex(0.5, c.t), 10, 5)
		near(t, "abs Z_5", cmplx.Abs(z), c.abs, c.tol)
		if bound > 3.3e-8 {
			t.Errorf("bound %.2e at t = %g", bound, c.t)
		}
	}
}

func TestZeta(t *testing.T) {
	for _, c := range []struct {
		s, want complex128
	}{
		{2, complex(math.Pi*math.Pi/6, 0)},
		{0.5, -1.460354508809587},
		{3, 1.202056903159594},
		{complex(0.5, 14.134725141734694), 0},
	} {
		z, bound := Zeta(c.s, 1e-13, 10)
		if bound > 1e-13 || cmplx.Abs(z-c.want) > 2e-13 {
			t.Errorf("zeta(%v) = %v with bound %.1e, want %v", c.s, z, bound, c.want)
		}
	}
	// A large height with few corrections: N is doubled until the bound holds.
	a, _ := Zeta(complex(0.5, 1000), 1e-9, 4)
	b, _ := Zeta(complex(0.5, 1000), 1e-9, 20)
	near(t, "zeta at height 1000", cmplx.Abs(a-b), 0, 1e-9)
}

func TestLogGamma(t *testing.T) {
	for n, f := 1, 1.0; n <= 20; n++ {
		w, bound := LogGamma(complex(float64(n), 0))
		near(t, "Log Gamma", real(w), math.Log(f), 1e-13+bound)
		f *= float64(n)
	}
	// Example ex:eums-critical-line: the size on the critical line.
	w, bound := LogGamma(complex(0.5, 20))
	near(t, "ln abs Gamma(1/2 + 20i)", real(w), 0.5*math.Log(math.Pi/math.Cosh(20*math.Pi)), 1e-12+bound)
	// The imaginary part is far outside (-pi, pi], so this is not the
	// principal logarithm. The main part is t ln t - t.
	near(t, "Im Log Gamma(1/2 + 20i)", imag(w), 20*math.Log(20)-20, 0.01)
	// The recursion holds with principal logarithms, also for Re z < 0.
	z := complex(-3.3, 0.2)
	u, _ := LogGamma(z)
	v, _ := LogGamma(z + 1)
	near(t, "recursion", cmplx.Abs(v-u-cmplx.Log(z)), 0, 1e-12)
}

const prec = 220 // bits, about 66 digits

// atanhInv returns the sum of s^k / ((2k+1) q^(2k+1)), so artanh(1/q) for
// s = 1 and arctan(1/q) for s = -1.
func atanhInv(q, s int64) *big.Float {
	sum := new(big.Rat)
	p := big.NewInt(q)
	sign := int64(1)
	for k := int64(0); p.BitLen() < prec+8; k++ {
		d := new(big.Int).Mul(p, big.NewInt(2*k+1))
		sum.Add(sum, new(big.Rat).SetFrac(big.NewInt(sign), d))
		p.Mul(p, big.NewInt(q*q))
		sign *= s
	}
	return new(big.Float).SetPrec(prec).SetRat(sum)
}

func scale(x *big.Float, c float64) *big.Float {
	return new(big.Float).SetPrec(prec).Mul(x, big.NewFloat(c))
}

// lnRatio returns ln(p/q) = 2 artanh((p-q)/(p+q)) for (p+q)/(p-q) an integer.
func lnRatio(p, q int64) *big.Float { return scale(atanhInv((p+q)/(p-q), 1), 2) }

// With 32 terms at x = 10 the error is least, and it is 2.58e-29. The numbers
// ln 10, ln 9! and ln 2 pi come from series for artanh and arctan.
func TestStirlingAtTen(t *testing.T) {
	add := func(x, y *big.Float, c float64) *big.Float {
		return new(big.Float).SetPrec(prec).Add(x, scale(y, c))
	}
	ln2 := lnRatio(2, 1)
	ln3 := add(ln2, lnRatio(3, 2), 1)
	ln5 := add(scale(ln2, 2), lnRatio(5, 4), 1)
	ln7 := add(scale(ln2, 3), lnRatio(8, 7), -1)
	pi := add(scale(atanhInv(5, -1), 16), atanhInv(239, -1), -4)
	// ln pi = ln 3 + ln(pi/3), where pi/3 = (1+u)/(1-u).
	three := big.NewFloat(3)
	u := new(big.Float).SetPrec(prec).Quo(add(pi, three, -1), add(pi, three, 1))
	lnPi, p := new(big.Float).SetPrec(prec).Set(ln3), new(big.Float).SetPrec(prec).Set(u)
	for k := int64(0); k < 60; k++ {
		c := new(big.Float).SetPrec(prec).Quo(p, new(big.Float).SetPrec(prec).SetInt64(2*k+1))
		lnPi = add(lnPi, c, 2)
		p.Mul(p, u)
		p.Mul(p, u)
	}
	// 9! = 2^7 3^4 5 7, and ln Gamma(10) - 9.5 ln 10 + 10 - ln(2 pi)/2.
	mu := scale(ln2, 7)
	mu = add(mu, ln3, 4)
	mu = add(mu, ln5, 1)
	mu = add(mu, ln7, 1)
	mu = add(mu, add(ln2, ln5, 1), -9.5)
	mu = add(mu, big.NewFloat(10), 1)
	mu = add(mu, add(ln2, lnPi, 1), -0.5)
	best, at := math.Inf(1), 0
	for n := 0; n <= 40; n++ {
		s := new(big.Float).SetPrec(prec).SetRat(StirlingSum(10, n))
		e, _ := s.Sub(mu, s).Float64()
		if e = math.Abs(e); e < best {
			best, at = e, n
		}
	}
	if at != 32 || math.Abs(best/2.58318e-29-1) > 1e-4 {
		t.Errorf("least error %.5e after %d terms, want 2.58318e-29 after 32", best, at)
	}
	b := Bernoulli(80)
	least, at := math.Inf(1), 0
	for j := 1; j <= 40; j++ {
		x, _ := StirlingTerm(b, 10, j).Float64()
		if x = math.Abs(x); x < least {
			least, at = x, j
		}
	}
	if at != 32 || math.Abs(least/5.19296e-29-1) > 1e-4 {
		t.Errorf("least term %.5e at %d, want 5.19296e-29 at 32", least, at)
	}
}
