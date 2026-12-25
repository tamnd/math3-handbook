package imaging

import (
	"math"
	"math/cmplx"
	"sort"
	"testing"
)

// want reports an error if got is not within tol of the value in the text.
func want(t *testing.T, name string, got, value, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-value) > tol {
		t.Errorf("%s = %.7g, want %.7g", name, got, value)
	}
}

// same reports an error if an entry of got is not within tol of the entry of f.
func same(t *testing.T, name string, got, f Image, tol float64) {
	t.Helper()
	for i := range f {
		for j := range f[i] {
			if math.IsNaN(got[i][j]) || math.Abs(got[i][j]-f[i][j]) > tol {
				t.Errorf("%s: entry %d, %d = %.7g, want %.7g", name, i, j, got[i][j], f[i][j])
			}
		}
	}
}

// eigen returns the eigenvalues in falling order of a symmetric matrix by
// Jacobi's method.
func eigen(a Image) []float64 {
	n := len(a)
	a = Mul(a, New(n, n, func(i, j int) float64 {
		if i == j {
			return 1
		}
		return 0
	}))
	for sweep := 0; sweep < 30; sweep++ {
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				th := 0.5 * math.Atan2(2*a[p][q], a[q][q]-a[p][p])
				c, s := math.Cos(th), math.Sin(th)
				for k := 0; k < n; k++ {
					a[k][p], a[k][q] = c*a[k][p]-s*a[k][q], s*a[k][p]+c*a[k][q]
				}
				for k := 0; k < n; k++ {
					a[p][k], a[q][k] = c*a[p][k]-s*a[q][k], s*a[p][k]+c*a[q][k]
				}
			}
		}
	}
	w := make([]float64, n)
	for i := range w {
		w[i] = a[i][i]
	}
	sort.Sort(sort.Reverse(sort.Float64Slice(w)))
	return w
}

func TestSeparable(t *testing.T) {
	w := Gauss(1)
	for i, v := range []float64{0.0044, 0.0540, 0.2420, 0.3991, 0.2420} {
		want(t, "Gauss(1)", w[i], v, 5e-5)
	}
	f := New(9, 7, nil).Noisy(1, 1)
	same(t, "two filters or one", Separable(f, w, Gauss(0.6)), Filter(f, Outer(w, Gauss(0.6))), 1e-12)
	// exr:imgp-mean and the mask ((1, 2, 1), (2, 4, 2), (1, 2, 1))
	third := []float64{1. / 3, 1. / 3, 1. / 3}
	small := Image{{0, 0, 9, 9}, {0, 0, 9, 9}, {0, 0, 0, 0}, {0, 0, 0, 0}}
	same(t, "mean", Separable(small, third, third), Image{{0, 3, 6, 9}, {0, 2, 4, 6}, {0, 1, 2, 3}, {0, 0, 0, 0}}, 1e-12)
	same(t, "outer", Outer([]float64{1, 2, 1}, []float64{1, 2, 1}), Image{{1, 2, 1}, {2, 4, 2}, {1, 2, 1}}, 0)
	// Laplacian: a sum of two separable masks
	a, b := Outer([]float64{1, -2, 1}, []float64{0, 1, 0}), Outer([]float64{0, 1, 0}, []float64{1, -2, 1})
	same(t, "Laplacian", New(3, 3, func(i, j int) float64 { return a[i][j] + b[i][j] }), Image{{0, 1, 0}, {1, -4, 1}, {0, 1, 0}}, 0)
}

func TestGaussian(t *testing.T) {
	// widths 3 and 4 give 5
	n := 81
	point := New(n, n, func(i, j int) float64 {
		if i == 40 && j == 40 {
			return 1
		}
		return 0
	})
	two, one := Smooth(Smooth(point, 3), 4), Smooth(point, 5)
	most := 0.0
	for i := range one {
		for j := range one[i] {
			most = math.Max(most, math.Abs(two[i][j]-one[i][j])/one[40][40])
		}
	}
	if most > 0.01 {
		t.Errorf("3 then 4 differs from 5 by %g of the center", most)
	}
	// the noise that remains in a smoothed difference, against sigma/(s^2 sqrt(8 pi))
	w := Gauss(2)
	sum, diff := 0.0, 0.0
	at := func(k int) float64 {
		if k < 0 || k >= len(w) {
			return 0
		}
		return w[k]
	}
	for k := -1; k <= len(w); k++ {
		sum += at(k) * at(k)
		diff += (at(k+1) - at(k-1)) * (at(k+1) - at(k-1)) / 4
	}
	want(t, "noise of the difference", math.Sqrt(sum*diff), 0.0470, 5e-5)
	want(t, "noise of the derivative", 1/(4*math.Sqrt(8*math.Pi)), 0.0499, 5e-5)
	want(t, "slope of the step", 1/(2*math.Sqrt(2*math.Pi)), 0.1995, 5e-5)
}

