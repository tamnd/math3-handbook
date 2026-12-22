package filters

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C6/lti"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.12g, want %.12g", name, got, want)
	}
}

// The two bands of the examples: the passband up to 0.45π and the stopband from 0.55π.
var bands = []Band{{0, 0.45 * math.Pi, 1, 1}, {0.55 * math.Pi, math.Pi, 0, 1}}

func attenuation(h []float64) float64 {
	e := Errors(h, bands)
	return -lti.DB(math.Max(e[0], e[1]))
}

// The peaks of the cut ideal filters with the cutoff π/2 for 21, 101 and 401 taps.
func TestGibbs(t *testing.T) {
	for i, M := range []int{20, 100, 400} {
		h, big := IdealTaps(M, math.Pi/2), 0.0
		for j := 7000; j <= 10000; j++ {
			big = math.Max(big, Amplitude(h, math.Pi*float64(j)/20000))
		}
		near(t, "peak", big, []float64{1.0912, 1.0896, 1.0895}[i], 5e-5)
	}
}

func TestKaiser(t *testing.T) {
	near(t, "cut ideal filter, 75 taps", attenuation(IdealTaps(74, math.Pi/2)), 26.23, 5e-3)
	beta, M := KaiserRule(60, 0.1*math.Pi)
	near(t, "beta", beta, 5.65326, 1e-9)
	near(t, "M", float64(M), 73, 0)
	near(t, "74 taps", attenuation(KaiserLowpass(0.45*math.Pi, 0.55*math.Pi, 60)), 59.26, 5e-3)
	h, w := IdealTaps(74, math.Pi/2), KaiserWindow(74, beta)
	for n := range h {
		h[n] *= w[n]
	}
	near(t, "75 taps", attenuation(h), 59.62, 5e-3)
	beta, M = KaiserRule(80, 0.05*math.Pi)
	near(t, "beta for 80 dB", beta, 7.857, 5e-4)
	near(t, "M for 80 dB", float64(M), 201, 0)
	beta, M = KaiserRule(40, 0.05*math.Pi)
	near(t, "beta for 40 dB", beta, 3.395, 5e-4)
	near(t, "M for 40 dB", float64(M), 90, 0)
}

// Equal weights at all frequencies give the cut ideal filter. Without a weight on the transition band the filter is
// another one, and it needs 83 taps for 60 dB.
func TestLeastSquares(t *testing.T) {
	h := LeastSquares(10, []Band{{0, 1, 1, 1}, {1, math.Pi, 0, 1}})
	for n, v := range IdealTaps(20, 1) {
		near(t, "cut ideal filter", h[n], v, 1e-14)
	}
	for _, c := range [][2]float64{{16, 25.39}, {33, 49.80}, {37, 55.26}, {39, 57.99}, {41, 60.72}} {
		near(t, "attenuation", attenuation(LeastSquares(int(c[0]), bands)), c[1], 5e-3)
	}
}

func TestExchange(t *testing.T) {
	for _, c := range [][2]float64{{15, 33.44}, {16, 33.44}, {31, 58.01}, {32, 58.01}, {33, 60.99}} {
		K := int(c[0])
		h, level, ref, steps := Exchange(K, bands, 200)
		near(t, "level", -lti.DB(level), c[1], 5e-3)
		near(t, "attenuation", attenuation(h), c[1], 0.01)
		if len(h) != 2*K+1 || len(ref) != K+2 || steps > 20 {
			t.Errorf("%d taps, %d extrema, %d steps", len(h), len(ref), steps)
		}
		for i, w := range ref {
			b, s := bands[0], float64(1-2*(i%2))
			if w > 0.5*math.Pi {
				b = bands[1]
			}
			e := (b.Want - Amplitude(h, w)) * s
			near(t, "extremum", math.Abs(e), level, 1e-10)
			if i > 0 {
				p := bands[0]
				if ref[i-1] > 0.5*math.Pi {
					p = bands[1]
				}
				if (p.Want-Amplitude(h, ref[i-1]))*(-s)*e < 0 {
					t.Errorf("no alternation at %d", i)
				}
			}
		}
		if K%2 == 0 {
			near(t, "end tap", h[0], 0, 1e-7)
		}
	}
}

// A signal with the covariance 0.9^|k| in white noise with variance 1.
func TestWiener(t *testing.T) {
	r := func(k int) float64 {
		v := math.Pow(0.9, math.Abs(float64(k)))
		if k == 0 {
			v++
		}
		return v
	}
	h, e := Wiener(r, []float64{0.9, 1, 0.9}, 1)
	for k, v := range []float64{0.225, 0.2975, 0.225} {
		near(t, "three taps", h[k], v, 1e-14)
	}
	near(t, "error, three taps", e, 0.2975, 1e-14)
	h, e = Wiener(r, []float64{1, 0.9}, 1)
	near(t, "h[0]", h[0], 1.19/3.19, 1e-14)
	near(t, "h[1]", h[1], 0.9/3.19, 1e-14)
	near(t, "error, two taps", e, 1.19/3.19, 1e-14)
	c := make([]float64, 21)
	for k := range c {
		c[k] = math.Pow(0.9, math.Abs(float64(k-10)))
	}
	_, e = Wiener(r, c, 1)
	near(t, "error, 21 taps", e, 0.21796, 5e-6)
	a, rho := 0.19/math.Sqrt(0.76), (2-math.Sqrt(0.76))/1.8
	near(t, "error, all taps", a, 0.217945, 5e-7)
	near(t, "rho", rho, 0.6268, 5e-5)
	s := 0.0
	for k := -200; k <= 200; k++ {
		s += a * math.Pow(rho, math.Abs(float64(k)))
	}
	near(t, "sum of all taps", s, 0.95, 1e-14)
}

// The echo path of ex:fltr-echo.
var echo = []float64{0, 0, 0.5, 0, 0, -0.25, 0, 0.125}

func distance(h []float64) float64 {
	s := 0.0
	for k, v := range h {
		s += (v - echo[k]) * (v - echo[k])
	}
	return math.Sqrt(s)
}

func TestLMS(t *testing.T) {
	x := lti.NewRand(1).Noise(1000, 1)
	d := lti.Filter(echo, nil, x)
	for i, n := range []int{50, 100, 200} {
		for j, mu := range []float64{0.02, 0.1} {
			h, _ := LMS(x[:n], d[:n], 8, mu)
			want := [][]float64{{0.223, 0.0120}, {0.0642, 5.61e-4}, {0.00783, 7.80e-8}}[i][j]
			near(t, "distance", distance(h), want, 6e-3*want)
		}
	}
	if h, _ := LMS(x[:100], d[:100], 8, 0.4); distance(h) < 1e8 {
		t.Errorf("mu = 0.4 has the distance %g after 100 steps", distance(h))
	}
	h, _ := LMS(x[:500], d[:500], 8, 0.1)
	if distance(h) > 1e-3 {
		t.Errorf("distance %g after 500 steps", distance(h))
	}
}
