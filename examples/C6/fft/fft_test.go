package fft

import (
	"math"
	"math/cmplx"
	"testing"
)

const pi = math.Pi

func near(t *testing.T, name string, got, value, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-value) > tol {
		t.Errorf("%s = %.10g, want %.10g", name, got, value)
	}
}

func agree(t *testing.T, name string, x, y []complex128, tol float64) {
	t.Helper()
	if len(x) != len(y) {
		t.Fatalf("%s: lengths %d and %d", name, len(x), len(y))
	}
	for k := range x {
		if !(cmplx.Abs(x[k]-y[k]) <= tol) {
			t.Fatalf("%s: length %d, bin %d: %v and %v", name, len(x), k, x[k], y[k])
		}
	}
}

// record returns n complex values in the unit square.
func record(r *Rand, n int) []complex128 {
	x := make([]complex128, n)
	for i := range x {
		re := r.Float()
		x[i] = complex(re, r.Float()) / complex(float64(n), 0)
	}
	return x
}

func reals(x []complex128) []float64 {
	y := make([]float64, len(x))
	for i, v := range x {
		y[i] = real(v)
	}
	return y
}

func TestTransforms(t *testing.T) {
	r := NewRand(1)
	for n := 1; n <= 200; n++ {
		x := record(r, n)
		X := DFT(x)
		agree(t, "Mixed", Mixed(x), X, 1e-12)
		agree(t, "Bluestein", Bluestein(x), X, 1e-12)
		agree(t, "Inverse", Inverse(X), x, 1e-12)
		if n%2 == 0 {
			y := reals(x)
			agree(t, "Real", Real(y), DFT(complexes(y, n)), 1e-12)
		}
	}
	x := record(r, 1009)
	agree(t, "Bluestein 1009", Bluestein(x), DFT(x), 1e-12)
}

func TestLengthSix(t *testing.T) {
	s := math.Sqrt(3)
	x := []float64{0, 1, 2, 3, 4, 5}
	agree(t, "even part", Mixed(complexes([]float64{0, 2, 4}, 3)), []complex128{6, complex(-3, s), complex(-3, -s)}, 1e-13)
	agree(t, "odd part", Mixed(complexes([]float64{1, 3, 5}, 3)), []complex128{9, complex(-3, s), complex(-3, -s)}, 1e-13)
	X := []complex128{15, complex(-3, 3*s), complex(-3, s), -3, complex(-3, -s), complex(-3, -3*s)}
	agree(t, "length 6", Mixed(complexes(x, 6)), X, 1e-13)
	agree(t, "length 6 from length 3", Real(x), X, 1e-13)
	// The exercise with four ones and four zeros.
	Y := Mixed(complexes([]float64{1, 1, 1, 1}, 8))
	for k, v := range []float64{4, 2.6131, 0, 1.0824, 0, 1.0824, 0, 2.6131} {
		near(t, "size", cmplx.Abs(Y[k]), v, 5e-5)
	}
	near(t, "2.6131", 1/math.Sin(pi/8), 2.6131, 5e-5)
	near(t, "1.0824", 1/math.Sin(3*pi/8), 1.0824, 5e-5)
}

// TestLengthFive follows the example by hand: 2πi/5-steps, the chirp and its period.
func TestLengthFive(t *testing.T) {
	X := Bluestein(complexes([]float64{0, 1, 2, 3, 4}, 5))
	near(t, "Re X[1]", real(X[1]), -2.5, 1e-12)
	near(t, "Im X[1]", imag(X[1]), 3.4410, 5e-5)
	near(t, "Im X[2]", imag(X[2]), 0.8123, 5e-5)
	for n, v := range []int{0, 1, 4, 9, 6} {
		if n*n%10 != v {
			t.Errorf("%d² mod 10 = %d", n, n*n%10)
		}
	}
	if PowerOfTwo(9) != 16 || PowerOfTwo(2017) != 2048 || PowerOfTwo(16) != 16 || PowerOfTwo(1) != 1 {
		t.Error("PowerOfTwo")
	}
	for N := 1; N < 40; N++ {
		sign := complex(float64(1-2*(N%2)), 0)
		for n := range 3 * N {
			a, b := root(n*n, 2*N), root((n+N)*(n+N), 2*N)
			if cmplx.Abs(b-sign*a) > 1e-12 {
				t.Fatalf("chirp of length %d at %d", N, n)
			}
		}
	}
}

