package heat

import (
	"math"
	"testing"
)

// round returns x rounded to d decimals.
func round(x float64, d int) float64 {
	p := math.Pow(10, float64(d))
	return math.Round(x*p) / p
}

func near(t *testing.T, name string, got, value, tol float64) {
	t.Helper()
	if math.Abs(got-value) > tol {
		t.Errorf("%s = %.15g, want %.15g", name, got, value)
	}
}

func want(t *testing.T, name string, got, value float64, d int) {
	t.Helper()
	if round(got, d) != value {
		t.Errorf("%s = %.*f, want %.*f", name, d+3, got, d, value)
	}
}

// Section 4.3: the circle has 4 pi A / L^2 = 1, and the ellipse with the
// semi-axes 2 and 1, c_1 = 3/2 and c_{-1} = 1/2, has L = 9.68845, A = 2 pi
// and the ratio 0.84117. Exercise exr:fwrk-ellipse: the mean of |z'|^2 is
// 5/2, so L <= 2 pi sqrt(5/2) = 9.93459.
func TestAreaLength(t *testing.T) {
	l, a := AreaLength(map[int]complex128{0: 0.3 - 0.2i, 1: 1.7i}, 64)
	near(t, "circle ratio", Ratio(l, a), 1, 1e-12)
	near(t, "circle length", l, 2*math.Pi*1.7, 1e-12)
	l, a = AreaLength(map[int]complex128{1: 1.5, -1: 0.5}, 1000)
	want(t, "ellipse length", l, 9.68845, 5)
	near(t, "ellipse area", a, 2*math.Pi, 1e-12)
	want(t, "ellipse ratio", Ratio(l, a), 0.84117, 5)
	want(t, "Cauchy-Schwarz bound", 2*math.Pi*math.Sqrt(2.5), 9.93459, 5)
	// Exercise exr:fwrk-deltoid: z = 2 e^{i theta} + e^{-2 i theta} has
	// A = 2 pi, L = 16 and the ratio pi^2/32 = 0.30843. The speed
	// 4 |sin(3 theta/2)| has corners, so many points are needed.
	l, a = AreaLength(map[int]complex128{1: 2, -2: 1}, 300000)
	near(t, "deltoid area", a, 2*math.Pi, 1e-12)
	want(t, "deltoid length", l, 16, 6)
	want(t, "deltoid ratio", math.Pi*math.Pi/32, 0.30843, 5)
}

// Opening and Section 4.1: the regular polygons have the ratios
// (pi/n) cot(pi/n): 0.60460 (n = 3, also pi sqrt 3/9), 0.78540, 0.90690,
// 0.97705.
func TestPolygons(t *testing.T) {
	r := func(n float64) float64 { return math.Pi / n / math.Tan(math.Pi/n) }
	want(t, "triangle", r(3), 0.60460, 5)
	want(t, "triangle closed form", math.Pi*math.Sqrt(3)/9, 0.60460, 5)
	want(t, "square", r(4), 0.78540, 5)
	want(t, "hexagon", r(6), 0.90690, 5)
	want(t, "12-gon", r(12), 0.97705, 5)
}

// Sections 4.1 and 4.4: the fractional parts of n sqrt 2, the counts 51,
// 501, 5002 and 500002 in [0, 1/2), in floating point and in integers, and
// the Weyl sums for N = 1000 with the bounds 1/(N |sin pi k sqrt 2|).
func TestEquidistribution(t *testing.T) {
	x := FracMultiples(math.Sqrt2, 5)
	for i, v := range []float64{0.41421, 0.82843, 0.24264, 0.65685, 0.07107} {
		want(t, "fractional part", x[i], v, 5)
	}
	for _, c := range []struct{ n, count int }{{100, 51}, {1000, 501}, {10000, 5002}, {1000000, 500002}} {
		got, _ := Equidistribution(math.Sqrt2, 0, 0.5, c.n, 0)
		if got != c.count || HalfCountSqrt2(c.n) != c.count {
			t.Errorf("N = %d: count %d, exact %d, want %d", c.n, got, HalfCountSqrt2(c.n), c.count)
		}
	}
	_, w := Equidistribution(math.Sqrt2, 0, 0.5, 1000, 12)
	bound := func(k int) float64 { return 1 / (1000 * math.Abs(math.Sin(math.Pi*float64(k)*math.Sqrt2))) }
	for _, c := range []struct {
		k    int
		w, b float64
	}{{1, 0.00064, 0.00104}, {2, 0.00190, 0.00195}, {3, 0.00131, 0.00145}, {12, 0.01062, 0.01083}} {
		want(t, "Weyl average", w[c.k], c.w, 5)
		want(t, "bound", bound(c.k), c.b, 5)
		if w[c.k] > bound(c.k) {
			t.Errorf("k = %d: average above the bound", c.k)
		}
	}
	want(t, "12 sqrt 2", 12*math.Sqrt2, 16.97, 2)
	// Exercise exr:fwrk-third: for alpha = 1/3 the averages over N = 9 are 1
	// for k = 3 and 0 for k = 1, 2.
	_, w = Equidistribution(1.0/3, 0, 1, 9, 3)
	if math.Abs(w[1]) > 1e-12 || math.Abs(w[2]) > 1e-12 || math.Abs(w[3]-1) > 1e-12 {
		t.Errorf("alpha = 1/3: averages %v", w[1:])
	}
}

