package heat

import (
	"fmt"
	"math"
	"testing"
)

func one(float64) float64 { return 1 }

// near reports whether a value equals a printed value up to the tolerance.
func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.12g, want %.12g", name, got, want)
	}
}

// The hot layer |x| < 1 of ex:pht-layer: the center at three times, and the
// trapezoid rule against the formula with the error function.
func TestLayer(t *testing.T) {
	want := map[float64]float64{0.1: 0.9747, 1: 0.5205, 10: 0.1769}
	for time, w := range want {
		near(t, "center", Layer(0, time), w, 5e-5)
		near(t, "erf", Layer(0, time), math.Erf(1/(2*math.Sqrt(time))), 1e-15)
		for _, x := range []float64{0, 0.5, 1, 3} {
			near(t, "trapezoid", Convolve(one, -1, 1, x, time, 40000), Layer(x, time), 1e-8)
		}
	}
	near(t, "far away", Layer(10, 1), 9.8e-11, 5e-13)
}

// The errors of the trapezoid rule for the hot layer at x = 0, t = 0.1, as
// printed after alg:pht-convolve.
func TestConvolveOrder(t *testing.T) {
	want := map[int]float64{100: 2.4e-5, 1000: 2.4e-7, 10000: 2.4e-9}
	for m, w := range want {
		e := math.Abs(Convolve(one, -1, 1, 0, 0.1, m) - Layer(0, 0.1))
		near(t, fmt.Sprint("m = ", m), e, w, 0.05*w)
	}
}

// The time at which the center falls to 1/2, exr:pht-half-time.
func TestHalfTime(t *testing.T) {
	a, b := 0.5, 3.0
	for i := 0; i < 60; i++ {
		m := (a + b) / 2
		if Layer(0, m) > 0.5 {
			a = m
		} else {
			b = m
		}
	}
	near(t, "half time", a, 1.0991, 5e-5)
}

// The solutions for the data exp(-x^2), cos x and x^2, ex:pht-gaussian.
func TestExact(t *testing.T) {
	x, s := 0.7, 0.4
	c := func(g func(float64) float64) float64 { return Convolve(g, -20, 20, x, s, 4000) }
	near(t, "gaussian", c(func(y float64) float64 { return math.Exp(-y * y) }),
		math.Exp(-x*x/(1+4*s))/math.Sqrt(1+4*s), 1e-12)
	near(t, "cosine", c(math.Cos), math.Exp(-s)*math.Cos(x), 1e-12)
	near(t, "square", c(func(y float64) float64 { return y * y }), x*x+2*s, 1e-12)
}

func sine(n int) []float64 {
	u := make([]float64, n+1)
	for j := range u {
		u[j] = math.Sin(math.Pi * float64(j) / float64(n))
	}
	u[n] = 0
	return u
}

func worst(u []float64, t float64) float64 {
	e := 0.0
	for j, v := range sine(len(u) - 1) {
		e = math.Max(e, math.Abs(u[j]-math.Exp(-math.Pi*math.Pi*t)*v))
	}
	return e
}

// The table of sec:pht-schemes: errors at t = 0.2 for the start sin(pi x),
// with tau = 0.4 h^2 for both schemes and with tau = h for the implicit one.
func TestOrders(t *testing.T) {
	rows := []struct {
		n              int
		expl, impl, by float64
	}{
		{10, 3.18e-3, 7.64e-3, 0.1165},
		{20, 7.91e-4, 1.92e-3, 0.0626},
		{40, 1.97e-4, 4.79e-4, 0.0325},
		{80, 4.93e-5, 1.20e-4, 0.0166},
	}
	for _, r := range rows {
		h := 1 / float64(r.n)
		steps := r.n * r.n / 2
		bound := func(tau float64) float64 {
			return 0.2 * math.Pow(math.Pi, 4) * (tau/2 + h*h/12)
		}
		e := worst(Explicit(sine(r.n), 0.4, steps), 0.2)
		i := worst(Implicit(sine(r.n), 0.4, steps), 0.2)
		b := worst(Implicit(sine(r.n), float64(r.n), r.n/5), 0.2)
		near(t, "explicit", e, r.expl, 0.005*r.expl)
		near(t, "implicit", i, r.impl, 0.005*r.impl)
		near(t, "implicit, tau = h", b, r.by, 0.005*r.by)
		if e > bound(0.4*h*h) || i > bound(0.4*h*h) || b > bound(h) {
			t.Errorf("n = %d: an error exceeds the bound", r.n)
		}
	}
}