func TestCounts(t *testing.T) {
	for n := 2; n <= 2000; n++ {
		sum, r := 0, 0
		for m := n; m > 1; m /= factor(m) {
			sum += factor(m)
			r++
		}
		if MixedCount(n) != n*(sum+r-1) {
			t.Fatalf("MixedCount(%d) = %d", n, MixedCount(n))
		}
	}
	for _, c := range [][3]int{
		{MixedCount(1000), 26000, 0}, {MixedCount(1009), 1018081, 0}, {BluesteinCount(1009), 26594, 0}, {2*MixedCount(2048) + 2048 + 2*1009, 135138, 0},
		{MixedCount(1024), 29696, 0}, {MixedCount(199), 39601, 0}, {BluesteinCount(199), 5518, 0},
		{MixedCount(360), 7920, 0}, {MixedCount(12), 108, 0}, {MixedCount(1008), 27216, 0}, {SplitRadixCount(1024), 34824, 0}, {Radix2Count(1024), 40976, 0},
	} {
		if c[0] != c[1] {
			t.Errorf("count %d, want %d", c[0], c[1])
		}
	}
	for s := 1; s <= 20; s++ {
		n := 1 << s
		if SplitRadixCount(n) != 4*n*s-6*n+8 || (s > 1 && Radix2Count(n) != 5*n*s-10*n+16) {
			t.Errorf("counts of length %d: %d, %d", n, SplitRadixCount(n), Radix2Count(n))
		}
	}
	if 5*1024*10 != 51200 {
		t.Error("plain count")
	}
	near(t, "saving", 1-34824.0/40976, 0.15, 0.001)
}

// peaks returns the frequencies of the local maxima of |x̂| between 430 and 455 Hz that reach half of the largest one.
func peaks(x []float64) []float64 {
	const step = 0.1
	var v []float64
	for f := 430.0; f < 455; f += step {
		v = append(v, cmplx.Abs(At(x, f*float64(len(x))/8000)))
	}
	top, out := v[Largest(v, 0, len(v))], []float64(nil)
	for i := 1; i+1 < len(v); i++ {
		if v[i] > v[i-1] && v[i] > v[i+1] && v[i] > top/2 {
			out = append(out, 430+step*float64(i))
		}
	}
	return out
}

func plus(x, y []float64) []float64 {
	z := make([]float64, len(x))
	for n := range z {
		z[n] = x[n] + y[n]
	}
	return z
}

func amplitudes(x, w []float64, L int) []float64 {
	X := Mixed(complexes(Times(x, w), L))
	a := make([]float64, L/2)
	s := dot(w, Rectangular(len(w)))
	for k := range a {
		a[k] = 2 * cmplx.Abs(X[k]) / s
	}
	return a
}