func TestSobel(t *testing.T) {
	f := New(6, 6, func(i, j int) float64 { // rows 1 to 4, columns 3 and 4 of the text
		if i < 4 && (j == 2 || j == 3) {
			return 8
		}
		return 0
	})
	dx, dy := Sobel(f)
	row, edge := []float64{0, 4, 4, -4, -4, 0}, []float64{0, -1, -3, -3, -1, 0}
	zero := make([]float64, 6)
	same(t, "Sobel dx", dx, Image{row, row, row, {0, 3, 3, -3, -3, 0}, {0, 1, 1, -1, -1, 0}, zero}, 1e-12)
	same(t, "Sobel dy", dy, Image{zero, zero, zero, edge, edge, zero}, 1e-12)
	// exr:imgp-ramp
	dx, dy = Sobel(New(5, 5, func(i, j int) float64 { return 2*float64(j) - 3*float64(i) + 1 }))
	want(t, "ramp dx", dx[2][2], 2, 1e-12)
	want(t, "ramp dy", dy[2][2], -3, 1e-12)
	want(t, "ramp dx in the first column", dx[2][0], 1, 1e-12)
}

func TestCanny(t *testing.T) {
	count := func(f Image) (n int, most, gap float64) {
		var turn []float64
		for i, row := range Canny(f, 2, 0.05, 0.1) {
			for j, on := range row {
				if on {
					y, x := float64(i)-31.5, float64(j)-31.5
					n++
					most = math.Max(most, math.Abs(math.Hypot(x, y)-20))
					turn = append(turn, math.Atan2(y, x)*180/math.Pi)
				}
			}
		}
		sort.Float64s(turn)
		gap = turn[0] + 360 - turn[len(turn)-1]
		for i := 1; i < len(turn); i++ {
			gap = math.Max(gap, turn[i]-turn[i-1])
		}
		return n, most, gap
	}
	disc := Disc(64, 64, 31.5, 31.5, 20)
	n, most, _ := count(disc)
	want(t, "edge pixels", float64(n), 148, 0)
	want(t, "largest distance", most, 0.70, 0.005)
	n, most, gap := count(disc.Noisy(0.2, 1))
	want(t, "edge pixels with noise", float64(n), 149, 0)
	want(t, "largest distance with noise", most, 0.80, 0.005)
	if gap > 5 {
		t.Errorf("gap of %g degrees", gap)
	}
	// the smoothed disc in the plane: the slope along a radius, by Bessel's integral
	slope := func(r float64) float64 {
		s := 0.0
		for k := 0; k < 4000; k++ {
			c := math.Cos(2 * math.Pi * (float64(k) + 0.5) / 4000)
			s += math.Exp(-(400+r*r-40*r*c)/8) * c
		}
		return 20. / 4 * s / 4000
	}
	largest := func(g func(float64) float64) float64 {
		at := 19.0
		for r := 19.0; r < 21; r += 0.001 {
			if g(r) > g(at) {
				at = r
			}
		}
		return at
	}
	want(t, "largest slope", largest(slope), 19.90, 0.005)
	want(t, "zero of the Laplacian", largest(func(r float64) float64 { return r * slope(r) }), 20.10, 0.005)
}