// With lambda = 1/6 the explicit scheme has the order 4 in h.
func TestSixth(t *testing.T) {
	want := map[int]float64{10: 4.99e-6, 20: 3.10e-7, 40: 1.93e-8}
	for n, w := range want {
		steps := 6 * n * n / 5
		near(t, fmt.Sprint("n = ", n), worst(Explicit(sine(n), 1.0/6, steps), 0.2), w, 0.005*w)
	}
}

// block is 1 for 0.3 <= x <= 0.7 and 0 elsewhere, on 21 grid points.
func block() []float64 {
	u := make([]float64, 21)
	for j := 6; j <= 14; j++ {
		u[j] = 1
	}
	return u
}

func bounds(u []float64) (lo, hi float64) {
	lo, hi = u[0], u[0]
	for _, v := range u {
		lo, hi = math.Min(lo, v), math.Max(hi, v)
	}
	return lo, hi
}

// The explicit scheme keeps the bounds 0 and 1 for lambda <= 1/2 and leaves
// them for lambda = 0.55. The implicit scheme keeps them for every lambda.
func TestMaximumPrinciple(t *testing.T) {
	for k := 0; k <= 200; k++ {
		for _, l := range []float64{0.45, 0.5} {
			if lo, hi := bounds(Explicit(block(), l, k)); lo < 0 || hi > 1 {
				t.Errorf("explicit, lambda = %g, k = %d: %g, %g", l, k, lo, hi)
			}
		}
		for _, l := range []float64{0.55, 10, 1000} {
			if lo, hi := bounds(Implicit(block(), l, k)); lo < 0 || hi > 1 {
				t.Errorf("implicit, lambda = %g, k = %d: %g, %g", l, k, lo, hi)
			}
		}
	}
	lo, hi := bounds(Explicit(block(), 0.55, 20))
	near(t, "smallest", lo, -1.48, 0.005)
	near(t, "largest", hi, 2.73, 0.005)
}

// Part 2 of exr:pht-orders: the start 1 for 1/4 <= x <= 3/4 at the time 1/8.
// The order is 1 with the value 1 at the jumps, and 2 with the value 1/2.
func TestOrdersAtJump(t *testing.T) {
	exact := func(x float64) float64 {
		sum := 0.0
		for m := 1.0; m < 40; m++ {
			p := m * math.Pi
			b := 2 / p * (math.Cos(p/4) - math.Cos(3*p/4))
			sum += b * math.Exp(-p*p/8) * math.Sin(p*x)
		}
		return sum
	}
	run := func(n int, jump, lambda float64) float64 {
		u := make([]float64, n+1)
		for j := n / 4; j <= 3*n/4; j++ {
			u[j] = 1
		}
		u[n/4], u[3*n/4] = jump, jump
		u = Explicit(u, lambda, int(math.Round(float64(n*n)/8/lambda)))
		e := 0.0
		for j := range u {
			e = math.Max(e, math.Abs(u[j]-exact(float64(j)/float64(n))))
		}
		return e
	}
	near(t, "jump 1, n = 16", run(16, 1, 0.4), 2.33e-2, 1e-4)
	near(t, "jump 1, n = 128", run(128, 1, 0.4), 3.18e-3, 1e-5)
	near(t, "jump 1/2, n = 16", run(16, 0.5, 0.4), 2.30e-3, 1e-5)
	near(t, "jump 1/2, n = 128", run(128, 0.5, 0.4), 3.59e-5, 1e-7)
	near(t, "order for 1/6 and 1", math.Log2(run(64, 1, 1.0/6)/run(128, 1, 1.0/6)), 1, 0.02)
	near(t, "order for 1/6 and 1/2", math.Log2(run(64, 0.5, 1.0/6)/run(128, 0.5, 1.0/6)), 2, 0.02)
}
