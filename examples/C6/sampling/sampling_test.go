package sampling

import (
	"math"
	"math/rand/v2"
	"testing"
)

const pi = math.Pi

func near(t *testing.T, name string, got, value, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-value) > tol {
		t.Errorf("%s = %.10g, want %.10g", name, got, value)
	}
}

func atMost(t *testing.T, name string, got, bound float64) {
	t.Helper()
	if !(got <= bound) {
		t.Errorf("%s = %.6g, not at most %.6g", name, got, bound)
	}
}

func TestFold(t *testing.T) {
	const F = 8000
	for _, c := range []struct{ nu, folded, sign float64 }{
		{7000, 1000, -1}, {5000, 3000, -1}, {4500, 3500, -1}, {9000, 1000, 1},
		{440, 440, 1}, {4000, 4000, 1}, {8000, 0, 1}, {12000, 4000, 1}, {19000, 3000, 1},
	} {
		a, s := Fold(c.nu, F)
		if a != c.folded || s != c.sign {
			t.Errorf("Fold(%g) = %g, %g", c.nu, a, s)
		}
		for n := range 50 {
			x := 2 * pi * float64(n) / F
			near(t, "cos", math.Cos(c.nu*x), math.Cos(a*x), 1e-9)
			near(t, "sin", math.Sin(c.nu*x), s*math.Sin(a*x), 1e-9)
		}
	}
	// The wheel: 24 pictures a second, 23 turns a second.
	a, s := Fold(23, 24)
	if a != 1 || s != -1 {
		t.Errorf("wheel: %g, %g", a, s)
	}
}

func TestLostSample(t *testing.T) {
	f := func(t float64) float64 { return Sinc(t/4) * Sinc(t/4) }
	for i, value := range []float64{1.0320, 0.9938, 1.0021, 0.9991} {
		near(t, "partial sum", LostSample(f, 2, 2*i+1), value, 5.1e-5)
	}
	near(t, "lost sample", LostSample(f, 2, 2000), 1, 1e-6)
	g := func(t float64) float64 { return Sinc(t/6) * Sinc(t/6) }
	near(t, "lost sample at 3", LostSample(g, 3, 3000), 1, 1e-6)
}

// smallestEigenvalue returns the smallest eigenvalue of I - A for K lost
// samples in a row, where A has the entries sinc((j-k)/lambda)/lambda. It uses
// inverse iteration, and the matrix is symmetric and positive definite.
func smallestEigenvalue(K int, lambda float64) float64 {
	v := make([]float64, K)
	for i := range v {
		v[i] = 1 + float64(i%2)
	}
	size := 0.0
	for range 30 {
		m := make([][]float64, K)
		for j := range m {
			m[j] = make([]float64, K+1)
			for k := range K {
				m[j][k] = -Sinc(float64(j-k)/lambda) / lambda
			}
			m[j][j]++
			m[j][K] = v[j]
		}
		for p := range K {
			for j := p + 1; j < K; j++ {
				q := m[j][p] / m[p][p]
				for k := p; k <= K; k++ {
					m[j][k] -= q * m[p][k]
				}
			}
		}
		size = 0
		for j := K - 1; j >= 0; j-- {
			s := m[j][K]
			for k := j + 1; k < K; k++ {
				s -= m[j][k] * v[k]
			}
			v[j] = s / m[j][j]
			size += v[j] * v[j]
		}
		size = math.Sqrt(size)
		for j := range v {
			v[j] /= size
		}
	}
	return 1 / size
}

func TestOversampling(t *testing.T) {
	near(t, "one lost sample", smallestEigenvalue(1, 2), 0.5, 1e-12)
	near(t, "ten lost samples", smallestEigenvalue(10, 2), 5.4355e-7, 1e-11)
	for _, c := range []struct {
		N     int
		value float64
	}{{10, 2.7465}, {1000, 5.6479}} {
		s := 0.0
		for n := -c.N; n <= c.N; n++ {
			s += math.Abs(Sinc(0.5 - float64(n)))
		}
		near(t, "sum of the sizes of sinc", s, c.value, 5.1e-5)
	}
}