func TestOpening(t *testing.T) {
	near(t, "bin distance", 8000.0/1024, 7.8125, 0)
	near(t, "position", 440.0*1024/8000, 56.32, 1e-12)
	near(t, "exercise", 44100.0/4096, 10.7666, 5e-5)
	near(t, "exercise position", 440.0*4096/44100, 40.87, 5e-3)
	x := Tone(1024, 1, 440, 8000, 0)
	a := amplitudes(x, Rectangular(1024), 1024)
	k := Largest(a, 0, 512)
	near(t, "largest bin", float64(k), 56, 0)
	near(t, "its frequency", float64(k)*7.8125, 437.5, 0)
	near(t, "a[56]", a[56], 0.840, 5e-4)
	near(t, "a[57]", a[57], 0.395, 5e-4)
	near(t, "a[100]", a[100], 0.0066, 5e-5)
	b := amplitudes(x, Rectangular(1024), 4096)
	k = Largest(b, 0, 2048)
	near(t, "largest bin of 4096", float64(k), 225, 0)
	near(t, "its frequency", float64(k)*8000/4096, 439.45, 5e-3)
	for i := range a {
		near(t, "padding keeps the bins", b[4*i], a[i], 1e-12)
	}
	two := func(N int) []float64 {
		return peaks(plus(Tone(N, 1, 440, 8000, 0), Tone(N, 1, 442, 8000, 0)))
	}
	p, q := two(1024), two(4096)
	if len(p) != 1 || len(q) != 2 {
		t.Fatal("peaks", p, q)
	}
	near(t, "single peak", p[0], 441.0, 0.051)
	near(t, "first peak", q[0], 439.7, 0.051)
	near(t, "second peak", q[1], 442.3, 0.051)
}

func TestWindows(t *testing.T) {
	names := []string{"rectangular", "Hann", "Hamming", "Blackman", "Kaiser"}
	list := func(N int) [][]float64 {
		return [][]float64{Rectangular(N), Hann(N), Hamming(N), Blackman(N), Kaiser(N, 8.6)}
	}
	table := []Measures{
		{2, -13.25, -3.92, 1}, {4, -31.47, -1.42, 1.50}, {4, -42.45, -1.75, 1.36}, {6, -58.11, -1.10, 1.73}, {5.83, -63.37, -1.11, 1.72},
	}
	for i, w := range list(64) {
		m := Measure(w)
		near(t, names[i]+" width", m.Width, table[i].Width, 5e-3)
		near(t, names[i]+" side lobe", m.SideLobe, table[i].SideLobe, 5e-3)
		near(t, names[i]+" loss", m.Loss, table[i].Loss, 5e-3)
		near(t, names[i]+" noise", m.Noise, table[i].Noise, 5e-3)
		for n := 1; n < 64; n++ {
			near(t, "symmetry", w[n], w[64-n], 1e-14)
		}
	}
	near(t, "Hann noise bandwidth", DB(math.Sqrt(1.5)), 1.76, 5e-3)
	near(t, "first Kaiser value", 1/Bessel(8.6), 0.0013, 5e-5)
	// The Hann window mixes three neighbors.
	x := Tone(64, 1, 440, 8000, 1)
	X, Y := Mixed(complexes(x, 64)), Mixed(complexes(Times(x, Hann(64)), 64))
	for k := range Y {
		if cmplx.Abs(Y[k]-X[k]/2+(X[(k+63)%64]+X[(k+1)%64])/4) > 1e-12 {
			t.Fatal("three neighbors at", k)
		}
	}
	// The form with N − 1 in the cosine leaks a constant into bin 2.
	w := make([]float64, 64)
	for n := range w {
		w[n] = 0.5 - 0.5*math.Cos(2*pi*float64(n)/63)
	}
	near(t, "other form", DB(cmplx.Abs(At(w, 2))/cmplx.Abs(At(w, 0))), -45.18, 5e-3)
	if v := cmplx.Abs(At(Hann(64), 2)); v > 1e-12 {
		t.Error("periodic form at bin 2", v)
	}
}

