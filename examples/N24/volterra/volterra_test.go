package volterra

import (
	"math"
	"math/cmplx"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.10f, want %.10f", name, got, want)
	}
}

// The table of Section 1.1, with -v.
func TestLamps(t *testing.T) {
	f := func(t float64) float64 { return t * math.Exp(-t) }
	const m = 1600
	h := RenewalDensity(f, 4, m)
	want := map[float64]float64{.5: .3161, 1: .4323, 2: .4908, 3: .4988, 4: .4998}
	for x, w := range want {
		i := int(x * m / 4)
		near(t, "h", h[i], (1-math.Exp(-2*x))/2, 1e-6)
		near(t, "h", h[i], w, 5e-5)
		t.Logf("t = %.1f: f = %.6f, program %.6f, exact %.6f", x, f(x), h[i], (1-math.Exp(-2*x))/2)
	}
	for _, m := range []int{40, 80, 160, 320} {
		v := RenewalDensity(f, 4, m)
		t.Logf("m = %3d: h(1) error %.2e", m, v[m/4]-(1-math.Exp(-2))/2)
	}
}

// The error of the trapezoid rule falls by about 4 when the step is halved.
func TestOrder(t *testing.T) {
	one := func(float64) float64 { return 1 }
	airy := func(t, s float64) float64 { return (t - s) * s }
	exact := 1.0 // the power series of the solution at 1
	term := 1.0
	for n := 1; n < 12; n++ {
		term /= float64(3 * n * (3*n - 1))
		exact += term
	}
	t.Logf("u(1) = %.10f", exact)
	last := 0.0
	for _, m := range []int{10, 20, 40, 80, 160} {
		u := Solve(one, airy, 1, m)
		e := u[m] - exact
		t.Logf("m = %3d: %.8f, error %.2e", m, u[m], e)
		if last != 0 && math.Abs(last/e-4) > 0.1 {
			t.Errorf("m = %d: quotient %.3f", m, last/e)
		}
		last = e
	}
}

func TestIterate(t *testing.T) {
	const m = 40
	fact := []float64{1, 1, 2, 6}
	c := Iterate(func(t, s float64) float64 { return 1 }, 1, m, 4)
	e := Iterate(func(t, s float64) float64 { return math.Exp(t - s) }, 1, m, 3)
	for l := 1; l <= 3; l++ {
		x := 0.75
		near(t, "k = 1", c[l-1][m][m/4], math.Pow(x, float64(l-1))/fact[l-1], 1e-3)
		near(t, "k = e^(t-s)", e[l-1][m][m/4], math.Exp(x)*math.Pow(x, float64(l-1))/fact[l-1], 1e-2)
	}
}

// The resolvents of k = c, k = -(t - s) and k = e^(t-s) give the solutions for
// g = 1: e^(ct), cos t and (1 + e^(2t))/2.
func TestResolvents(t *testing.T) {
	one := func(float64) float64 { return 1 }
	u := Solve(one, func(t, s float64) float64 { return -2 }, 1, 1000)
	near(t, "k = -2", u[1000], math.Exp(-2), 1e-6)
	u = Solve(one, func(t, s float64) float64 { return s - t }, 2, 1000)
	near(t, "k = -(t-s)", u[1000], math.Cos(2), 1e-6)
	u = Solve(one, func(t, s float64) float64 { return math.Exp(t - s) }, 1, 1000)
	near(t, "k = e^(t-s)", u[1000], (1+math.Exp(2))/2, 1e-5)
}

func TestMittagLeffler(t *testing.T) {
	for _, x := range []float64{-3, -1, 0, 0.5, 2} {
		near(t, "E_1", MittagLeffler(1, x), math.Exp(x), 1e-12)
		near(t, "E_1/2", MittagLeffler(.5, x), math.Exp(x*x)*math.Erfc(-x), 1e-11*math.Exp(x*x))
	}
	near(t, "E_2(4)", MittagLeffler(2, 4), math.Cosh(2), 1e-12)
	near(t, "E_2(-4)", MittagLeffler(2, -4), math.Cos(2), 1e-12)
	want := map[float64]float64{.1: .7236, 1: .4276, 4: .2554}
	for x, w := range want {
		near(t, "e^t erfc", MittagLeffler(.5, -math.Sqrt(x)), w, 5e-5)
	}
	// The series and the integral agree where both are accurate.
	for _, b := range []float64{.3, .5, .75, .9} {
		for _, x := range []float64{.2, 1, 2} {
			near(t, "integral", negativeAxis(b, x), MittagLeffler(b, -math.Pow(x, b)), 1e-11)
		}
	}
	near(t, "E_1/2(-20)", MittagLeffler(.5, -20), 1/(20*math.Sqrt(math.Pi))*(1-1/800.0+3/640000.0), 1e-9)
	for _, x := range []float64{.1, 1, 4} {
		t.Logf("t = %.1f: %.6f %.6f %.6f", x, MittagLeffler(.5, -math.Sqrt(x)),
			MittagLeffler(.75, -math.Pow(x, .75)), math.Exp(-x))
	}
}