// testFunction is band-limited to [-1/2, 1/2], and its size is at most 1.
func testFunction(t float64) float64 {
	return 0.8*Sinc(t) - 0.5*Sinc(t-2)
}

// variation returns the integral of |g'| over the line for the kernel g.
func variation() float64 {
	const R, step = 400, 1e-3
	s, last := 0.0, Kernel(0)
	for i := 1; i <= R/step; i++ {
		v := Kernel(float64(i) * step)
		s += math.Abs(v - last)
		last = v
	}
	// The tail of |g'| has a mean of c/t^2, which adds c/R.
	c := 0.0
	const M = 100000
	for i := range M {
		x := 2 * float64(i) / M
		c += math.Abs(2*pi*math.Cos(2*pi*x)*math.Sin(pi*x)+pi*math.Sin(2*pi*x)*math.Cos(pi*x)) / (pi * pi) / M
	}
	return 2 * (s + c/R)
}

// signError is SigmaDeltaError for the bits that are the signs of the samples.
func signError(f func(float64) float64, F, T float64) float64 {
	n0 := int(F * T)
	q := make([]float64, 2*n0+1)
	for n := range q {
		q[n] = 1
		if f(float64(n-n0)/F) < 0 {
			q[n] = -1
		}
	}
	worst := 0.0
	for i := range 801 {
		x := -4 + float64(i)/100
		worst = math.Max(worst, math.Abs(f(x)-Decode(q, n0, F, x)))
	}
	return worst
}

func TestSigmaDelta(t *testing.T) {
	// The constant 0.4 in units of 1/10. At step 5 the state plus the input is exactly 0, and
	// a sum of numbers of type float64 can miss that, so the loop uses integers.
	state, bits, sum := 0, "", 0
	for range 10 {
		v := state + 4
		if v >= 0 {
			state, bits, sum = v-10, bits+"+", sum+1
		} else {
			state, bits, sum = v+10, bits+"-", sum-1
		}
		t.Log("state", state)
	}
	if bits != "+-+++-++-+" || sum != 4 || state != 0 {
		t.Errorf("bits %s, sum %d, state %d", bits, sum, state)
	}

	r := rand.New(rand.NewPCG(1, 2))
	x := make([]float64, 1000000)
	for i := range x {
		x[i] = 2*r.Float64() - 1
	}
	q, u := SigmaDelta(x, 0.3)
	last := 0.3
	for i := range x {
		if math.Abs(u[i]) > 1 || math.Abs(q[i]) != 1 {
			t.Fatalf("state %g at step %d", u[i], i)
		}
		near(t, "difference", u[i]-last, x[i]-q[i], 1e-12)
		last = u[i]
	}

	size := 0.0
	for i := -4000; i <= 4000; i++ {
		size = math.Max(size, math.Abs(testFunction(float64(i)/200)))
	}
	near(t, "size of the test function", size, 0.8128, 5.1e-5)
	C := variation()
	t.Logf("largest value %.4f, C = %.4f", size, C)
	near(t, "C", C, 5.298, 1e-3)
	printed := []float64{0.2126, 0.0832, 0.0264, 0.0081, 0.0051}
	noMemory := []float64{1.2207, 1.2133, 1.2113, 1.2108, 1.2105}
	for i, lambda := range []float64{8, 16, 32, 64, 128} {
		e := SigmaDeltaError(testFunction, lambda, 30)
		near(t, "printed error", e, printed[i], 5.1e-5)
		near(t, "error without memory", signError(testFunction, lambda, 30), noMemory[i], 5.1e-5)
		t.Logf("lambda %4g: error %.4f, bound %.4f", lambda, e, C/lambda)
		atMost(t, "sigma-delta error", e, C/lambda)
	}
}