func TestWeakTone(t *testing.T) {
	near(t, "position", 550.0*1024/8000, 70.4, 1e-12)
	strong := Tone(1024, 1, 440, 8000, 0)
	x := plus(strong, Tone(1024, 0.01, 550, 8000, 0))
	r, h := Rectangular(1024), Hann(1024)
	near(t, "strong tone at 70, rectangular", amplitudes(strong, r, 1024)[70], 0.0200, 5e-5)
	near(t, "strong tone at 70, Hann", amplitudes(strong, h, 1024)[70], 0.00011, 5e-6)
	a, b := amplitudes(x, r, 1024), amplitudes(x, h, 1024)
	near(t, "both at 70, rectangular", a[70], 0.0125, 5e-5)
	near(t, "both at 71, rectangular", a[71], 0.0237, 5e-5)
	near(t, "both at 70, Hann", b[70], 0.0091, 5e-5)
	near(t, "Hann, bin 65", b[65], 0.0004, 5e-5)
	near(t, "Hann, bin 75", b[75], 0.0001, 5e-5)
	near(t, "Hann peak", b[56], 0.936, 5e-4)
	near(t, "level at bin 70", DB(b[70]), -40.8, 0.05)
	if Largest(b, 60, 512) != 70 || Largest(a, 60, 512) != 60 {
		t.Error("largest bins", Largest(b, 60, 512), Largest(a, 60, 512))
	}
}

func TestOverlap(t *testing.T) {
	r := NewRand(2)
	x, h := r.Noise(5000, 1), r.Noise(129, 1)
	y := Convolve(x, h)
	for _, L := range []int{129, 200, 256, 1024} {
		for n, v := range OverlapAdd(x, h, L) {
			if math.Abs(v-y[n]) > 1e-11 {
				t.Fatal("overlap-add", L, n, v, y[n])
			}
		}
	}
	for _, c := range []struct {
		taps, L int
		cost    float64
	}{
		{129, 256, 18.00}, {129, 512, 13.33}, {129, 1024, 12.57}, {129, 2048, 12.80}, {129, 4096, 13.42},
		{33, 64, 14.00}, {33, 128, 10.67}, {33, 256, 10.29}, {33, 512, 10.67},
	} {
		near(t, "cost", BlockCost(c.taps, c.L), c.cost, 5e-3)
	}
	for taps, best := range map[int]int{129: 1024, 33: 256} {
		for L := PowerOfTwo(taps); L <= 1<<24; L *= 2 {
			if L != best && BlockCost(taps, L) <= BlockCost(taps, best) {
				t.Error("best length", taps, L)
			}
		}
	}
	near(t, "real products", 4*BlockCost(129, 1024), 50.3, 0.05)
	near(t, "real products of two blocks", 2*BlockCost(129, 1024), 25.1, 0.05)
	near(t, "block", 1024-128, 896, 0)
}

// pencil returns T − sC for the Toeplitz matrix with the entries 0.9^|j−k| and its Strang matrix C.
func pencil(N int, s float64) [][]float64 {
	t := Geometric(N, 0.9)
	c := StrangColumn(t)
	a := make([][]float64, N)
	for j := range a {
		a[j] = make([]float64, N)
		for k := range j + 1 {
			a[j][k] = t[j-k] - s*c[j-k]
		}
	}
	return a
}

func TestToeplitz(t *testing.T) {
	const N = 256
	r := NewRand(3)
	c := Geometric(N, 0.9)
	x := r.Noise(N, 1)
	y := Embed(c, 2*N).Mul(x)
	z := NewCirculant(StrangColumn(c)).Mul(x)
	for j := range N {
		s, u := 0.0, 0.0
		for k := range N {
			d := max(j-k, k-j)
			s += c[d] * x[k]
			u += c[min(d, N-d)] * x[k]
		}
		near(t, "Toeplitz product", y[j], s, 1e-12)
		near(t, "circulant product", z[j], u, 1e-12)
	}
	// The exercise with the first column (4, 1, 0, 1).
	for k, v := range NewCirculant([]float64{4, 1, 0, 1}).Eigenvalues {
		near(t, "eigenvalue", real(v), []float64{6, 4, 2, 4}[k], 1e-14)
	}
}

