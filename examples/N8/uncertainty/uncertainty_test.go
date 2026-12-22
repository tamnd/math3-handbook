package uncertainty

import (
	"fmt"
	"math"
	"math/cmplx"
	"testing"
)

const pi = math.Pi

// want fails unless x rounds to w at d decimals.
func want(t *testing.T, name string, x float64, d int, w float64) {
	t.Helper()
	p := math.Pow(10, float64(d))
	if r := math.Round(x*p) / p; math.Abs(r-w) > 1e-9/p {
		t.Errorf("%s = %.*f, want %.*f", name, d+4, x, d, w)
	}
}

func gauss(x float64) float64 { return math.Exp(-pi * x * x) }

// fig:uncp-opening: the product of the widths at half height is 0.8825.
func TestWidths(t *testing.T) {
	for _, a := range []float64{0.25, 1, 4} {
		w, v := 2*math.Sqrt(math.Ln2/(pi*a)), 2*math.Sqrt(a*math.Ln2/pi)
		want(t, "f at half width", math.Exp(-pi*a*w*w/4), 12, 0.5)
		want(t, "f^ at half width", math.Exp(-pi*v*v/(4*a)), 12, 0.5)
		want(t, "product", w*v, 4, 0.8825)
	}
}

// alg:uncp-spreads, ex:uncp-exponential, exr:uncp-compute and Section 11.2:
// the products for the Gaussian, e^{-|x|}, the triangle and h_1.
func TestSpreads(t *testing.T) {
	bound := 1 / (4 * pi)
	want(t, "bound", bound, 7, 0.0795775)
	prod := func(f func(float64) float64, a float64, n int) float64 {
		x, y := Spreads(f, a, n)
		return x * y
	}
	exp := func(x float64) float64 { return math.Exp(-math.Abs(x)) }
	tri := func(x float64) float64 { return math.Max(0, 1-math.Abs(x)) }
	h1 := func(x float64) float64 { return 2 * math.Sqrt(2*pi) * x * gauss(x) }
	want(t, "Gaussian", prod(gauss, 20, 100000), 7, 0.0795775)
	want(t, "exponential", prod(exp, 20, 100000), 7, 0.1125395)
	want(t, "exponential", math.Sqrt2*bound, 7, 0.1125395)
	want(t, "triangle", prod(tri, 20, 100000), 6, 0.087173)
	want(t, "triangle", math.Sqrt(1.2)*bound, 6, 0.087173)
	want(t, "h_1", prod(h1, 20, 100000), 6, 0.238732)
	want(t, "h_1", 3*bound, 6, 0.238732)
	x, y := Spreads(gauss, 20, 100000)
	want(t, "Delta of the Gaussian", x, 4, 0.2821)
	want(t, "Delta of its transform", y, 4, 0.2821)
	x, y = Spreads(exp, 20, 100000)
	want(t, "Delta of e^-|x|", x, 4, 0.7071)
	want(t, "Delta of its transform", y, 4, 0.1592)
	want(t, "least area", 4*bound, 4, 0.3183)
	want(t, "area", 4*x*y, 4, 0.4502)
	box := func(x float64) float64 {
		if x+1e-9 >= -0.5 && x+1e-9 < 0.5 {
			return 1
		}
		return 0
	}
	x, y = Spreads(box, 2, 400)
	want(t, "box, h = 1e-2", y, 4, 2.2508)
	want(t, "box, Delta", x, 3, 0.289)
	_, y = Spreads(box, 2, 40000)
	want(t, "box, h = 1e-4", y, 3, 22.508)
}

