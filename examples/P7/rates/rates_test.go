package rates

import (
	"math"
	"math/rand/v2"
	"testing"
)

// near checks a printed number: tol is half a unit of its last digit.
func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol*(1+1e-9) {
		t.Errorf("%s = %.8g, want %g", name, got, want)
	}
}

func simpson(f func(float64) float64, a, b float64, n int) float64 {
	h, s := (b-a)/float64(n), f(a)+f(b)
	for i := 1; i < n; i++ {
		s += f(a+float64(i)*h) * float64(2+2*(i%2))
	}
	return s * h / 3
}

// kernelMISE is the exact error for a kernel on [-1, 1] and normal data.
func kernelMISE(k func(float64) float64, n int, h float64) float64 {
	return 2 * simpson(func(x float64) float64 {
		m := simpson(func(u float64) float64 { return k(u) * Density(x+h*u) }, -1, 1, 40)
		q := simpson(func(u float64) float64 { return k(u) * k(u) * Density(x+h*u) }, -1, 1, 40)
		b := m - Density(x)
		return b*b + (q/h-m*m)/float64(n)
	}, 0, 9, 180)
}

func TestPriceOfHalf(t *testing.T) {
	for _, c := range []struct {
		n             int
		h, e, etol, r float64
		half          int
	}{
		{100, 0.445, 0.00541, 5e-6, 0.2154, 267},
		{1000, 0.272, 0.00103, 5e-6, 0.2586, 2527},
		{10000, 0.170, 0.000181, 5e-7, 0.2865, 24599},
	} {
		h, e := BestNormal(c.n)
		near(t, "h", h, c.h, 5e-4)
		near(t, "error", e, c.e, c.etol)
		near(t, "error times n^(4/5)", e*math.Pow(float64(c.n), 0.8), c.r, 5e-5)
		_, a := BestNormal(c.half)
		_, b := BestNormal(c.half - 1)
		if a > e/2 || b <= e/2 {
			t.Errorf("n = %d: %d data are not the first with half of the error", c.n, c.half)
		}
	}
	h := Minimize(func(h float64) float64 { return NormalMISE(1e7, h) }, 0.01, 1)
	near(t, "n = 10^7", NormalMISE(1e7, h)*math.Pow(1e7, 0.8), 0.3215, 5e-5)
	near(t, "rule 1.06", NormalMISE(100, 1.06*math.Pow(100, -0.2)), 0.00545, 5e-6)
	near(t, "2^(5/4)", math.Pow(2, 1.25), 2.38, 5e-3)
	r, s := 1/(2*math.Sqrt(math.Pi)), 3/(8*math.Sqrt(math.Pi))
	near(t, "limit constant", 1.25*math.Pow(r, 0.8)*math.Pow(s, 0.2), 0.3329, 5e-5)
	near(t, "(4/3)^(1/5)", math.Pow(4.0/3, 0.2), 1.0592, 5e-5)
	near(t, "uniform kernel", math.Pow(12*math.Sqrt(math.Pi), 0.2), 1.843, 5e-4)
	last := 0.0
	for k, want := range []float64{0, -0.721, -0.756, -0.774, -0.785} {
		_, e := BestNormal(int(math.Round(math.Pow(10, float64(k+2)))))
		if k > 0 {
			near(t, "slope", math.Log10(e)-last, want, 5e-4)
		}
		last = math.Log10(e)
	}
}

func TestKernelsOfOrderFour(t *testing.T) {
	two := func(u float64) float64 { return 0.75 * (1 - u*u) }
	four := func(u float64) float64 { return 15.0 / 32 * (1 - u*u) * (3 - 7*u*u) }
	flat := func(u float64) float64 { return (9 - 15*u*u) / 8 }
	for _, k := range []func(float64) float64{four, flat} {
		near(t, "integral", simpson(k, -1, 1, 400), 1, 1e-8)
		near(t, "second moment", simpson(func(u float64) float64 { return u * u * k(u) }, -1, 1, 400), 0, 1e-8)
	}
	near(t, "square", simpson(func(u float64) float64 { return flat(u) * flat(u) }, -1, 1, 400), 9.0/8, 1e-8)
	h := Minimize(func(h float64) float64 { return kernelMISE(four, 1000, h) }, 1, 2)
	near(t, "h of order 4", h, 1.53, 5e-3)
	near(t, "error of order 4", kernelMISE(four, 1000, h), 0.00066, 5e-6)
	h = Minimize(func(h float64) float64 { return kernelMISE(two, 1000, h) }, 0.3, 1)
	near(t, "error of order 2", kernelMISE(two, 1000, h), 0.00098, 5e-6)
}

