package lti

import (
	"math"
	"math/cmplx"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.12g, want %.12g", name, got, want)
	}
}

func impulse(n int) []float64 {
	x := make([]float64, n)
	x[0] = 1
	return x
}

func sumsq(x []float64) float64 {
	s := 0.0
	for _, v := range x {
		s += v * v
	}
	return s
}

// The three smoothers of Section 1.1 as (b, a).
var (
	third = []float64{1. / 3, 1. / 3, 1. / 3}
	hann  = []float64{0.25, 0.5, 0.25}
	recB  = []float64{0.1}
	recA  = []float64{0.9}
)

// (1, 2, 3) * (1, −1) = (1, 1, 1, −3), and the weights (1/4, 1/2, 1/4) are the average of two neighbors applied twice.
func TestConvolve(t *testing.T) {
	for i, v := range Convolve([]float64{1, 2, 3}, []float64{1, -1}) {
		near(t, "(1,2,3)*(1,-1)", v, []float64{1, 1, 1, -3}[i], 0)
	}
	for i, v := range Convolve([]float64{0.5, 0.5}, []float64{0.5, 0.5}) {
		near(t, "square", v, hann[i], 0)
	}
	x := NewRand(1).Noise(50, 1)
	y, z := Filter(hann, nil, x), Convolve(x, hann)
	for n := range y {
		near(t, "Filter and Convolve", y[n], z[n], 1e-15)
	}
}

// The impulse response of the recursion is 0.1·0.9ⁿ. It has the sum 1, the energy 1/19 and the step response
// 1 − 0.9ⁿ⁺¹.
func TestRecursion(t *testing.T) {
	h := Filter(recB, recA, impulse(400))
	s := 0.0
	one := make([]float64, 400)
	for n := range one {
		one[n] = 1
	}
	step := Filter(recB, recA, one)
	for n, v := range h {
		near(t, "h", v, 0.1*math.Pow(0.9, float64(n)), 1e-15)
		s += v
		near(t, "step", step[n], 1-math.Pow(0.9, float64(n+1)), 1e-13)
	}
	near(t, "sum of h", s, 1, 1e-13)
	near(t, "energy of h", sumsq(h), 1./19, 1e-13)
	near(t, "energy of the third", sumsq(third), 1./3, 1e-15)
	near(t, "energy of 1/4, 1/2, 1/4", sumsq(hann), 0.375, 0)
}

// The gains of the three smoothers. The recursion has the gain 1/19 = −25.575 dB at π.
func TestGains(t *testing.T) {
	for w := -3.1; w <= 3.1; w += 0.1 {
		near(t, "third", cmplx.Abs(Response(third, nil, w)), math.Abs(1+2*math.Cos(w))/3, 1e-14)
		near(t, "hann", cmplx.Abs(Response(hann, nil, w)), math.Pow(math.Cos(w/2), 2), 1e-14)
		near(t, "recursion", cmplx.Abs(Response(recB, recA, w)), 0.1/math.Sqrt(1.81-1.8*math.Cos(w)), 1e-14)
	}
	near(t, "gain at pi", cmplx.Abs(Response(recB, recA, math.Pi)), 1./19, 1e-15)
	near(t, "gain at pi in dB", DB(cmplx.Abs(Response(recB, recA, math.Pi))), -25.575, 5e-4)
	r := Response(recB, recA, 2*math.Pi/100)
	near(t, "phase of the slow tone", cmplx.Phase(r), -0.507, 5e-4)
	near(t, "lag of the slow tone", -cmplx.Phase(r)*100/(2*math.Pi), 8.07, 5e-3)
	near(t, "group delay of the slow tone", GroupDelay(recB, recA, 2*math.Pi/100), 6.51, 5e-3)
	w := math.Acos((1.81 - 0.02) / 1.8)
	near(t, "half power", DB(cmplx.Abs(Response(recB, recA, w))), -3.0103, 1e-4)
	near(t, "frequency of half power", w, 0.105, 5e-4)
}