func TestNonlinear(t *testing.T) {
	row := Image{{2, 2, 9, 2, 7, 7, 7}}
	same(t, "median", Median(row, 0, 1), Image{{2, 2, 2, 7, 7, 7, 7}}, 0)
	third := []float64{1. / 3, 1. / 3, 1. / 3}
	same(t, "mean", Image{Separable(row, []float64{1}, third)[0][1:6]}, Image{{4.333, 4.333, 6, 5.333, 7}}, 5e-4)
	corner := New(7, 7, func(i, j int) float64 {
		if i >= 3 && j >= 3 {
			return 1
		}
		return 0
	})
	want(t, "corner", Median(corner, 1, 1)[3][3], 0, 0)
	want(t, "beside the corner", Median(corner, 1, 1)[3][4], 1, 0)
	// exr:imgp-median-rows
	three := Image{{1, 1, 5, 5}, {1, 9, 5, 5}, {1, 1, 5, 5}}
	m := Median(three, 1, 1)
	want(t, "median of 9", m[1][1], 1, 0)
	want(t, "median of 9", m[1][2], 5, 0)
	// equalization
	f := Image{{1, 1, 2, 2}, {2, 2, 3, 3}, {2, 3, 3, 3}, {3, 3, 3, 8}}
	same(t, "equalize", Equalize(f), Image{{2. / 16, 2. / 16, 7. / 16, 7. / 16}, {7. / 16, 7. / 16, 15. / 16, 15. / 16},
		{7. / 16, 15. / 16, 15. / 16, 15. / 16}, {15. / 16, 15. / 16, 15. / 16, 1}}, 1e-12)
	// the variance of the median of 9 normal numbers, by the density of the order statistic
	cdf := func(x float64) float64 { return 0.5 * math.Erfc(-x/math.Sqrt2) }
	v := 0.0
	for x := -8.0; x < 8; x += 0.001 {
		v += 0.001 * x * x * 630 * math.Pow(cdf(x)*cdf(-x), 4) * math.Exp(-x*x/2) / math.Sqrt(2*math.Pi)
	}
	want(t, "variance of the median", v, 0.166, 5e-4)
}

func TestDeblurring(t *testing.T) {
	n := 64
	f := Scene(n)
	mean, v := 0.0, 0.0
	for i := range f {
		for j := range f[i] {
			f[i][j] /= 255
			mean += f[i][j] / float64(n*n)
		}
	}
	for i := range f {
		for j := range f[i] {
			f[i][j] -= mean
			v += f[i][j] * f[i][j] / float64(n*n)
		}
	}
	h := New(n, n, func(i, j int) float64 {
		if i == 0 && (j <= 3 || j >= n-3) {
			return 1. / 7
		}
		return 0
	})
	least, sum := 1.0, 0.0
	for _, H := range DFT(Complex(h), false)[0] {
		a := cmplx.Abs(H)
		least = math.Min(least, a)
		sum += 1 / (a * a) / float64(n)
	}
	want(t, "least response", least, 0.0164, 5e-5)
	want(t, "factor of the noise", math.Sqrt(sum), 19.5, 0.05)
	g := Restore(f, h, func(H complex128, k, l int) complex128 { return H }).Noisy(0.01, 2)
	plain := Restore(g, h, func(H complex128, k, l int) complex128 { return 1 / H })
	line := func(k int) float64 {
		return (1 - 0.9025) / (1 + 0.9025 - 1.9*math.Cos(2*math.Pi*float64(k)/float64(n)))
	}
	best := Restore(g, h, func(H complex128, k, l int) complex128 { return Wiener(H, v*line(k)*line(l), 1e-4) })
	want(t, "blurred", RMS(f, g), 0.1196, 5e-5)
	want(t, "plain", RMS(f, plain), 0.1961, 5e-5)
	want(t, "Wiener", RMS(f, best), 0.0704, 5e-5)
	least = 1
	for _, r := range []float64{1e-4, 1e-3, 3e-3, 1e-2, 2e-2, 3e-2, 1e-1} { // a constant ratio of noise to signal
		tikhonov := Restore(g, h, func(H complex128, k, l int) complex128 { return Wiener(H, 1, r) })
		least = math.Min(least, RMS(f, tikhonov))
	}
	want(t, "Tikhonov", least, 0.0720, 5e-5)
}