func TestLocalLine(t *testing.T) {
	x := make([]float64, 100)
	y := make([]float64, 100)
	rng := rand.New(rand.NewPCG(2026, 3))
	for i := range x {
		x[i] = float64(i+1) / 100
		y[i] = math.Sin(5*x[i]) + 0.1*rng.NormFloat64()
	}
	for _, i := range []int{0, 49, 99} {
		w := Weights(x, x[i], 0.2, 1)
		s0, s1, fit := 0.0, 0.0, 0.0
		for j := range w {
			s0 += w[j]
			s1 += w[j] * x[j]
			fit += w[j] * y[j]
		}
		near(t, "sum of the weights", s0, 1, 1e-10)
		near(t, "mean of the weights", s1, x[i], 1e-10)
		// leaving one out by a new fit and by the short formula
		xs := append(append([]float64{}, x[:i]...), x[i+1:]...)
		ys := append(append([]float64{}, y[:i]...), y[i+1:]...)
		out := 0.0
		for j, v := range Weights(xs, x[i], 0.2, 1) {
			out += v * ys[j]
		}
		near(t, "leave one out", y[i]-out, (y[i]-fit)/(1-w[i]), 1e-10)
	}
	// the left end of (1 + x)^2 with equal weights, in the limit of many points
	near(t, "bias of the mean", 0.2+0.04/3, 0.2133, 5e-5)
	line := simpson(func(u float64) float64 { return (4 - 6*u) * (1 + 0.2*u) * (1 + 0.2*u) }, 0, 1, 100)
	near(t, "bias of the line", line-1, -0.0067, 5e-5)
	near(t, "variance of the line", simpson(func(u float64) float64 { return (4 - 6*u) * (4 - 6*u) }, 0, 1, 100), 4, 1e-9)
}

func TestLowerBounds(t *testing.T) {
	two := func(s float64) float64 { return -s * s * Phi(-s) }
	s := Minimize(two, 0, 3)
	near(t, "best s", s, 1.19, 5e-3)
	near(t, "two points", -two(s), 0.1657, 5e-5)
	near(t, "direct bound", -2*two(s), 0.331, 5e-4)
	pinsker := func(s float64) float64 { return -s * s * (1 - s) / 2 }
	s = Minimize(pinsker, 0, 1)
	near(t, "best s with Pinsker", s, 2.0/3, 1e-6)
	near(t, "with Pinsker", -pinsker(s), 0.0741, 5e-5)
	near(t, "Fano for 256", math.Log(256)/2-math.Ln2, 2.079, 5e-4)
	near(t, "ln 2 / 4", math.Ln2/4, 0.173, 5e-4)
	near(t, "9/32", 9.0/32, 0.281, 5e-4)
	// the constants for a Lipschitz bound
	c := math.Pow(12, -1.0/3)
	as := func(v float64) float64 { return -c * math.Pow(v, 4.0/3) * Phi(-v) }
	v := Minimize(as, 0, 3)
	near(t, "best v", v, 0.915, 5e-4)
	assouad := -as(v)
	near(t, "Assouad", assouad, 0.0699, 5e-5)
	fa := func(v float64) float64 { return -c * math.Pow(v, 4.0/3) / 8 * (1 - 16*v*v/math.Ln2) }
	fano := -fa(Minimize(fa, 0, 0.2))
	near(t, "Fano", fano, 0.0022, 5e-5)
	up := func(h float64) float64 { return h*h/9 + 2/(3*h) }
	upper := up(Minimize(up, 0.1, 5))
	near(t, "upper bound", upper, 0.693, 5e-4)
	near(t, "factor for Assouad", upper/assouad, 10, 0.5)
	near(t, "factor for Fano", upper/fano, 316, 0.5)
	near(t, "neighbours", 2*Phi(-1), 0.3173, 5e-5)
	near(t, "ellipsoid", Phi(-1)/2, 0.0793, 5e-5)
}