// Section 4.8 and exercise exr:fwrk-counts-compute: the star discrepancy of
// n sqrt 2, n <= N, is 0.0016944 for N = 1000, and N D_N / log N stays
// between 0.24 and 0.33 for N = 10^2, ..., 10^6.
func TestDiscrepancy(t *testing.T) {
	want(t, "D_1000", Discrepancy(FracMultiples(math.Sqrt2, 1000)), 0.0016944, 7)
	// The definition over a fine grid of t agrees with the sorted formula.
	x := FracMultiples(math.Sqrt2, 200)
	d := 0.0
	for _, v := range x {
		for _, tt := range []float64{v, math.Nextafter(v, 2)} {
			c := 0
			for _, y := range x {
				if y < tt {
					c++
				}
			}
			d = math.Max(d, math.Abs(float64(c)/200-tt))
		}
	}
	if math.Abs(d-Discrepancy(x)) > 1e-12 {
		t.Errorf("definition %.9f, sorted %.9f", d, Discrepancy(x))
	}
	for n := 100; n <= 1000000; n *= 10 {
		r := float64(n) * Discrepancy(FracMultiples(math.Sqrt2, n)) / math.Log(float64(n))
		t.Logf("N = %d: N D_N / log N = %.4f", n, r)
		if r < 0.24 || r > 0.33 {
			t.Errorf("N = %d: N D_N / log N = %.4f", n, r)
		}
	}
}

// Section 4.4: log10 2 = 0.30103 and log10(10/9) = 0.04576; 301 of the
// first 1000 powers of 2 begin with 1, and 3 of the first 10 and 30 of the
// first 100. Exercise exr:fwrk-digit-seven: log10(8/7) = 0.05799 and
// log10(13/12) = 0.03476. The fractional part of 5 log10 2 is 0.50515.
func TestDigits(t *testing.T) {
	want(t, "log10 2", math.Log10(2), 0.30103, 5)
	want(t, "log10(10/9)", math.Log10(10.0/9), 0.04576, 5)
	want(t, "log10(8/7)", math.Log10(8.0/7), 0.05799, 5)
	want(t, "log10(13/12)", math.Log10(13.0/12), 0.03476, 5)
	want(t, "5 log10 2", 5*math.Log10(2)-1, 0.50515, 5)
	for _, c := range []struct{ n, ones int }{{10, 3}, {100, 30}, {1000, 301}} {
		if d := LeadingDigits(c.n); d[1] != c.ones {
			t.Errorf("N = %d: %d begin with 1, want %d", c.n, d[1], c.ones)
		}
	}
	d := LeadingDigits(1000)
	for i, v := range []int{301, 176, 125, 97, 79, 69, 56, 52, 45} {
		if d[i+1] != v {
			t.Errorf("digit %d: %d, want %d", i+1, d[i+1], v)
		}
	}
}