// The group delay of the recursion is a/(1−a) = 9 at 0 and −0.9/1.9 at π, and a symmetric filter with M + 1 taps has
// the delay M/2. The delay is minus the derivative of the phase.
func TestGroupDelay(t *testing.T) {
	near(t, "delay at 0", GroupDelay(recB, recA, 0), 9, 1e-12)
	near(t, "delay at pi", GroupDelay(recB, recA, math.Pi), -0.9/1.9, 1e-12)
	near(t, "delay of 1/4, 1/2, 1/4", GroupDelay(hann, nil, 1), 1, 1e-14)
	const d = 1e-5
	for w := 0.1; w < 3; w += 0.1 {
		q := (cmplx.Phase(Response(recB, recA, w+d)) - cmplx.Phase(Response(recB, recA, w-d))) / (2 * d)
		near(t, "delay by phases", GroupDelay(recB, recA, w), -q, 1e-8)
	}
}

// record returns the record of the opening: a cosine of period 100 with noise of standard deviation 0.4.
func record(n int) (s, x []float64) {
	s, x = make([]float64, n), NewRand(1).Noise(n, 0.4)
	for i := range s {
		s[i] = math.Cos(2 * math.Pi * float64(i) / 100)
		x[i] += s[i]
	}
	return s, x
}

// The root mean square errors of the three smoothers on the record, against the signal and against the signal moved
// by the delay of the smoother.
func TestSmoothers(t *testing.T) {
	const N, from = 400, 100
	s, x := record(N + 1)
	rms := func(y []float64, d int) float64 {
		e := 0.0
		for n := from; n < N; n++ {
			e += (y[n] - s[n-d]) * (y[n] - s[n-d])
		}
		return math.Sqrt(e / (N - from))
	}
	near(t, "record", rms(x, 0), 0.386, 5e-4)
	near(t, "third", rms(Filter(third, nil, x)[1:], 0), 0.217, 5e-4)
	near(t, "hann", rms(Filter(hann, nil, x)[1:], 0), 0.229, 5e-4)
	near(t, "recursion", rms(Filter(recB, recA, x), 0), 0.350, 5e-4)
	near(t, "recursion moved by 8", rms(Filter(recB, recA, x), 8), 0.128, 5e-4)
}

// The Barker code has the autocorrelation 13 at 0 and at most 1 in size elsewhere, which is 11.14 dB of gain.
func TestBarker(t *testing.T) {
	r := Autocorrelation(Barker13)
	near(t, "peak", r[0], 13, 0)
	for k := 1; k < 13; k++ {
		near(t, "side", r[k], float64((k+1)%2), 0)
	}
	near(t, "gain in dB", 10*math.Log10(13), 11.14, 5e-3)
	counts := []int{4, 4, 8, 4, 0, 4, 0, 0, 0, 4, 0, 4, 0, 0, 0}
	for i, want := range counts {
		if got := len(LowSides(i + 2)); got != want {
			t.Errorf("%d codes of length %d, want %d", got, i+2, want)
		}
	}
}

// The search for the code in noise of variance 1, at the position 90 of 200 samples, against the search for one pulse.
func TestFind(t *testing.T) {
	put := func(r *Rand, s []float64) []float64 {
		y := r.Noise(200, 1)
		for n, v := range s {
			y[90+n] += v
		}
		return y
	}
	y := put(NewRand(1), Barker13)
	k, size := Find(y, Barker13)
	c := Correlate(y, Barker13)
	second := 0.0
	for i, v := range c {
		if i != k {
			second = math.Max(second, math.Abs(v))
		}
	}
	if k != 90 {
		t.Errorf("found at %d", k)
	}
	near(t, "peak of the search", c[k], 16.23, 5e-3)
	near(t, "second value", second, 9.42, 5e-3)
	near(t, "size", size, 1.25, 5e-3)
	r := NewRand(1)
	code, pulse := 0, 0
	const runs = 5000
	for i := 0; i < runs; i++ {
		if k, _ := Find(put(r, Barker13), Barker13); k == 90 {
			code++
		}
		if k, _ := Find(put(r, []float64{1}), []float64{1}); k == 90 {
			pulse++
		}
	}
	near(t, "share found with the code", float64(code)/runs, 0.794, 5e-4)
	near(t, "share found with one pulse", float64(pulse)/runs, 0.051, 5e-4)
}