func TestEllipsoid(t *testing.T) {
	pinsker := func(b float64) float64 {
		return math.Pow(b/(b+1), 2*b/(2*b+1)) * math.Pow(2*b+1, 1/(2*b+1))
	}
	near(t, "P_1", pinsker(1), 0.9086, 5e-5)
	near(t, "P_2", pinsker(2), 0.9975, 5e-5)
	near(t, "P_3", pinsker(3), 1.0319, 5e-5)
	near(t, "best projection", 3*math.Pow(2, -2.0/3), 1.890, 5e-4)
	near(t, "loss of the projection", 3*math.Pow(2, -2.0/3)/pinsker(1), 2.08, 5e-3)
	for _, c := range []struct{ eps, want float64 }{{0.01, 0.8855}, {0.001, 0.9036}} {
		// t = 1/mu solves eps^2 sum_j j (t - j)_+ = 1
		sum := func(t float64, f func(j float64) float64) float64 {
			s := 0.0
			for j := 1.0; j < t; j++ {
				s += f(j)
			}
			return s * c.eps * c.eps
		}
		lo, hi := 1.0, 1e4
		for range 60 {
			m := (lo + hi) / 2
			if sum(m, func(j float64) float64 { return j * (m - j) }) < 1 {
				lo = m
			} else {
				hi = m
			}
		}
		r := sum(lo, func(j float64) float64 { return 1 - j/lo })
		near(t, "linear risk", r/math.Pow(c.eps, 4.0/3), c.want, 5e-5)
	}
	// the exercise with t = 40
	eps := math.Sqrt(6 / (40.0 * (1600 - 1)))
	near(t, "eps for t = 40", eps, 0.00969, 5e-6)
	near(t, "risk for t = 40", eps*eps*39/2/math.Pow(eps, 4.0/3), 0.8860, 5e-5)
}

func TestThreshold(t *testing.T) {
	l := math.Sqrt(2 * math.Log(1024))
	near(t, "threshold", l, 3.723, 5e-4)
	near(t, "limit of the risk", 1+l*l, 14.86, 5e-3)
	near(t, "noise beyond it", 1-math.Pow(1-2*Phi(-l), 1024), 0.18, 5e-3)
	for _, theta := range []float64{0, 0.5, 1, 3, 8} {
		exact := simpson(func(x float64) float64 {
			e := Soft(theta+x, l) - theta
			return e * e * Density(x)
		}, -9, 9, 20000)
		near(t, "risk", SoftRisk(theta, l), exact, 1e-6)
		if r := SoftRisk(theta, l); r > (l*l+1)*(1.0/1024+min(theta*theta, 1)) {
			t.Errorf("the bound fails at %v", theta)
		}
	}
	// two signals in units of eps^2, with eps = 0.001 and d = 10^6
	const d = 1000000
	l = math.Sqrt(2 * math.Log(d))
	near(t, "threshold", l, 5.257, 5e-4)
	smooth := func(j int) float64 { return math.Pow(float64(j), -1.5) }
	sparse := func(j int) float64 {
		if j&(j-1) == 0 {
			return 1 / math.Sqrt(float64(j))
		}
		return 0
	}
	for _, c := range []struct {
		f                     func(int) float64
		n                     int
		projection, soft, orc float64
	}{{smooth, 99, 149.5, 1367.8, 149.5}, {sparse, 1024, 1998.7, 483.0, 20.0}} {
		soft, oracle, rest := 0.0, 0.0, 0.0
		for j := 1; j <= d; j++ {
			q := c.f(j) * 1000
			rest += q * q
			oracle += min(q*q, 1)
			if q < 1e-6 {
				q = 0 // the risk changes by at most 1e-12
			}
			soft += SoftRisk(q, l)
		}
		best, n := rest, 0
		for j := 1; j <= d; j++ {
			q := c.f(j) * 1000
			rest -= q * q
			if r := float64(j) + rest; r < best {
				best, n = r, j
			}
		}
		if n != c.n {
			t.Errorf("best projection %d, want %d", n, c.n)
		}
		near(t, "projection", best, c.projection, 0.05)
		near(t, "soft threshold", soft, c.soft, 0.05)
		near(t, "oracle", oracle, c.orc, 0.05)
	}
}