// Sections 4.1 and 4.5: the temperature that starts as the square wave is
// 1.00000, 0.99911 and 0.46835 at theta = pi/2 for t = 0.01, 0.1 and 1, and
// (4/pi) e^{-1} = 0.46840. The program with M = 1024 samples agrees with the
// series to within 1e-5.
func TestSquareHeat(t *testing.T) {
	want(t, "t = 0.01", SquareHeat(math.Pi/2, 0.01), 1.00000, 5)
	want(t, "t = 0.1", SquareHeat(math.Pi/2, 0.1), 0.99911, 5)
	want(t, "t = 1", SquareHeat(math.Pi/2, 1), 0.46835, 5)
	want(t, "first wave", 4/math.Pi*math.Exp(-1), 0.46840, 5)
	const m = 1024
	f := make([]float64, m)
	for j := range f {
		f[j] = Square(2 * math.Pi * float64(j) / m)
	}
	for _, tt := range []float64{0.01, 0.1, 1} {
		u := Heat(f, tt)
		worst := 0.0
		for j := 0; j < m; j += 8 {
			worst = math.Max(worst, math.Abs(u[j]-SquareHeat(2*math.Pi*float64(j)/m, tt)))
		}
		if e := math.Abs(u[m/4] - SquareHeat(math.Pi/2, tt)); e > 1e-5 {
			t.Errorf("t = %g: error %.3g at pi/2", tt, e)
		}
		if worst > 1e-3 {
			t.Errorf("t = %g: largest error %.3g", tt, worst)
		}
		for _, v := range u {
			if math.Abs(v) > 1+1e-9 {
				t.Errorf("t = %g: value %.6f outside [-1, 1]", tt, v)
				break
			}
		}
	}
	// Exercise exr:fwrk-cos3: e^{-9t} < 0.01 after t = log(100)/9 = 0.51169,
	// against log 100 = 4.60517 for cos theta.
	want(t, "cos 3 theta time", math.Log(100)/9, 0.51169, 5)
	want(t, "cos theta time", math.Log(100), 4.60517, 5)
}

// Section 4.6: sum exp(-n^2) = 1.7726372, against sqrt pi = 1.7724539, and
// the relative correction 2 e^{-pi^2} = 0.00010; the peaks H_t(0) are
// 17.72454, 5.60499, 1.77264 and the values H_t(pi) are 0.00000, 0.00000,
// 0.30063 for t = 0.01, 0.1, 1; the bound of part 3 for delta = 1/2 and
// t = 0.01 is 0.51. The kernel has mean 1 and is positive.
func TestHeatKernel(t *testing.T) {
	want(t, "sum exp(-n^2)", HeatKernel(1, 0), 1.7726372, 7)
	want(t, "sqrt pi", math.Sqrt(math.Pi), 1.7724539, 7)
	want(t, "2 exp(-pi^2)", 2*math.Exp(-math.Pi*math.Pi), 0.00010, 5)
	theta := math.Sqrt(math.Pi) * (1 + 2*math.Exp(-math.Pi*math.Pi) + 2*math.Exp(-4*math.Pi*math.Pi))
	if math.Abs(theta-HeatKernel(1, 0)) > 1e-12 {
		t.Errorf("Poisson summation: %.12f against %.12f", theta, HeatKernel(1, 0))
	}
	for _, c := range []struct{ t, peak, end float64 }{{0.01, 17.72454, 0}, {0.1, 5.60499, 0}, {1, 1.77264, 0.30063}} {
		want(t, "peak", HeatKernel(c.t, 0), c.peak, 5)
		if c.t < 1 {
			want(t, "sqrt(pi/t)", math.Sqrt(math.Pi/c.t), c.peak, 5)
		}
		want(t, "end", HeatKernel(c.t, math.Pi), c.end, 5)
		const m = 4096
		mean, low := 0.0, math.Inf(1)
		for j := 0; j < m; j++ {
			h := HeatKernel(c.t, -math.Pi+2*math.Pi*float64(j)/m)
			mean += h / m
			low = math.Min(low, h)
		}
		if math.Abs(mean-1) > 1e-9 || low < -1e-12 {
			t.Errorf("t = %g: mean %.12f, minimum %.3g", c.t, mean, low)
		}
	}
	want(t, "tail bound", 2*math.Pi*(1-math.Exp(-0.01))/(1-math.Cos(0.5)), 0.51, 2)
}

// Exercise exr:fwrk-log: the proportions 1/(1 + sqrt e) = 0.37754 and
// sqrt e/(1 + sqrt e) = 0.62246, approached along N = e^M and e^{M + 1/2}.
func TestLog(t *testing.T) {
	want(t, "low", 1/(1+math.Sqrt(math.E)), 0.37754, 5)
	want(t, "high", math.Sqrt(math.E)/(1+math.Sqrt(math.E)), 0.62246, 5)
	count := func(n int) float64 {
		c := 0
		for k := 1; k <= n; k++ {
			v := math.Log(float64(k))
			if v-math.Floor(v) < 0.5 {
				c++
			}
		}
		return float64(c) / float64(n)
	}
	lo, hi := count(int(math.Exp(14))), count(int(math.Exp(14.5)))
	if math.Abs(lo-0.37754) > 1e-3 || math.Abs(hi-0.62246) > 1e-3 {
		t.Errorf("proportions %.5f and %.5f", lo, hi)
	}
}
