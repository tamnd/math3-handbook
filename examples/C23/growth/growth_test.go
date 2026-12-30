package growth

import (
	"math"
	"math/cmplx"
	"math/rand/v2"
	"testing"
)

// near checks a printed number: the difference must be at most half a unit of its last digit.
func near(t *testing.T, name string, got, want, unit float64) {
	t.Helper()
	if math.Abs(got-want) > unit/2*1.0001 {
		t.Errorf("%s = %.7g, the text says %g", name, got, want)
	}
}

func TestCensus(t *testing.T) {
	k, r := ThreePoint(3.929, 23.192, 91.972, 60)
	near(t, "K", k, 197.27, 0.01)
	near(t, "r", r, 0.0313, 0.0001)
	near(t, "x(1910)", Logistic(k, r, 3.929, 120), 91.972, 0.001)
	near(t, "x(1920)", Logistic(k, r, 3.929, 130), 107.39, 0.01)
	near(t, "x(1970)", Logistic(k, r, 3.929, 180), 167.94, 0.01)
	near(t, "x(1990)", Logistic(k, r, 3.929, 200), 180.44, 0.01)
	near(t, "x(1950)", Logistic(k, r, 3.929, 160), 148.68, 0.01)
	near(t, "x(1960)", Logistic(k, r, 3.929, 170), 159.23, 0.01)
	near(t, "inflection", 1790+math.Log(k/3.929-1)/r, 1914.3, 0.1)
	exact, _ := ThreePoint(3.929214, 23.191876, 91.972266, 60)
	near(t, "K from the full counts", exact, 197.30, 0.01)
	statab, _ := ThreePoint(3.929214, 23.191876, 92.228496, 60)
	near(t, "K with the count of 1910 of the Statistical Abstract", statab, 198.95, 0.01)
	// The census counts of 1960 and 1970 against the curve.
	if 179.323175-Logistic(k, r, 3.929, 170) < 20 || 203.302031 < k {
		t.Error("1960 is not 20 above the curve, or 1970 is not above K")
	}
}

func TestGompertz(t *testing.T) {
	xs := RK4(func(_, x float64) float64 { return 0.5 * x * math.Log(100/x) }, 0, 1, 0.001, 10000)
	near(t, "Gompertz x(10)", xs[10000], Gompertz(100, 0.5, 1, 10), 1e-6)
}

func TestFishery(t *testing.T) {
	near(t, "collapse from K", CollapseTime(0.4, 1000, 105, 1000), 60.41, 0.01)
	near(t, "bound", CollapseBound(0.4, 1000, 105), 70.25, 0.01)
	h := 0.001
	xs := RK4(func(_, x float64) float64 { return 0.4*x*(1-x/1000) - 105 }, 0, 1000, h, 70000)
	for i, x := range xs {
		if x <= 0 {
			near(t, "collapse by RK4", float64(i)*h, 60.41, 0.01)
			break
		}
	}
	quota := func(_, x float64) float64 { return 0.4*x*(1-x/1000) - 100 }
	near(t, "quota 100 from K, x(10)", RK4(quota, 0, 1000, 0.01, 1000)[1000], 666.67, 0.01)
	xs = RK4(quota, 0, 400, h, 21000)
	near(t, "quota 100 from 400, x(19.9)", xs[19900], 9.80, 0.01)
	if xs[20001] > 0 {
		t.Error("quota 100 from 400 is not gone at t = 20")
	}
}

func TestBudworm(t *testing.T) {
	q, r := Fold(math.Sqrt(3))
	near(t, "cusp q", q, 3*math.Sqrt(3), 1e-12)
	near(t, "cusp r", r, 3*math.Sqrt(3)/8, 1e-12)
	x1, x2 := FoldPoints(10)
	near(t, "x1", x1, 1.1378, 0.0001)
	near(t, "x2", x2, 4.7813, 0.0001)
	_, r1 := Fold(x1)
	_, r2 := Fold(x2)
	near(t, "r+", r1, 0.5595, 0.0001)
	near(t, "r-", r2, 0.3840, 0.0001)
	e := Equilibria(0.5, 10, 100000)
	if len(e) != 3 {
		t.Fatalf("r = 0.5: %v", e)
	}
	near(t, "a", e[0], 4-math.Sqrt(11), 1e-9)
	near(t, "b", e[1], 2, 1e-9)
	near(t, "c", e[2], 4+math.Sqrt(11), 1e-9)
	for _, c := range []struct {
		r float64
		n int
	}{{0.3, 1}, {0.383, 1}, {0.385, 3}, {0.559, 3}, {0.56, 1}, {0.6, 1}} {
		if got := len(Equilibria(c.r, 10, 100000)); got != c.n {
			t.Errorf("r = %v: %d equilibria, want %d", c.r, got, c.n)
		}
	}
}