// The spread of e^{-|x|} on the side of the frequencies, from the closed form
// 2/(1 + 4 pi^2 xi^2), and exr:uncp-moved: |xf|^2 = 9 + 1/(4 pi).
func TestClosedForms(t *testing.T) {
	h, s := 1e-3, 0.0
	for xi := h / 2; xi < 2000; xi += h {
		c := 2 / (1 + 4*pi*pi*xi*xi)
		s += 2 * h * xi * xi * c * c
	}
	if math.Abs(math.Sqrt(s)-1/(2*pi)) > 1e-4 {
		t.Errorf("norm %.8f", math.Sqrt(s))
	}
	var n, m float64
	for x := -5.0; x < 11; x += h {
		y := gauss(x-3) * gauss(x-3)
		n += y
		m += x * x * y
	}
	want(t, "moved Gaussian", m/n, 6, 9.079577)
	// exr:uncp-moved: the right side of eq:uncp-heisenberg for this function.
	want(t, "moved Gaussian, bound", 4*pi*math.Sqrt(m/n*(25+1/(4*pi))), 1, 189.6)
}

// ex:uncp-sinc and fig:uncp-paley-wiener: ln F(iy) at y = 2.
func TestGrowth(t *testing.T) {
	lnF := func(y float64) float64 { return math.Log(math.Sinh(y) / y) }
	want(t, "M = 1/2", lnF(2*pi), 3, 3.752)
	want(t, "M = 1", lnF(4*pi), 3, 9.342)
	want(t, "formula", 2*pi-math.Log(4*pi)+math.Log(1-math.Exp(-4*pi)), 3, 3.752)
}

func ind(n int, js ...int) []complex128 {
	f := make([]complex128, n)
	for _, j := range js {
		f[j] = 1
	}
	return f
}

// fig:uncp-finite, exr:uncp-evens, exr:uncp-recovery and the prime p = 7.
func TestSupports(t *testing.T) {
	for _, c := range []struct {
		n     int
		js    []int
		t     string
		count int
	}{
		{12, []int{0, 3, 6, 9}, "[0 4 8]", 12},
		{12, []int{0, 1}, "[0 1 2 3 4 5 7 8 9 10 11]", 22},
		{12, []int{0, 1, 2}, "[0 1 2 3 5 6 7 9 10 11]", 30},
		{8, []int{0, 2, 4, 6}, "[0 4]", 8},
		{8, []int{0, 1}, "[0 1 2 3 5 6 7]", 14},
	} {
		s, u := Supports(ind(c.n, c.js...), 1e-9)
		if fmt.Sprint(s) != fmt.Sprint(c.js) || fmt.Sprint(u) != c.t || len(s)*len(u) != c.count {
			t.Errorf("N = %d: %v %v", c.n, s, u)
		}
	}
	d := ind(12, 0, 3)
	d[6], d[9] = 1, 1
	if _, u := Supports(d, 1e-9); fmt.Sprint(u) != "[0 4 8]" {
		t.Errorf("recovery: %v", u)
	}
	least := 99
	for m := 1; m < 128; m++ {
		var js []int
		for j := 0; j < 7; j++ {
			if m>>j&1 == 1 {
				js = append(js, j)
			}
		}
		s, u := Supports(ind(7, js...), 1e-9)
		least = min(least, len(s)+len(u))
	}
	if least != 8 {
		t.Errorf("p = 7: least sum %d", least)
	}
}

// ex:uncp-chirp, alg:uncp-stft and fig:uncp-spectrogram: c = 2.
func TestChirp(t *testing.T) {
	const c = 2.0
	f := func(t float64) complex128 { return cmplx.Exp(complex(0, pi*c*t*t)) }
	exact := func(x, xi float64) float64 {
		return math.Sqrt(2/(1+c*c)) * math.Exp(-2*pi*(xi-c*x)*(xi-c*x)/(1+c*c))
	}
	want(t, "peak", Spectrogram(f, 1, 2, 6, 1200), 4, 0.6325)
	want(t, "(1, 3)", Spectrogram(f, 1, 3, 6, 1200), 4, 0.1800)
	for _, p := range [][2]float64{{0, 0}, {-1, 1}, {0.5, 0.2}, {1.5, 4}} {
		if d := math.Abs(Spectrogram(f, p[0], p[1], 6, 1200) - exact(p[0], p[1])); d > 1e-12 {
			t.Errorf("%v: error %g", p, d)
		}
	}
}