func TestVariation(t *testing.T) {
	step := Image{{0, 0, 0, 0, 4, 4, 4, 4}}
	exact := Image{{.5, .5, .5, .5, 3.5, 3.5, 3.5, 3.5}}
	same(t, "step", Denoise(step, 2, 500), exact, 1e-6)
	want(t, "error after 10 steps", RMS(Denoise(step, 2, 10), exact), 0.157, 5e-4)
	want(t, "error after 50 steps", RMS(Denoise(step, 2, 50), exact), 0.0026, 5e-5)
	same(t, "merged", Denoise(step, 9, 4000), Image{{2, 2, 2, 2, 2, 2, 2, 2}}, 1e-6)
	// exr:imgp-box
	box := Image{{0, 0, 0, 0, 3, 3, 0, 0, 0, 0}}
	same(t, "box", Denoise(box, 1, 2000), Image{{.25, .25, .25, .25, 2, 2, .25, .25, .25, .25}}, 1e-6)
	// the norm of D is the root of 8 cos^2(pi/2N) for N by N pixels
	n := 6
	u := New(n, n, nil).Noisy(1, 1)
	ratio := 0.0
	for k := 0; k < 3000; k++ {
		w := DiffT(Diff(u))
		zero := New(n, n, nil)
		ratio = RMS(w, zero) / RMS(u, zero)
		u = New(n, n, func(i, j int) float64 { return w[i][j] / ratio })
	}
	want(t, "norm of D", ratio, 8*math.Pow(math.Cos(math.Pi/12), 2), 1e-6)
	clean := New(64, 64, func(i, j int) float64 {
		if math.Hypot(float64(i)-31.5, float64(j)-31.5) <= 20 {
			return 1
		}
		if i > 48 && j > 40 {
			return 0.5
		}
		return 0
	})
	f := clean.Noisy(0.2, 3)
	g := Denoise(f, 0.2, 300)
	want(t, "denoised", RMS(g, clean), 0.0438, 5e-5)
	want(t, "smoothed", RMS(Smooth(f, 0.8), clean), 0.1007, 5e-5)
	want(t, "median", RMS(Median(f, 1, 1), clean), 0.0941, 5e-5)
	want(t, "variation, clean", Variation(clean), 163.0, 0.05)
	want(t, "variation, noisy", Variation(f), 1510.2, 0.05)
	want(t, "variation, denoised", Variation(g), 163.6, 0.05)
}

func TestCosines(t *testing.T) {
	gain := func(v []float64) float64 {
		a, g := 0.0, 0.0
		for _, x := range v {
			a += x / float64(len(v))
			g += math.Log(x) / float64(len(v))
		}
		return 10 * math.Log10(a/math.Exp(g))
	}
	c := Cosines(8)
	r := New(8, 8, func(i, j int) float64 { return math.Pow(0.95, math.Abs(float64(i-j))) })
	y := Mul(Mul(c, r), T(c))
	var v []float64
	for k := range y {
		v = append(v, y[k][k])
	}
	for k, x := range []float64{7.0249, .5749, .1733, .0820, .0512, .0370, .0300, .0266} {
		want(t, "variance", v[k], x, 5e-5)
	}
	e := eigen(r)
	want(t, "gain, cosines", gain(v), 8.826, 5e-4)
	want(t, "gain, best", gain(e), 8.846, 5e-4)
	want(t, "gain, formula", 10*math.Log10(math.Pow(1-0.9025, -7./8)), 8.846, 5e-4)
	want(t, "energy in two, best", (e[0]+e[1])/8, 0.9507, 5e-5)
	want(t, "energy in two, cosines", (v[0]+v[1])/8, 0.9500, 5e-5)
	// prop:imgp-dct
	d := New(8, 8, func(i, j int) float64 { // the second difference with reflecting ends
		switch {
		case i == j && (i == 0 || i == 7):
			return 1
		case i == j:
			return 2
		case i-j == 1 || j-i == 1:
			return -1
		}
		return 0
	})
	z := Mul(Mul(c, d), T(c))
	same(t, "diagonal", z, New(8, 8, func(k, l int) float64 {
		if k == l {
			return 2 - 2*math.Cos(math.Pi*float64(k)/8)
		}
		return 0
	}), 1e-12)
}