func TestSeasons(t *testing.T) {
	k := func(s float64) float64 { return 100 * (1 + 0.5*math.Sin(2*math.Pi*s)) }
	logistic := func(s, x float64) float64 { return x * (1 - x/k(s)) }
	x0 := Periodic(func(float64) float64 { return 1 }, func(s float64) float64 { return 1 / k(s) }, 1, 2000)
	near(t, "x*(0)", x0, 80.16, 0.01)
	xs := RK4(logistic, 0, x0, 1.0/2000, 2000)
	near(t, "x*(1) - x*(0)", xs[2000]-x0, 0, 1e-6)
	near(t, "mean", Mean(xs), 86.92, 0.01)
	near(t, "harmonic mean of K", 100*math.Sqrt(0.75), 86.60, 0.01)
	lo, hi := xs[0], xs[0]
	for _, v := range xs {
		lo, hi = math.Min(lo, v), math.Max(hi, v)
	}
	near(t, "max", hi, 94.40, 0.01)
	near(t, "min", lo, 79.59, 0.01)
	inv := make([]float64, len(xs))
	for i, v := range xs {
		inv[i] = 1 / v
	}
	near(t, "mean of 1/x", Mean(inv), 1/(100*math.Sqrt(0.75)), 1e-8)
	x := 50.0
	for _, want := range []float64{65.60, 74.11, 77.82, 79.29} {
		x = RK4(logistic, 0, x, 1.0/2000, 2000)[2000]
		near(t, "period map", x, want, 0.01)
	}
}

func TestRicker(t *testing.T) {
	for _, r := range []float64{0.5, 1.5, 2} {
		for k := 1; k <= 5000; k++ {
			x := float64(k) / 1000
			if k != 1000 && math.Abs(Ricker(r, x)-1) >= math.Abs(x-1) {
				t.Fatalf("r = %v, x = %v: |f(x) - 1| >= |x - 1|", r, x)
			}
		}
	}
	f := func(r float64) func(float64) float64 { return func(x float64) float64 { return Ricker(r, x) } }
	o := Orbit(f(1.5), 0.2, 10)
	near(t, "r = 1.5, x1", o[1], 0.664, 0.001)
	near(t, "r = 1.5, x2", o[2], 1.099, 0.001)
	near(t, "r = 1.5, x10", o[10], 1.0004, 0.0001)
	o = Orbit(f(2), 0.5, 1000)
	near(t, "r = 2, x1", o[1], 1.359, 0.001)
	near(t, "r = 2, x10", o[10], 0.7825, 0.0001)
	near(t, "r = 2, |x1000 - 1|", math.Abs(o[1000]-1), 0.0272, 0.0001)
	p, q := RickerCycle(2.3, 0.3)
	near(t, "cycle p", p, 0.4078, 0.0001)
	near(t, "cycle q", q, 1.5922, 0.0001)
	near(t, "p + q", p+q, 2, 1e-9)
	near(t, "orbit of 0.2 at r = 2.3", Orbit(f(2.3), 0.2, 1000)[1000], p, 1e-6)
}

func TestBevertonHolt(t *testing.T) {
	o := Orbit(func(x float64) float64 { return BevertonHolt(2, 100, x) }, 10, 4)
	for i, want := range []float64{10, 18.18, 30.77, 47.06, 64.00} {
		near(t, "Beverton-Holt", o[i], want, 0.01)
		// 1/x_n - 1/(M(R-1)) = R^{-n} (1/x_0 - 1/(M(R-1)))
		near(t, "closed form", 1/o[i]-0.01, math.Pow(2, -float64(i))*(0.1-0.01), 1e-12)
	}
}

func TestDelay(t *testing.T) {
	phi := func(float64) float64 { return 0.5 }
	for _, c := range []struct{ alpha, x10, lo, hi float64 }{
		{0.3, 0.9851, 1, 1}, {1, 0.9830, 1, 1}, {1.4, 1.1898, 1, 1}, {2, 2.8247, 0.07, 2.90},
	} {
		xs := Delay(Hutchinson(c.alpha), phi, 1, 100, 20000)
		near(t, "x(10)", xs[1000], c.x10, 0.0001)
		fine := Delay(Hutchinson(c.alpha), phi, 1, 400, 4000)
		near(t, "x(10) with the step 1/400", fine[4000], c.x10, 0.0001)
		lo, hi, top := 10.0, 0.0, 0.0
		for i, v := range xs {
			top = math.Max(top, v)
			if i >= 15000 {
				lo, hi = math.Min(lo, v), math.Max(hi, v)
			}
		}
		if top >= math.Exp(c.alpha) {
			t.Errorf("alpha = %v: the maximum %v is not below e^alpha", c.alpha, top)
		}
		near(t, "late minimum", lo, c.lo, 0.01)
		near(t, "late maximum", hi, c.hi, 0.01)
	}
	// rtau = 1, the border of the theorem: the solution still tends to 1.
	k, first := 0, Delay(Hutchinson(1), phi, 1, 400, 4000)
	for i, v := range first {
		if v > first[k] {
			k = i
		}
	}
	near(t, "alpha = 1 from 0.5, maximum", first[k], 1.2166, 0.0001)
	near(t, "alpha = 1 from 0.5, time of the maximum", float64(k)/400, 2.44, 0.005)
	xs := Delay(Hutchinson(1), func(float64) float64 { return 0.01 }, 1, 100, 10000)
	near(t, "alpha = 1 from 0.01, x(100)", xs[10000], 1, 1e-6)
	for _, c := range []struct {
		a    float64
		want complex128
	}{{0.3, -0.4894}, {1 / math.E, -1}, {1, complex(-0.3181, 1.3372)}, {1.4, complex(-0.0817, 1.5170)}, {2, complex(0.1728, 1.6737)}} {
		z := RightmostRoot(c.a)
		near(t, "root, real part", real(z), real(c.want), 0.0001)
		near(t, "root, imaginary part", imag(z), imag(c.want), 0.0001)
		near(t, "root, residual", cmplx.Abs(z+complex(c.a, 0)*cmplx.Exp(-z)), 0, 1e-9)
	}
	near(t, "root at pi/2", real(RightmostRoot(math.Pi/2)), 0, 1e-9)
}