func TestStrang(t *testing.T) {
	for _, N := range []int{256, 1024} {
		low, high := Negatives(pencil(N, 0.99)), N-Negatives(pencil(N, 1.01))
		if low != 1 || high != 1 {
			t.Error("eigenvalues outside [0.99, 1.01]:", N, low, high)
		}
	}
	// The two others are close to 1/1.9 and 10.
	if Negatives(pencil(256, 0.5263)) != 0 || Negatives(pencil(256, 0.5264)) != 1 {
		t.Error("small eigenvalue")
	}
	if Negatives(pencil(256, 9.9999)) != 255 || Negatives(pencil(256, 10.0001)) != 256 {
		t.Error("large eigenvalue")
	}
	// The condition number of T for N = 1024, from the inverse, which is tridiagonal: (1 − ρ²)T⁻¹ has the diagonal
	// 1, 1 + ρ², ..., 1 + ρ², 1 and −ρ beside it. Sturm counts and bisection give its extreme eigenvalues.
	const rho = 0.9
	below := func(N int, s float64) int {
		count, d := 0, 1.0
		for k := range N {
			e := 1 + rho*rho - s
			if k == 0 || k == N-1 {
				e = 1 - s
			}
			if k > 0 {
				e -= rho * rho / d
			}
			if d = e; d < 0 {
				count++
			}
		}
		return count
	}
	bisect := func(N, want int) float64 {
		a, b := 0.0, 4.0
		for range 60 {
			if m := (a + b) / 2; below(N, m) >= want {
				b = m
			} else {
				a = m
			}
		}
		return a
	}
	near(t, "condition number", bisect(1024, 1024)/bisect(1024, 1), 360.7, 0.05)
	near(t, "smallest eigenvalue of T", (1-rho*rho)/bisect(1024, 1024), 0.0526, 5e-5)
	near(t, "largest eigenvalue of T", (1-rho*rho)/bisect(1024, 1), 18.98, 5e-3)
	// The bound K of the theorem for ε = 0.01: the tail 2ρ^{K+1}/(1 − ρ) is at most ε/19.
	K := 0
	for 2*math.Pow(rho, float64(K+1))/(1-rho) > 0.01/19 {
		K++
	}
	near(t, "K", float64(K), 100, 0)
}

func TestSteps(t *testing.T) {
	for i, N := range []int{64, 256, 1024} {
		b := Rectangular(N)
		x, plain, circulant := SolveToeplitz(Geometric(N, 0.9), b, 1e-10)
		near(t, "steps", float64(plain), []float64{40, 92, 144}[i], 2)
		near(t, "steps with C", float64(circulant), []float64{3, 3, 2}[i], 0)
		// The solution: 1/1.9 inside, 10/1.9 at the two ends.
		near(t, "x[0]", x[0], 1/1.9, 1e-7)
		near(t, "x[1]", x[1], 0.1/1.9, 1e-7)
	}
	b := NewRand(1).Noise(1024, 1)
	x, plain, circulant := SolveToeplitz(Geometric(1024, 0.9), b, 1e-10)
	near(t, "steps", float64(plain), 201, 3)
	near(t, "steps with C", float64(circulant), 3, 0)
	T := Embed(Geometric(1024, 0.9), 2048)
	e := T.Mul(x)[:1024]
	for i := range e {
		e[i] -= b[i]
	}
	if r := math.Sqrt(dot(e, e) / dot(b, b)); r > 2e-10 {
		t.Error("residual", r)
	}
}

// TestSquares has the second system of the exercise, with the entries 1/(1 + |j−k|²).
func TestSquares(t *testing.T) {
	near(t, "minimum", pi/math.Sinh(pi), 0.272, 5e-4)
	near(t, "maximum", pi/math.Tanh(pi), 3.153, 5e-4)
	near(t, "quotient", math.Cosh(pi), 11.59, 5e-3)
	for i, N := range []int{64, 256, 1024} {
		c := make([]float64, N)
		for k := range c {
			c[k] = 1 / float64(1+k*k)
		}
		_, plain, circulant := SolveToeplitz(c, Rectangular(N), 1e-10)
		near(t, "steps", float64(plain), []float64{26, 32, 32}[i], 2)
		near(t, "steps with C", float64(circulant), 5, 0)
	}
}