func TestJPEG(t *testing.T) {
	ramp := New(8, 8, func(i, j int) float64 { return 100 + 8*float64(j) })
	q, g := Block(ramp, 1)
	coef, rounded, zero := New(8, 8, nil), New(8, 8, nil), New(8, 8, nil)
	coef[0] = []float64{0, -145.77, 0, -15.24, 0, -4.55, 0, -1.15}
	rounded[0][1], rounded[0][3] = -13, -1
	c := Cosines(8)
	same(t, "coefficients of the ramp", Mul(Mul(c, New(8, 8, func(i, j int) float64 { return ramp[i][j] - 128 })), T(c)), coef, 5e-3)
	same(t, "the ramp in the file", q, rounded, 0)
	row := []float64{101, 108, 117, 125, 131, 139, 148, 155}
	same(t, "the ramp from the file", g, New(8, 8, func(i, j int) float64 { return row[j] }), 0)
	same(t, "the ramp within 1", g, ramp, 1)
	same(t, "the steps", Image{Table[0]}, Image{{16, 11, 10, 16, 24, 40, 51, 61}}, 0)
	want(t, "the steps of the ramp", rounded[0][1]*Table[0][1], -143, 0)
	want(t, "the steps of the ramp", rounded[0][3]*Table[0][3], -16, 0)
	// chk:imgp-jpeg
	flat := New(8, 8, func(i, j int) float64 { return 140 })
	q, _ = Block(flat, 1)
	zero[0][0] = 6
	same(t, "a flat block in the file", q, zero, 0)
	zero[0][0] = 96
	same(t, "a flat block", Mul(Mul(c, New(8, 8, func(i, j int) float64 { return 12 })), T(c)), zero, 1e-12)
	want(t, "gain for 9 and 1", 5/math.Sqrt(9), 1.67, 5e-3)
	want(t, "gain for 9 and 1 in dB", 10*math.Log10(5/math.Sqrt(9)), 2.22, 5e-3)
	for i, scale := range []float64{0.4, 2, 8} {
		f := Scene(96)
		g, n := JPEG(f, scale)
		want(t, "coefficients", float64(n), []float64{1370, 745, 336}[i], 0)
		want(t, "error", RMS(f, g), []float64{3.05, 7.05, 13.04}[i], 5e-3)
	}
	want(t, "all coefficients", 96*96, 9216, 0)
	want(t, "bytes", 4000*3000*3, 36e6, 0)
}

// huffman returns the cost in bits of the best prefix code for the counts.
func huffman(counts ...int) int {
	cost := 0
	for len(counts) > 1 {
		sort.Ints(counts)
		both := counts[0] + counts[1]
		cost += both
		counts = append([]int{both}, counts[2:]...)
	}
	return cost
}