// The recursion of the circuit agrees with the exact solution, the sum of the charging curves of the single steps.
func TestCircuit(t *testing.T) {
	const T, RC = 1. / 8000, 1e-3
	x := NewRand(5).Noise(200, 1)
	v := Circuit(x, 0.7, T, RC)
	for n := range v {
		tn := float64(n) * T
		e := 0.7 * math.Exp(-tn/RC)
		for k := 0; k < n; k++ {
			s := float64(k) * T
			e += x[k] * (math.Exp(-(tn-s-T)/RC) - math.Exp(-(tn-s)/RC))
		}
		near(t, "v", v[n], e, 1e-12)
	}
	near(t, "factor", math.Exp(-T/RC), 0.8825, 5e-5)
	f := 1 / (2 * math.Pi * RC)
	near(t, "corner", f, 159.155, 5e-4)
	near(t, "gain at the corner", DB(1/cmplx.Abs(complex(1, 2*math.Pi*RC*f))), -3.0103, 1e-4)
	a := math.Exp(-T / RC)
	near(t, "circuit at 4000 Hz", DB(1/cmplx.Abs(complex(1, 2*math.Pi*RC*4000))), -28.01, 5e-3)
	near(t, "recursion at 4000 Hz", DB(cmplx.Abs(Response([]float64{1 - a}, []float64{a}, math.Pi))), -24.09, 5e-3)
}

// The filter 0.8ⁿcos(πn/3) has the sum of sizes 1.72/0.488 and a smaller largest gain.
func TestWorstInput(t *testing.T) {
	s := 0.0
	h := make([]float64, 300)
	for n := range h {
		h[n] = math.Pow(0.8, float64(n)) * math.Cos(math.Pi*float64(n)/3)
		s += math.Abs(h[n])
	}
	near(t, "norm", s, 1.72/0.488, 1e-12)
	g, at := 0.0, 0.0
	for w := 0.0; w < math.Pi; w += 1e-3 {
		if v := cmplx.Abs(Response(h, nil, w)); v > g {
			g, at = v, w
		}
	}
	near(t, "largest gain", g, 2.793, 5e-4)
	near(t, "place of the largest gain", at, 1.056, 1e-3)
}

// The Hilbert filter cut at N has a gain that tends to 1 away from 0 and π, and the sum of sizes grows like a logarithm.
func TestHilbert(t *testing.T) {
	for _, N := range []int{31, 127, 1001, 100001} {
		s, g := 0.0, 0.0
		for n := 1; n <= N; n += 2 {
			s += 4 / (math.Pi * float64(n))
			g += 4 / (math.Pi * float64(n)) * math.Sin(float64(n)*math.Pi/2)
		}
		top := 0.0
		for w := 1e-3; N < 200 && w < math.Pi; w += 1e-3 {
			v := 0.0
			for n := 1; n <= N; n += 2 {
				v += 4 / (math.Pi * float64(n)) * math.Sin(float64(n)*w)
			}
			top = math.Max(top, v)
		}
		if sum := map[int]float64{31: 3.02, 127: 3.90}[N]; sum != 0 {
			near(t, "sum of sizes", s, sum, 5e-3)
			near(t, "largest gain", top, 1.18, 5e-3)
		}
		near(t, "gain at π/2", g, 1, 1/float64(N))
	}
}