// TestSolutions has the small numbers of the answers and solutions.
func TestSolutions(t *testing.T) {
	near(t, "bin 18", 440.0/24, 18.33, 5e-3)
	near(t, "duration", 4096.0/44100, 0.0929, 5e-5)
	near(t, "delay", 896.0/8000, 0.112, 1e-12)
	near(t, "long delay", 3968.0/8000, 0.496, 1e-12)
	near(t, "41.1", 4*BlockCost(33, 256), 41.1, 0.05)
	near(t, "20.6", 2*BlockCost(33, 256), 20.6, 0.05)
	near(t, "cot", 1/math.Tan(pi/8), 2.4142, 5e-5)
	near(t, "cot", 1/math.Tan(3*pi/8), 0.4142, 5e-5)
	near(t, "power of the tone", 10*math.Log10(0.045), -13.5, 0.05)
	near(t, "ordinate 5", math.Exp(-5), 0.0067, 5e-5)
	near(t, "largest above 5", 1-math.Pow(1-math.Exp(-5), 511), 0.968, 5e-4)
	near(t, "deviation", 1/math.Sqrt(8), 0.354, 5e-4)
	v := -math.Log(-math.Log(0.95))
	near(t, "v", v, 2.970, 5e-4)
	near(t, "limit law", v+math.Log(511), 9.207, 5e-4)
	near(t, "determinant", 6*4*2*4, 192, 0)
	near(t, "allowed error", 4.6e-6*65536, 0.30, 5e-3)
	near(t, "stored transform", 1024*11, 11264, 0)
	near(t, "ratio of bound and error", RoundingBound(16, math.Ldexp(1, -24), math.Ldexp(1, -24))/SingleError(1<<16, 1), 30, 3)
	// Rader's convolution for p = 5 and g = 2.
	x, a, b := []float64{0, 1, 2, 3, 4}, make([]complex128, 4), make([]complex128, 4)
	for q, n := range []int{1, 3, 4, 2} {
		a[q] = complex(x[n], 0)
	}
	for q, n := range []int{1, 2, 4, 3} {
		b[q] = root(n, 5)
	}
	near(t, "Rader", cmplx.Abs(CircularConvolve(a, b)[0]-DFT(complexes(x, 5))[1]), 0, 1e-12)
}

func TestRounding(t *testing.T) {
	u := math.Ldexp(1, -24)
	near(t, "2^16", RoundingBound(16, u, u), 4.6e-6, 5e-9)
	near(t, "constant", RoundingBound(1, u, u)/u, 2+2*math.Sqrt2, 1e-5)
	eta := 16 * (1 + 4*math.Sqrt2) * u
	near(t, "the other constant", eta/(1-eta), 6.35e-6, 5e-9)
	near(t, "2^20 in double precision", RoundingBound(20, math.Ldexp(1, -53), math.Ldexp(1, -53)), 1.07e-14, 5e-17)
	for s := 4; s <= 16; s++ {
		if e := SingleError(1<<s, 1); e > RoundingBound(s, u, u) {
			t.Error("bound broken at", s, e)
		}
	}
	near(t, "error at 2^16", SingleError(1<<16, 1), 1.6e-7, 5e-9)
	near(t, "error at 2^4", SingleError(16, 1), 7.5e-8, 5e-10)
	tone := make([]complex64, 1<<16)
	for n := range tone {
		tone[n] = complex64(cmplx.Conj(root(n, 1<<16)))
	}
	near(t, "bin 5 of the tone at bin 1", cmplx.Abs(complex128(Single32(tone)[5])), 3.64e-4, 5e-6)
	for k := range 1 << 15 {
		w := root(k, 1<<16)
		if cmplx.Abs(complex128(complex64(w))-w) > u {
			t.Fatal("twiddle factor", k)
		}
	}
}