func TestQuantizer(t *testing.T) {
	// A full sine with B bits has the amplitude 2^(B-1) steps.
	for _, B := range []float64{8, 16} {
		a := math.Pow(2, B-1)
		x := make([]float64, 200000)
		for n := range x {
			x[n] = a * math.Sin(2*pi*float64(n)*0.054321987)
		}
		rule := 10 * math.Log10(1.5*math.Pow(4, B))
		got := SNR(x, 1)
		t.Logf("B = %g: rule %.2f dB, measured %.2f dB", B, rule, got)
		near(t, "SNR", got, rule, 0.2)
		if B == 8 {
			near(t, "printed SNR", got, 50.02, 5.1e-3)
		}
	}
	near(t, "8 bits", 10*math.Log10(1.5*math.Pow(4, 8)), 49.9, 0.05)
	near(t, "hold at F/2", 20*math.Log10(Sinc(0.5)), -3.9224, 5e-5)
}

func TestDither(t *testing.T) {
	// The tone 0.4 sin has only zeros after rounding. With dither the mean
	// over many passes is the tone.
	r := rand.New(rand.NewPCG(3, 4))
	const passes, N = 40000, 16
	var plain, mean, err2, cross, power float64
	for n := range N {
		x := 0.4 * math.Sin(2*pi*float64(n)/N)
		plain = math.Max(plain, math.Abs(Round(x, 1)))
		m := 0.0
		for range passes {
			d := r.Float64() - 0.5
			e := Round(x+d, 1) - d - x
			m += Round(x+d, 1)
			err2 += e * e / (passes * N)
			cross += e * x / (passes * N)
			power += x * x / (passes * N)
			atMost(t, "size of the error", math.Abs(e), 0.5+1e-12)
		}
		mean = math.Max(mean, math.Abs(m/passes-x))
	}
	if plain != 0 {
		t.Errorf("rounded quiet tone is not 0")
	}
	atMost(t, "distance of the mean from the tone", mean, 0.015)
	near(t, "mean square of the error", err2, 1.0/12, 1e-3)
	near(t, "error times input", cross, 0, 1e-3)
	t.Logf("mean square %.5f, 1/12 = %.5f, power of the tone %.3f", err2, 1.0/12, power)
}

func TestIrregular(t *testing.T) {
	const K = 8
	r := rand.New(rand.NewPCG(5, 6))
	f := make(Trig, 2*K+1)
	for i := range f {
		f[i] = complex(r.NormFloat64(), r.NormFloat64())
	}
	worst := 0.0
	for range 20 {
		// 28 times: a grid of step 1/28 and a random shift of each time.
		const N = 28
		times := make([]float64, N)
		y := make([]complex128, N)
		for j := range times {
			times[j] = (float64(j) + 0.5 + 0.6*(r.Float64()-0.5)) / N
			y[j] = f.At(times[j])
		}
		delta := 1 + times[0] - times[N-1]
		for j := 1; j < N; j++ {
			delta = math.Max(delta, times[j]-times[j-1])
		}
		factor := delta * 2 * K
		if factor >= 1 {
			t.Fatalf("factor %g", factor)
		}
		all := Irregular(times, y, K, 12)
		for i := 1; i < len(all); i++ {
			q := all[i].Dist(f) / all[i-1].Dist(f)
			worst = math.Max(worst, q/factor)
			atMost(t, "fall of the error", q, factor)
		}
		t.Logf("factor %.3f, relative error after 12 steps %.2e", factor, all[12].Dist(f)/all[0].Dist(f))
	}
	t.Logf("largest measured quotient over the bound: %.3f", worst)
}

func TestResample(t *testing.T) {
	// A tone of 1000 Hz at 8000 samples a second, changed to 12000.
	const M = 60
	h := make([]float64, 2*M+1)
	for i := range h {
		u := float64(i - M)
		w := 0.5 + 0.5*math.Cos(pi*u/(M+1))
		h[i] = Sinc(u/3) * w
	}
	x := make([]float64, 200)
	for n := range x {
		x[n] = math.Cos(2 * pi * 1000 * float64(n) / 8000)
	}
	y := Resample(x, h, 3, 2)
	for n := 40; n < 250; n++ {
		near(t, "resampled tone", y[n], math.Cos(2*pi*1000*float64(n)/12000), 2e-3)
	}
}