func TestRenewal(t *testing.T) {
	for _, n := range []int{1, 2, 12} {
		c := float64(n) / 2 // the mean is 2
		h := RenewalDensity(Erlang(n, c), 12, 2400)
		for i := 0; i <= 2400; i += 100 {
			near(t, "Erlang", h[i], ErlangRenewal(n, c, float64(i)*12/2400), 2e-4)
		}
	}
}

// The life of a bulb with a normal law of mean 2, cut at 0 (exr:volt-normal-life).
func TestNormalLife(t *testing.T) {
	at := []float64{1, 2, 3, 4, 6, 8, 10, 20}
	cases := []struct {
		sigma, c, mean float64
		h              []float64
	}{
		{0.5, 1.000032, 2.000067, []float64{0.1080, 0.8082, 0.3167, 0.5966, 0.5256, 0.5046, 0.4998, 0.5000}},
		{1, 1.023280, 2.055248, []float64{0.2643, 0.5071, 0.5101, 0.4737, 0.4878, 0.4867, 0.4865, 0.4866}},
	}
	for _, v := range cases {
		c := 1 / (0.5 * math.Erfc(-2/(v.sigma*math.Sqrt2)))
		mean := 2 + c*v.sigma*math.Exp(-2/(v.sigma*v.sigma))/math.Sqrt(2*math.Pi)
		if math.Abs(c-v.c) > 1e-6 || math.Abs(mean-v.mean) > 1e-6 {
			t.Errorf("sigma %v: c %.6f, mean %.6f", v.sigma, c, mean)
		}
		f := func(x float64) float64 {
			return c * math.Exp(-(x-2)*(x-2)/(2*v.sigma*v.sigma)) / (v.sigma * math.Sqrt(2*math.Pi))
		}
		for _, m := range []int{100, 200} {
			h := RenewalDensity(f, 20, 20*m)
			for i, x := range at {
				if d := h[int(x)*m] - v.h[i]; math.Abs(d) > 6e-5 {
					t.Errorf("sigma %v, m %d: h(%v) = %.6f, want %.4f", v.sigma, m, x, h[int(x)*m], v.h[i])
				}
			}
			t.Logf("sigma %v: 1/mean %.6f, h(8) %.6f, h(10) %.6f, h(20) %.6f", v.sigma, 1/mean, h[8*m], h[10*m], h[20*m])
		}
	}
}

// The table of ex:volt-feedback, u = 1 + a * u with a(t) = -(c/2) t^2 e^(-t).
// The exact values are the residues of (1+z)^3 / (z ((1+z)^3 + c)) e^(zt).
func TestFeedback(t *testing.T) {
	at := []float64{2, 5, 10, 20, 30}
	want := map[float64][]float64{
		4:  {-0.0431, 0.4705, 0.2845, 0.1985, 0.1985},
		16: {-0.8200, -1.2592, -8.5781, 101.9982, -1140.6459},
	}
	const m = 200
	for c, w := range want {
		a := func(x float64) float64 { return -c / 2 * x * x * math.Exp(-x) }
		u := Solve(func(float64) float64 { return 1 }, func(t, s float64) float64 { return a(t - s) }, 10, 10*m)
		for i, x := range at {
			sum := complex(1/(1+c), 0)
			for j := 0; j < 3; j++ {
				z := cmplx.Rect(math.Cbrt(c), math.Pi*float64(2*j+1)/3) - 1
				sum += (1 + z) / (3 * z) * cmplx.Exp(z*complex(x, 0))
			}
			near(t, "exact u", real(sum), w[i], 5.1e-5)
			if x <= 10 {
				near(t, "program u", u[int(x)*m], real(sum), 2e-3)
			}
		}
	}
}

// The numbers of ex:volt-frozen.
func TestFrozen(t *testing.T) {
	near(t, "bound", math.Exp(5.05)*0.05*math.Exp(5), 1158, 0.5)
	near(t, "error", math.Exp(5.05)-math.Exp(5), 7.6, 0.05)
}