// TestNumbers computes the numbers in the text that need no picture.
func TestNumbers(t *testing.T) {
	dB := func(x float64) float64 { return 10 * math.Log10(x) }
	// Section 8.1
	want(t, "pixels", 480*640, 307200, 0)
	want(t, "two passes of 15", 15+15, 30, 0)
	want(t, "one pass of 15", 15*15, 225, 0)
	// Section 8.2
	want(t, "noise after smoothing", 1/(2*2*math.Sqrt(math.Pi)), 0.141, 5e-4)
	want(t, "second width", math.Sqrt(13*13-5*5), 12, 1e-12)
	// Section 8.3: the noise is 0.2, the step is 1 and the width is 2
	noise, slope := 0.2/math.Sqrt2, 0.5
	want(t, "noise of a difference", noise, 0.141, 5e-4)
	want(t, "ratio of a difference", slope/noise, 3.5, 0.05)
	want(t, "ratio after smoothing", 1/(2*math.Sqrt(2*math.Pi))/(0.2/(4*math.Sqrt(8*math.Pi))), 20, 1e-9)
	want(t, "noise after smoothing", 0.2*0.0470, 0.01, 1e-3)
	want(t, "corner of the bar", math.Hypot(3, 3), 4.24, 5e-3)
	want(t, "gap over s^2/R", (20.10-19.90)/(2.*2/20), 1, 0.05)
	// Section 8.4
	want(t, "variance of the mean of nine", 1./9, 0.111, 5e-4)
	third := []float64{1. / 3, 1. / 3, 1. / 3}
	m := Separable(Image{{1, 1, 5, 5}, {1, 9, 5, 5}, {1, 1, 5, 5}}, third, third)
	want(t, "mean of the first window", m[1][1], 3.22, 5e-3)
	want(t, "mean of the second window", m[1][2], 4.56, 5e-3)
	// Section 8.6
	dot := New(5, 5, nil)
	dot[2][2] = 1
	want(t, "variation of one pixel", Variation(dot), 2+math.Sqrt2, 1e-12)
	bound := func(k int) float64 { return math.Sqrt(32) * 2 / float64(k+1) } // of the root of the mean square
	want(t, "bound after 10 steps", bound(10), 1.03, 5e-3)
	want(t, "bound after 50 steps", bound(50), 0.222, 5e-4)
	want(t, "height lost", 2*(1./10+1./40), 0.25, 1e-12)
	// Section 8.7
	want(t, "best gain", math.Pow(1-0.95*0.95, -7./8), 7.67, 5e-3)
	two := 1 / math.Sqrt(1-0.95*0.95)
	want(t, "gain of two pixels", two, 3.20, 5e-3)
	want(t, "gain of two pixels in dB", dB(two), 5.05, 5e-3)
	// Section 8.8
	sum := 0.0
	for l := -200000; l <= 200000; l++ {
		sum += Kernel(l, 1) * Kernel(l, 1)
	}
	want(t, "sum of the squares of the kernel", sum, 1./12, 1e-9)
	for i, deg := range []float64{0, 45, 135} { // chk:imgp-radon
		c, s := math.Cos(deg*math.Pi/180), math.Sin(deg*math.Pi/180)
		want(t, "shadow of (1, 1)", c+s, []float64{1, math.Sqrt2, 0}[i], 1e-12)
	}
	// exr:imgp-square: the integral of the projection of a diamond
	area, n := 0.0, 20000
	for k := 0; k < n; k++ {
		s := ((float64(k)+0.5)/float64(n)*2 - 1) / math.Sqrt2
		area += (math.Sqrt2 - 2*math.Abs(s)) * math.Sqrt2 / float64(n)
	}
	want(t, "area of the square", area, 1, 1e-7)
	// Section 8.9
	want(t, "code", float64(huffman(50, 20, 20, 5, 5)), 190, 0)
	want(t, "code by its lengths", 50*1+20*2+20*3+5*4+5*4, 190, 0)
	want(t, "code for equal counts", float64(huffman(20, 20, 20, 20, 20)), 240, 0)
	want(t, "sum of Kraft", 1./2+1./4+1./8+1./16+1./16, 1, 0)
}

func TestRadon(t *testing.T) {
	disc := []Ellipse{{0, 0, 1, 1, 0, 1}}
	want(t, "projection", Project(disc, 0.7, 0.6), 1.6, 1e-12)
	d := 1. / 64
	rec := BackProject(Sinogram(disc, 180, 64, d), d)
	want(t, "center", rec(0, 0), 1, 0.01)
	want(t, "center", rec(0, 0), 0.9997, 5e-5)
	// the kernel is the integral of |sigma| exp(2 pi i sigma l d) over |sigma| <= 1/(2d), times d
	for l := 0; l < 6; l++ {
		s := 0.0
		for k := 0; k < 20000; k++ {
			x := (float64(k) + 0.5) / 40000 / d
			s += 2 * x * math.Cos(2*math.Pi*x*float64(l)*d) / 40000 / d
		}
		want(t, "kernel", Kernel(l, d), s*d, 1e-5)
	}
	for i, m := range []int{8, 16, 32, 64, 180} { // exr:imgp-compute
		f, g := Rebuild(Phantom, m, 64)
		want(t, "error", RMS(f, g), []float64{0.393, 0.216, 0.112, 0.074, 0.063}[i], 5e-4)
		out, all := 0.0, 0.0 // the share of the squared error outside the unit disc
		for k := range f {
			for l := range f[k] {
				e := (f[k][l] - g[k][l]) * (f[k][l] - g[k][l])
				all += e
				if math.Hypot(float64(2*k-63), float64(2*l-63)) > 64 {
					out += e
				}
			}
		}
		if m == 180 {
			want(t, "share of the corners", out/all, 0.30, 5e-3)
		}
	}
	// the noise at the center for the standard deviation 0.01 of the samples
	sum := 0.0
	for l := -64; l <= 64; l++ {
		sum += Kernel(l, d) * Kernel(l, d)
	}
	want(t, "noise at the center", 0.01*math.Pi*math.Sqrt(sum/180), 0.0433, 5e-5)
	want(t, "noise formula", 0.01*math.Pi/(d*math.Sqrt(12*180)), 0.0433, 5e-5)
}