func TestBirthDeath(t *testing.T) {
	near(t, "ten colonists", Extinction(1.2, 1, 10), 0.1615, 0.0001)
	near(t, "first-step equations", Ruin(1.2/2.2, 2000)[10], Extinction(1.2, 1, 10), 1e-12)
	near(t, "subcritical", Extinction(1, 1.2, 10), 1, 0)
	near(t, "mean time", MeanExtinctionTime(1, 1.2), math.Log(6), 1e-12)
	near(t, "q(10)^10", math.Pow(ExtinctBy(1.2, 1, 10), 10), 0.1248, 0.0001)
	near(t, "lambda = mu, q(20)^10", math.Pow(ExtinctBy(1, 1, 20), 10), 0.6139, 0.0001)
	// q solves q' = mu - (lambda+mu) q + lambda q^2.
	for _, c := range [][2]float64{{1.2, 1}, {1, 1.2}, {1, 1}} {
		l, m := c[0], c[1]
		for _, s := range []float64{0.5, 2, 7} {
			d := (ExtinctBy(l, m, s+1e-5) - ExtinctBy(l, m, s-1e-5)) / 2e-5
			q := ExtinctBy(l, m, s)
			near(t, "Riccati", d, m-(l+m)*q+l*q*q, 1e-7)
		}
	}
	// The mean time is the integral of 1 - q(t).
	xs := make([]float64, 40001)
	for i := range xs {
		xs[i] = 1 - ExtinctBy(1, 1.2, float64(i)/400)
	}
	near(t, "integral of 1 - q", Mean(xs)*100, math.Log(6), 1e-6)
	rng := rand.New(rand.NewPCG(1, 2026))
	died, runs := 0, 20000
	for range runs {
		_, ns := Path(1.2, 1, 10, math.Inf(1), 1000, rng)
		if ns[len(ns)-1] == 0 {
			died++
		}
	}
	p := Extinction(1.2, 1, 10)
	if math.Abs(float64(died)/float64(runs)-p) > 3*math.Sqrt(p*(1-p)/float64(runs)) {
		t.Errorf("simulated extinction %d of %d, far from %v", died, runs, p)
	}
	near(t, "simulated fraction", float64(died)/float64(runs), 0.160, 0.001)
}

func TestAllee(t *testing.T) {
	g := func(_, x float64) float64 { return x * (1 - x/1000) * (x/100 - 1) }
	lo := RK4(g, 0, 80, 0.001, 5000)
	hi := RK4(g, 0, 120, 0.001, 5000)
	near(t, "80 after 1", lo[1000], 61.24, 0.01)
	near(t, "80 after 5", lo[5000], 3.09, 0.01)
	near(t, "120 after 2", hi[2000], 537.28, 0.01)
	near(t, "120 after 5", hi[5000], 1000, 0.05)
	near(t, "Gompertz x(5)", Gompertz(100, 0.5, 1, 5), 68.52, 0.01)
	near(t, "logistic x(10)", Logistic(100, 0.5, 1, 10), 59.99, 0.01)
}

func TestSeasonsHand(t *testing.T) {
	a := func(s float64) float64 { return (1 + 0.5*math.Sin(2*math.Pi*s)) / 100 }
	x0 := Periodic(func(float64) float64 { return 1 }, a, 1, 2000)
	b := 0.005 / (1 + 4*math.Pi*math.Pi)
	near(t, "hand x*(0)", x0, 1/(0.01-2*math.Pi*b), 1e-6)
	near(t, "hand max", 1/(0.01-math.Hypot(b, 2*math.Pi*b)), 108.53, 0.01)
	near(t, "hand min", 1/(0.01+math.Hypot(b, 2*math.Pi*b)), 92.71, 0.01)
}

func TestDelayStep(t *testing.T) {
	phi := func(float64) float64 { return 0.5 }
	for _, a := range []float64{1, 2} {
		xs := Delay(Hutchinson(a), phi, 1, 100, 100)
		near(t, "x(1) by steps", xs[100], 0.5*math.Exp(a/2), 1e-9)
	}
	near(t, "rtau = 1", 0.5*math.Exp(0.5), 0.8244, 0.0001)
	near(t, "rtau = 2", 0.5*math.E, 1.359, 0.001)
}