func TestPrivacy(t *testing.T) {
	near(t, "chance for 1", 1/(1+math.Exp(-1)), 0.7311, 5e-5)
	near(t, "chance for 0.1", 1/(1+math.Exp(-0.1)), 0.525, 5e-4)
	one := AnswerVariance(0.5, 1) / 0.25
	near(t, "factor for 1", one, 4.683, 5e-4)
	near(t, "open answers", 1000/one, 214, 0.5)
	near(t, "factor for 0.1", AnswerVariance(0.5, 0.1)/0.25, 400.7, 0.05)
	near(t, "constant", (math.E+1)*(math.E+1)/4, 3.46, 5e-3)
	near(t, "die", AnswerVariance(0.5, math.Log(5))/0.25, 2.25, 1e-9)
	near(t, "die, 40 percent", Proportion(0.4, math.Log(5)), 0.35, 1e-9)
	near(t, "check", Proportion(0.4, 1), 0.284, 5e-4)
	rng := rand.New(rand.NewPCG(2026, 9))
	yes, n := 0, 200000
	for i := range n {
		if Answer(rng, i%5 == 0, 1) {
			yes++
		}
	}
	se := math.Sqrt(AnswerVariance(0.2, 1) / float64(n))
	near(t, "simulated survey", Proportion(float64(yes)/float64(n), 1), 0.2, 4*se)
}

func TestJump(t *testing.T) {
	last := 0.0
	for k, want := range []struct{ e, tol, slope float64 }{
		{0.0725, 5e-5, 0}, {0.0248, 5e-5, -0.465}, {0.00807, 5e-6, -0.489}, {0.00257, 5e-6, -0.496}, {0.000815, 5e-7, -0.499},
	} {
		n := math.Pow(10, float64(k+2))
		f := func(h float64) float64 { return h/3 + 1/(2*n*h) - (1-2*h/3)/n }
		h := Minimize(f, 1e-5, 0.5)
		near(t, "best h", h, math.Sqrt(3/(2*n+4)), 1e-6)
		near(t, "error", f(h), want.e, want.tol)
		if k > 0 {
			near(t, "slope", math.Log10(f(h))-last, want.slope, 5e-4)
		}
		last = math.Log10(f(h))
	}
}

func TestCrossValidation(t *testing.T) {
	const n, reps, grid = 100, 400, 15
	rng := rand.New(rand.NewPCG(2026, 8))
	hb, _ := BestNormal(n)
	var cv, rule, fixed, hs [reps]float64
	for r := range reps {
		x := make([]float64, n)
		m, v := 0.0, 0.0
		for i := range x {
			x[i] = rng.NormFloat64()
			m += x[i] / n
		}
		for _, y := range x {
			v += (y - m) * (y - m) / (n - 1)
		}
		best := math.Inf(1)
		for k := range grid {
			h := 0.1 * math.Pow(12, float64(k)/(grid-1))
			if c := CrossValidation(x, h); c < best {
				best, hs[r] = c, h
			}
		}
		cv[r] = NormalISE(x, hs[r])
		rule[r] = NormalISE(x, 1.06*math.Sqrt(v)*math.Pow(n, -0.2))
		fixed[r] = NormalISE(x, hb)
	}
	stat := func(x [reps]float64) (mean, sd float64) {
		for _, v := range x {
			mean += v / reps
		}
		for _, v := range x {
			sd += (v - mean) * (v - mean) / (reps - 1)
		}
		return mean, math.Sqrt(sd)
	}
	for _, c := range []struct {
		name     string
		x        [reps]float64
		mean, se float64
	}{{"cross-validation", cv, 0.0085, 0.0004}, {"rule", rule, 0.0057, 0.0002}, {"fixed", fixed, 0.0053, 0.0002}} {
		m, s := stat(c.x)
		near(t, c.name, m, c.mean, 5e-5)
		near(t, c.name+", standard error", s/math.Sqrt(reps), c.se, 5e-5)
	}
	m, s := stat(hs)
	near(t, "mean h", m, 0.42, 5e-3)
	near(t, "deviation of h", s, 0.13, 5e-3)
	// the program for one sample against the definition
	x := []float64{-1, 0.2, 0.5, 1.4}
	square := simpson(func(u float64) float64 { e := Estimate(x, 0.6, u); return e * e }, -8, 8, 4000)
	out := (Estimate(x[1:], 0.6, x[0]) + Estimate([]float64{-1, 0.5, 1.4}, 0.6, 0.2) +
		Estimate([]float64{-1, 0.2, 1.4}, 0.6, 0.5) + Estimate(x[:3], 0.6, 1.4)) / 4
	near(t, "criterion", CrossValidation(x, 0.6), square-2*out, 1e-9)
}
