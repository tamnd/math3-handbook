package fourier

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/N8/pde"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.12g, want %.12g", name, got, want)
	}
}

func grid(n int, length float64, f func(float64) float64) []complex128 {
	u := make([]complex128, n)
	for j := range u {
		u[j] = complex(f(length*(float64(j)/float64(n)-0.5)), 0)
	}
	return u
}

// A trigonometric polynomial with |j| <= 5 over the period 3. Each mode of
// the solution is known, and the solver has no error besides rounding.
func TestExactInTime(t *testing.T) {
	const n, length, time, mu = 64, 3.0, 7.3, 1.5
	amp := []float64{0.4, 1, 0, -0.5, 0.25, 2}
	sum := func(w func(k float64) float64) func(float64) float64 {
		return func(x float64) float64 {
			s := 0.0
			for j, a := range amp {
				k := 2 * math.Pi * float64(j) / length
				s += a * w(k) * math.Cos(k*x+float64(j))
			}
			return s
		}
	}
	g := grid(n, length, sum(func(float64) float64 { return 1 }))
	h := grid(n, length, sum(func(k float64) float64 { return 1 - k }))
	cases := map[string]struct {
		f    Factors
		mode func(k float64) float64
	}{
		"heat": {Heat, func(k float64) float64 { return math.Exp(-k * k * time) }},
		"wave": {Wave, func(k float64) float64 {
			if k == 0 {
				return 1 + time
			}
			return math.Cos(k*time) + (1-k)*math.Sin(k*time)/k
		}},
		"klein-gordon": {KleinGordon(mu), func(k float64) float64 {
			w := math.Sqrt(k*k + mu*mu)
			return math.Cos(w*time) + (1-k)*math.Sin(w*time)/w
		}},
	}
	for name, c := range cases {
		u, want := Solve(g, h, length, time, c.f), grid(n, length, sum(c.mode))
		for j := range u {
			near(t, name, real(u[j]), real(want[j]), 1e-12)
			near(t, name, imag(u[j]), 0, 1e-12)
		}
	}
}

// energy returns the energy of the Klein-Gordon equation over one period at
// the time t, by Parseval's identity for the coefficients.
func energy(g, h []complex128, length, t, mu float64) float64 {
	n := float64(len(g))
	c, d := pde.Forward(g), pde.Forward(h)
	e := 0.0
	for j := range c {
		k := 2 * math.Pi * pde.Freq(j, len(c), length)
		w := math.Hypot(k, mu)
		cos, sin := complex(math.Cos(w*t), 0), complex(math.Sin(w*t), 0)
		u := complex(w, 0)*cos*c[j] + sin*d[j]
		v := -complex(w, 0)*sin*c[j] + cos*d[j]
		e += real(u)*real(u) + imag(u)*imag(u) + real(v)*real(v) + imag(v)*imag(v)
	}
	return e / 2 * length / (n * n)
}

func TestEnergy(t *testing.T) {
	const n, length, mu = 256, 20.0, 4.0
	g := grid(n, length, func(x float64) float64 { return math.Exp(-x * x) })
	h := grid(n, length, func(x float64) float64 { return x * math.Exp(-x*x) })
	// (1 + mu^2) sqrt(pi/2) for g and sqrt(pi/2)/4 for h, halved.
	want := (1 + mu*mu + 0.25) * math.Sqrt(math.Pi/2) / 2
	for _, s := range []float64{0, 0.3, 1, 5, 50} {
		near(t, "energy formula", energy(g, h, length, s, mu), want, 1e-10)
	}
	// The energy from the output of the solver, with a central difference
	// quotient in time.
	for _, s := range []float64{0.3, 5} {
		const d = 1e-5
		u := Solve(g, h, length, s, KleinGordon(mu))
		p, m := Solve(g, h, length, s+d, KleinGordon(mu)), Solve(g, h, length, s-d, KleinGordon(mu))
		v := make([]complex128, n)
		for j := range v {
			v[j] = (p[j] - m[j]) / (2 * d)
		}
		near(t, "energy of the output", energy(u, v, length, 0, mu), want, 1e-6)
	}
}

func heat(x, t float64) float64 {
	return math.Exp(-x*x/(1+4*t)) / math.Sqrt(1+4*t)
}

// The error from the period for g = exp(-x^2), exr:pfs-period and
// eq:pfs-period-error.
func TestPeriod(t *testing.T) {
	const n = 256
	run := func(length, time float64) (worst, center, formula float64) {
		g := grid(n, length, func(x float64) float64 { return math.Exp(-x * x) })
		u := Solve(g, make([]complex128, n), length, time, Heat)
		for j := range u {
			x := length * (float64(j)/n - 0.5)
			worst = math.Max(worst, math.Abs(real(u[j])-heat(x, time)))
		}
		return worst, real(u[n/2]) - heat(0, time), heat(length/2, time)
	}
	for _, l := range []float64{8, 12, 16, 20} {
		w, _, f := run(l, 1)
		t.Logf("period %g: error %.3e, formula %.3e", l, w, f)
		near(t, "error/formula", w/f, 1, 0.01)
	}
	_, c, _ := run(8, 1)
	t.Logf("center, period 8: %.3e, two copies %.3e", c, 2*heat(8, 1))
	near(t, "center", c/(2*heat(8, 1)), 1, 1e-3)
	for _, l := range []float64{28, 29, 30, 32} {
		w, _, f := run(l, 4)
		t.Logf("t = 4, period %g: error %.3e, formula %.3e", l, w, f)
	}
}

// Data that vanish for |x| > a give no error for |x| <= b while
// t <= period - a - b, and an error soon after.
func TestWavePeriod(t *testing.T) {
	const n, length, a, b = 1024, 16.0, 1.0, 3.0
	bump := func(x float64) float64 {
		if math.Abs(x) >= a {
			return 0
		}
		return math.Exp(4 - 4/(1-x*x))
	}
	g := grid(n, length, bump)
	run := func(time float64) float64 {
		u, e := Solve(g, make([]complex128, n), length, time, Wave), 0.0
		for j := range u {
			if x := length * (float64(j)/n - 0.5); math.Abs(x) <= b {
				e = math.Max(e, math.Abs(real(u[j])-(bump(x+time)+bump(x-time))/2))
			}
		}
		return e
	}
	near(t, "before", run(length-a-b), 0, 1e-9)
	if e := run(length - b); e < 0.49 {
		t.Errorf("after: error %g", e)
	}
}

func TestWeights(t *testing.T) {
	for m := 0; m <= 6; m++ {
		x := make([]float64, m+1)
		for j := range x {
			x[j] = float64(j) - 1.5 + 0.1*float64(j*j)
		}
		a := Weights(x)
		for q := 0; q < m; q++ {
			near(t, "lower power", Moment(a, x, q), 0, 1e-10)
		}
		near(t, "power m", Moment(a, x, m), 1, 1e-10)
	}
	for j, w := range []float64{0.5, -1, 0.5} {
		near(t, "fig:pfs-shift", Weights([]float64{1, 2, 3})[j], w, 0)
	}
	// exr:pfs-three-weights: the power 3 gives the sum of the numbers.
	x := []float64{0.3, 1.7, 4}
	near(t, "power 3", Moment(Weights(x), x, 3), 6, 1e-12)
}