func TestLevel(t *testing.T) {
	near(t, "level", Level(511, 0.05), 9.207, 5e-4)
	near(t, "level at one percent", Level(511, 0.01), 10.84, 5e-3)
	near(t, "one ordinate", Level(1, 0.05), 3.00, 5e-3)
	near(t, "chance of 3 among 511", 1-math.Pow(1-0.05, 511), 1, 1e-11)
	near(t, "mean of the largest", math.Log(511), 6.24, 5e-3)
}

func TestHiddenTone(t *testing.T) {
	x := NewRand(1).Noise(1024, 1)
	P := Periodogram(x)
	k := Largest(P, 1, 512)
	near(t, "largest of noise", P[k], 6.62, 5e-3)
	near(t, "at the bin", float64(k), 52, 0)
	P = Periodogram(plus(x, Tone(1024, 0.3, 440, 8000, 0)))
	k = Largest(P, 1, 512)
	near(t, "largest with tone", P[k], 21.34, 5e-3)
	near(t, "at the bin", float64(k), 56, 0)
	near(t, "chance", -math.Expm1(511*math.Log1p(-math.Exp(-P[k]))), 2.8e-7, 5e-9)
	near(t, "part of the tone", 1024*0.09/4*math.Pow(0.840, 2), 16.26, 5e-3)
	second := P[k]
	P[k] = 0
	second = P[Largest(P, 1, 512)]
	near(t, "next largest", second, 6.03, 5e-3)
	// Seed 6 hides the tone below the level 9.207, and the noise of seed 4 passes the level without a tone.
	for s := uint64(1); s <= 8; s++ {
		x := NewRand(s).Noise(1024, 1)
		P, Q := Periodogram(x), Periodogram(plus(x, Tone(1024, 0.3, 440, 8000, 0)))
		p, q := P[Largest(P, 1, 512)], Q[Largest(Q, 1, 512)]
		if (p > 9.207) != (s == 4) || (q < 9.207) != (s == 6) {
			t.Error("seed", s, p, q)
		}
		if s == 4 {
			near(t, "false alarm", p, 9.47, 5e-3)
		}
		if s == 6 {
			near(t, "missed tone", q, 9.02, 5e-3)
		}
	}
}

func TestNoise(t *testing.T) {
	// 600 records of 256 values with the variance 4.
	r := NewRand(5)
	var inner, ends, welch, segments []float64
	over := 0
	for range 600 {
		x := r.Noise(256, 2)
		P := Periodogram(x)
		inner = append(inner, P[1:128]...)
		ends = append(ends, P[0], P[128])
		if P[Largest(P, 1, 128)] > 4*Level(127, 0.05) {
			over++
		}
		segments = append(segments, Welch(x, Rectangular(32), 32)[1:16]...)
		welch = append(welch, Welch(x, Hann(32), 16)[2:15]...)
	}
	m, v := MeanVariance(inner)
	near(t, "mean", m/4, 1, 0.03)
	near(t, "variance", v/16, 1, 0.03)
	below := 0
	for _, p := range inner {
		if p < 4*math.Ln2 {
			below++
		}
	}
	near(t, "median", float64(below)/float64(len(inner)), 0.5, 0.01)
	m, v = MeanVariance(ends)
	near(t, "mean at the ends", m/4, 1, 0.15)
	near(t, "variance at the ends", v/16, 2, 0.4)
	m, v = MeanVariance(segments)
	near(t, "mean of 8 segments", m/4, 1, 0.03)
	near(t, "variance of 8 segments", v/2, 1, 0.04)
	m, v = MeanVariance(welch)
	near(t, "mean of 15 segments", m/4, 1, 0.03)
	near(t, "variance of 15 segments", v/16*15, 1.05, 0.05)
	near(t, "false alarms", float64(over)/600, 0.05, 0.03)
	// Neighboring segments with the Hann window and half overlap.
	w := Hann(32)
	near(t, "overlap", math.Pow(dot(w[16:], w[:16])/dot(w, w), 2), 1.0/36, 1e-12)
}
