package ztransform

import (
	"math"
	"math/cmplx"
	"math/rand"
	"testing"
)

// near asks that got equals want to the number of decimals that the text prints.
func near(t *testing.T, name string, got, want float64, decimals int) {
	t.Helper()
	if math.Abs(got-want) > 0.501*math.Pow(10, -float64(decimals)) {
		t.Errorf("%s: got %.12g, want %.12g to %d decimals", name, got, want, decimals)
	}
}

func list(t *testing.T, name string, got, want []float64, decimals int) {
	t.Helper()
	if len(got) < len(want) {
		t.Fatalf("%s: %d numbers, want %d", name, len(got), len(want))
	}
	for i, w := range want {
		near(t, name, got[i], w, decimals)
	}
}

func real1(c ...float64) []complex128 { return Complex(c) }

func decibel(g float64) float64 { return 20 * math.Log10(g) }

// Sections 5.1 and the figure of the opening.
func TestEcho(t *testing.T) {
	list(t, "by hand", Filter([]float64{1}, []float64{0, -0.5}, []float64{1, 2, 0.5, 1, 0}), []float64{1, 2, 0, 0, 0}, 12)
	list(t, "check 1", Filter([]float64{1}, []float64{0.5}, []float64{4, 0, 3, 0, 0}), []float64{4, 2, 4, 2, 1}, 12)
	near(t, "norm of the inverse", 1/(1-0.6), 2.5, 12)
	near(t, "late echo", math.Pow(0.6, 10), 0.0060, 4)
	near(t, "late echo in dB", decibel(math.Pow(0.6, 10)), -44, 0)
	near(t, "second echo", 0.6*0.6, 0.36, 12)
	if math.Pow(2, 40)*1e-6 < 1e6 {
		t.Error("the error after 40 delays is not more than a million")
	}
	// ten taps leave one late echo
	x := make([]float64, 60)
	x[0], x[1] = 1, 2
	y := make([]float64, 60)
	g := make([]float64, 46)
	for k := 0; k < 10; k++ {
		g[5*k] = math.Pow(-0.6, float64(k))
	}
	for n := range y {
		y[n] = x[n]
		if n >= 5 {
			y[n] += 0.6 * x[n-5]
		}
	}
	z := Filter(g, nil, y)
	for n := range z {
		want := x[n]
		if n >= 50 {
			want -= math.Pow(0.6, 10) * x[n-50]
		}
		near(t, "short inverse", z[n], want, 12)
	}
	// the echo that is louder than the voice, backward in time with an error in the last sample
	const a, D = 2.0, 3
	v := []float64{3, -1, 4, 1, -5, 9, 0, 0, 0}
	w := make([]float64, len(v))
	for n := range v {
		w[n] = v[n]
		if n >= D {
			w[n] += a * v[n-D]
		}
	}
	u := make([]float64, len(v)+D)
	for n := len(v) - 1 - D; n >= 0; n-- {
		u[n] = (w[n+D] - u[n+D]) / a
	}
	list(t, "backward", u, v, 12)
}

// Section 5.2.
func TestTransform(t *testing.T) {
	list(t, "double pole", Filter([]float64{1}, []float64{1, -0.25}, Impulse(5)), []float64{1, 1, 0.75, 0.5, 0.3125}, 12)
	// the two signals with one formula, summed at a point of each region
	a := 0.7
	formula := func(z float64) float64 { return 1 / (1 - a/z) }
	s := 0.0
	for n := 0; n < 200; n++ {
		s += math.Pow(a, float64(n)) * math.Pow(1.1, -float64(n))
	}
	near(t, "outside", s, formula(1.1), 10)
	s = 0
	for n := -1; n > -200; n-- {
		s -= math.Pow(a, float64(n)) * math.Pow(0.5, -float64(n))
	}
	near(t, "inside", s, formula(0.5), 10)
	// the integral of the inversion formula for 1/(1 - a/z), over one circle outside and one inside
	inverse := func(rho float64, n int) float64 {
		const K = 4096
		sum := complex(0, 0)
		for k := 0; k < K; k++ {
			z := cmplx.Rect(rho, 2*math.Pi*float64(k)/K)
			sum += 1 / (1 - complex(a, 0)/z) * cmplx.Pow(z, complex(float64(n), 0))
		}
		return real(sum) / K
	}
	near(t, "u[3]", inverse(1, 3), a*a*a, 10)
	near(t, "u[-2]", inverse(1, -2), 0, 10)
	near(t, "v[3]", inverse(0.5, 3), 0, 10)
	near(t, "v[-2]", inverse(0.5, -2), -1/(a*a), 10)
}

// Section 5.3.
func TestRational(t *testing.T) {
	h := Filter([]float64{1, 0, 0, 1}, []float64{1, -0.25}, Impulse(30))
	for n, v := range h {
		f := (9*float64(n) - 15) / math.Pow(2, float64(n))
		if n < 2 {
			f += []float64{16, 4}[n]
		}
		near(t, "double pole", v, f, 9)
	}
	fib := Filter([]float64{1}, []float64{1, 1}, Impulse(51))
	list(t, "Fibonacci", fib, []float64{1, 1, 2, 3, 5, 8}, 12)
	near(t, "h[50]", fib[50], 20365011074, 0)
	phi, psi := (1+math.Sqrt(5))/2, (1-math.Sqrt(5))/2
	near(t, "phi", phi, 1.618, 3)
	near(t, "psi", psi, -0.618, 3)
	near(t, "Binet", (math.Pow(phi, 21)-math.Pow(psi, 21))/math.Sqrt(5), fib[20], 6)
	list(t, "check 2", Filter([]float64{1}, []float64{1.5, -0.5}, Impulse(4)), []float64{1, 1.5, 1.75, 1.875}, 12)
	list(t, "check 3", Filter([]float64{1}, []float64{0, -0.81}, Impulse(5)), []float64{1, 0, -0.81, 0, 0.6561}, 12)
	list(t, "n^2/2^n", Filter([]float64{0, 0.5, 0.25}, []float64{1.5, -0.75, 0.125}, Impulse(5)), []float64{0, 0.5, 1, 9.0 / 8, 1}, 12)
	list(t, "exercise 9", Filter([]float64{1}, []float64{2.5, -1}, Impulse(3)), []float64{1, 2.5, 5.25}, 12)
}

// Section 5.4.
func TestSchurCohn(t *testing.T) {
	check := func(name string, c []complex128, want []float64, stable bool) {
		t.Helper()
		k, ok := SchurCohn(c)
		if ok != stable || len(k) != len(want) {
			t.Fatalf("%s: %v %v", name, k, ok)
		}
		for i, w := range want {
			near(t, name, real(k[i]), w, 5)
			near(t, name, imag(k[i]), 0, 9)
		}
	}
	p := real1(1, -1.2, 0.8, -0.3)
	check("example", p, []float64{-0.3, 0.48352, -0.71111}, true)
	near(t, "largest root", Radius(Roots(p)), 0.67354, 5)
	near(t, "first new coefficient", (-1.2+0.3*0.8)/0.91, -1.05495, 5)
	check("example with 0.7", real1(1, -1.2, 0.8, -0.7), []float64{-0.7, -0.07843, -1.36170}, false)
	check("check 1", real1(1, 0, 0.5), []float64{0.5, 0}, true)
	near(t, "check 1, modulus", Radius(Roots(real1(1, 0, 0.5))), 0.7071, 4)
	check("check 2", real1(1, -0.9, 0.5, 0.2), []float64{0.2, 0.70833, -0.60976}, true)
	check("z - 1", real1(1, -1), []float64{-1}, false)
	check("z - 2", real1(1, -2), []float64{-2}, false)
	check("roots -1/2 and -2", real1(1, 2.5, 1), []float64{1}, false)
	near(t, "cancelled pole", math.Pow(2, 40)*1e-10, 110, 0)

	// 10 000 random polynomials, half of them with complex coefficients
	r := rand.New(rand.NewSource(5))
	inside := 0
	for i := 0; i < 10000; i++ {
		z := make([]complex128, 1+r.Intn(8))
		size := 0.8 + 0.5*r.Float64()
		for j := 0; j < len(z); j++ {
			z[j] = cmplx.Rect(size*math.Sqrt(r.Float64()), 2*math.Pi*r.Float64())
			if i%2 == 0 {
				if j+1 < len(z) {
					z[j+1] = cmplx.Conj(z[j])
					j++
				} else {
					z[j] = complex(real(z[j]), 0)
				}
			}
		}
		c := FromRoots(z)
		radius := Radius(Roots(c))
		if math.Abs(radius-1) < 1e-6 {
			continue
		}
		if _, ok := SchurCohn(c); ok != (radius < 1) {
			t.Fatalf("polynomial %d: test %v, largest root %v", i, ok, radius)
		} else if ok {
			inside++
		}
	}
	if inside < 2000 || inside > 8000 {
		t.Errorf("only one kind of polynomial: %d of 10000 stable", inside)
	}
	// the triangle
	for i := 0; i < 10000; i++ {
		a1, a2 := 5*r.Float64()-2.5, 3*r.Float64()-1.5
		if _, ok := SchurCohn(real1(1, -a1, -a2)); ok != (math.Abs(a2) < 1 && math.Abs(a1) < 1-a2) {
			t.Fatalf("triangle at %v, %v", a1, a2)
		}
	}
}

// Section 5.5.
func TestGeometry(t *testing.T) {
	r, w0 := 0.95, math.Pi/4
	a := []float64{2 * r * math.Cos(w0), -r * r}
	one := []float64{1}
	near(t, "far distance", math.Sqrt(1+r*r), 1.3793, 4)
	near(t, "resonator at w0", Gain(one, a, w0), 14.50, 2)
	near(t, "resonator at 0", Gain(one, a, 0), 1.789, 3)
	near(t, "resonator at pi", Gain(one, a, math.Pi), 0.308, 3)
	for n, h := range Filter(one, a, Impulse(40)) {
		near(t, "resonator response", h, math.Pow(r, float64(n))*math.Sin(float64(n+1)*w0)/math.Sin(w0), 9)
	}
	hz := func(f float64) float64 { return 2 * math.Pi * f / 8000 }
	near(t, "w0", hz(50), 0.03927, 5)
	near(t, "d", hz(10), 0.00785, 5)
	near(t, "pole distance", math.Hypot(0.00785, 0.01), 0.01272, 4)
	near(t, "ratio", hz(10)/math.Hypot(hz(10), 0.01), 0.618, 3)
	b, a := Notch(hz(50), 0.99)
	near(t, "gain at 50 Hz", Gain(b, a, hz(50)), 0, 9)
	near(t, "gain at 60 Hz", Gain(b, a, hz(60)), 0.6178, 4)
	b, a = Notch(hz(50), 0.9)
	near(t, "r = 0.9, gain at 60 Hz", Gain(b, a, hz(60)), 0.0523, 4)
	near(t, "r = 0.9, gain at 200 Hz", Gain(b, a, hz(200)), 0.7291, 4)
	near(t, "samples, r = 0.99", math.Ceil(math.Log(0.01)/math.Log(0.99)), 459, 0)
	near(t, "in ms", 459.0/8, 57, 0)
	near(t, "samples, r = 0.9", math.Ceil(math.Log(0.01)/math.Log(0.9)), 44, 0)
	b, a = Notch(hz(60), 0.99)
	near(t, "exercise, w0", hz(60), 0.047124, 6)
	list(t, "exercise, taps", b, []float64{1, -1.997780, 1}, 6)
	list(t, "exercise, recursion", a, []float64{1.977802, -0.9801}, 6)
	near(t, "exercise, gain at 50 Hz", Gain(b, a, hz(50)), 0.6178, 4)
	near(t, "exercise, r = 0.995", math.Ceil(math.Log(0.01)/math.Log(0.995)), 919, 0)
	near(t, "check 2", Gain([]float64{1, 0, -1}, []float64{0, -0.81}, math.Pi/2), 10.53, 2)
	for w := 0.0; w < 3.1; w += 0.1 {
		if Gain([]float64{1, 0, -1}, []float64{0, -0.81}, w) > 10.53 {
			t.Error("check 2: a larger gain at", w)
		}
	}
}

func TestAllPass(t *testing.T) {
	p := complex(0.3, -0.6)
	H := func(z complex128) complex128 { return (1/z - cmplx.Conj(p)) / (1 - p/z) }
	delay := func(p complex128, w float64) float64 {
		return (1 - real(p*cmplx.Conj(p))) / math.Pow(cmplx.Abs(cmplx.Rect(1, w)-p), 2)
	}
	for w := -3.0; w < 3.1; w += 0.25 {
		near(t, "gain", cmplx.Abs(H(cmplx.Rect(1, w))), 1, 12)
		if cmplx.Abs(H(cmplx.Rect(1.3, w))) >= 1 || cmplx.Abs(H(cmplx.Rect(0.9, w))) <= 1 {
			t.Error("the modulus off the circle is wrong at", w)
		}
		d := 1e-5
		near(t, "delay", -cmplx.Phase(H(cmplx.Rect(1, w+d))/H(cmplx.Rect(1, w-d)))/(2*d), delay(p, w), 6)
	}
	near(t, "delay at 0", delay(0.5, 0), 3, 12)
	near(t, "delay at pi", delay(0.5, math.Pi), 1.0/3, 12)
}

// Section 5.6.
func TestSpectralFactor(t *testing.T) {
	h, err := SpectralFactor([]float64{5, 2})
	if err != nil {
		t.Fatal(err)
	}
	list(t, "5 + 4 cos", h, []float64{2, 1}, 9)
	list(t, "energy of (2, 1)", PartialEnergy(h), []float64{4, 5}, 9)
	list(t, "energy of (1, 2)", PartialEnergy([]float64{1, 2}), []float64{1, 5}, 9)
	if _, err := SpectralFactor([]float64{1, 2}); err == nil {
		t.Error("1 + 4 cos has a factor")
	}
	auto := func(h []float64) []float64 {
		r := make([]float64, len(h))
		for k := range r {
			for n := 0; n+k < len(h); n++ {
				r[k] += h[n] * h[n+k]
			}
		}
		return r
	}
	mirror := func(f []float64) []float64 { // z^{-deg} f(1/z)
		g := make([]float64, len(f))
		for i, v := range f {
			g[len(f)-1-i] = v
		}
		return g
	}
	one, two := []float64{1, -0.5}, []float64{1, -0.8, 0.64}
	h = Mul(one, two)
	list(t, "taps", h, []float64{1, -1.3, 1.04, -0.32}, 12)
	back, err := SpectralFactor(auto(h))
	if err != nil {
		t.Fatal(err)
	}
	list(t, "factor again", back, h, 9)
	e := PartialEnergy(h)
	near(t, "share of two taps", 100*e[1]/e[3], 69, 0)
	all := PartialEnergy(Mul(mirror(one), mirror(two)))
	near(t, "share, all mirrored", 100*all[1]/all[3], 31, 0)
	for _, g := range [][]float64{Mul(mirror(one), two), Mul(one, mirror(two)), Mul(mirror(one), mirror(two))} {
		list(t, "same gain", auto(g), auto(h), 12)
		for n, v := range PartialEnergy(g) {
			if v > e[n]+1e-12 {
				t.Error("a filter with an earlier energy", g)
			}
		}
	}
	// random filters: the factor of the gain has the largest partial sums
	r := rand.New(rand.NewSource(6))
	for i := 0; i < 200; i++ {
		g := make([]float64, 2+r.Intn(5))
		for k := range g {
			g[k] = r.NormFloat64()
		}
		h, err := SpectralFactor(auto(g))
		if err != nil {
			continue // a zero near the circle
		}
		eg, eh := PartialEnergy(g), PartialEnergy(h)
		for n := range eg {
			if eg[n] > eh[n]+1e-6 {
				t.Fatalf("filter %v has more energy in the first %d taps than %v", g, n+1, h)
			}
		}
	}
	list(t, "exercise", auto([]float64{4, 4, 1}), []float64{33, 20, 4}, 12)
	list(t, "exercise", auto([]float64{2, 5, 2}), []float64{33, 20, 4}, 12)
	list(t, "exercise", auto([]float64{1, 4, 4}), []float64{33, 20, 4}, 12)
	list(t, "check 3", auto([]float64{2, -2, 0.5}), auto([]float64{1, -2.5, 1}), 12)
	near(t, "check 3, energy", auto([]float64{2, -2, 0.5})[0], 8.25, 12)
	list(t, "bound of Fejér", auto([]float64{0.5, math.Sqrt2 / 2, 0.5}), []float64{1, math.Sqrt2 / 2, 0.25}, 12)
}

// chain returns the gain of the sections at w.
func chain(s []Section, w float64) float64 {
	g := 1.0
	for _, v := range s {
		g *= Gain(v.B[:], v.A[:], w)
	}
	return g
}

// Section 5.7.
func TestButterworth(t *testing.T) {
	s := Butterworth(2, math.Pi/2)
	list(t, "order 2, taps", s[0].B[:], []float64{0.292893, 0.585786, 0.292893}, 6)
	list(t, "order 2, recursion", s[0].A[:], []float64{0, -0.171573}, 6)
	near(t, "3 - 2 sqrt 2", 3-2*math.Sqrt2, 0.171573, 6)
	s = Butterworth(4, math.Pi/4)
	near(t, "gain at the edge", chain(s, math.Pi/4), 1/math.Sqrt2, 12)
	near(t, "tone of 2000 Hz", 1/math.Pow(chain(s, math.Pi/2), 2), 1155, 1)
	near(t, "in dB", decibel(chain(s, math.Pi/2)/chain(s, 0)), -30.6, 1)
	near(t, "edge without the tangent", 2*math.Atan(math.Pi/8)*8000/(2*math.Pi), 953, 0)
	for N := 1; N <= 7; N++ {
		for w := 0.05; w < 3.1; w += 0.1 {
			u := math.Tan(w/2) / math.Tan(0.4)
			near(t, "squared gain", math.Pow(chain(Butterworth(N, 0.8), w), 2), 1/(1+math.Pow(u, float64(2*N))), 9)
		}
	}
	near(t, "order for 1e-4", math.Ceil(math.Log(1e4-1)/math.Log(4)), 7, 0)
}

// Section 5.8.
func TestRounding(t *testing.T) {
	s := Chebyshev(8, 0.5, 0.05*math.Pi)
	e := math.Sqrt(math.Pow(10, 0.05) - 1)
	near(t, "e", e, 0.34931, 5)
	T8 := func(x float64) float64 {
		return 128*math.Pow(x, 8) - 256*math.Pow(x, 6) + 160*math.Pow(x, 4) - 32*x*x + 1
	}
	for w := 0.0; w < 0.5; w += 0.01 {
		u := T8(math.Tan(w/2) / math.Tan(0.025*math.Pi))
		near(t, "Chebyshev gain", chain(s, w)*math.Sqrt(1+e*e*u*u), 1, 6)
	}
	near(t, "gain at 0 in dB", decibel(chain(s, 0)), -0.5, 9)
	_, a := Direct(s)
	a4 := Round(a, 4)
	for i, w := range map[int]float64{0: 7.7714, 1: -26.4727, 2: 51.6260, 7: -0.8353} {
		near(t, "rounded coefficient", a4[i], w, 9)
	}
	var poles []complex128
	for _, v := range s {
		poles = append(poles, Roots(Complex(Denominator(v.A[:])))...)
	}
	near(t, "largest pole", Radius(poles), 0.9932, 4)
	for d, want := range map[int][2]float64{3: {1.4818, 0.9930}, 4: {1.1839, 0.9932}, 5: {1.1676, 0.9932}, 6: {1.0419, 0.9932}} {
		direct, sections := PoleRadii(s, d)
		near(t, "direct form", direct, want[0], 4)
		near(t, "sections", sections, want[1], 4)
	}
	for d := 2; d <= 12; d++ {
		direct, sections := PoleRadii(s, d)
		if d >= 3 && sections >= 1 || (direct < 1) != (d >= 9) {
			t.Errorf("%d decimals: %v %v", d, direct, sections)
		}
	}
	outside := 0
	for _, z := range Roots(Complex(Denominator(a4))) {
		if cmplx.Abs(z) > 1+1e-6 {
			outside++
		}
	}
	if outside != 3 {
		t.Errorf("%d rounded poles outside the circle", outside)
	}
	sum := 0.0
	for _, v := range a4 {
		sum += math.Round(1e4 * v)
	}
	if sum != 1e4 {
		t.Error("the rounded polynomial is not 0 at 1:", sum)
	}
	// the pole 0.9656 + 0.0304i
	i := 0
	for k, z := range poles {
		if cmplx.Abs(z-complex(0.9656, 0.0304)) < 1e-3 {
			i = k
		}
	}
	near(t, "pole, real part", real(poles[i]), 0.9656, 4)
	near(t, "pole, imaginary part", imag(poles[i]), 0.0304, 4)
	d := 1.0
	for k, z := range poles {
		if k != i {
			d *= cmplx.Abs(poles[i] - z)
		}
	}
	near(t, "product of the distances, in millions", 1e-6/d, 6.4, 1)
	if 5e-5/d < 300 {
		t.Error("the first-order term is less than 300")
	}
	near(t, "distance to the conjugate", 2*imag(poles[i]), 0.0608, 4)
	near(t, "factor in the section", 1/(2*imag(poles[i])), 16.4, 1)
	if m := 5e-5 * (1 + cmplx.Abs(poles[i])) / (2 * imag(poles[i])); m >= 0.002 {
		t.Error("the pole of the section moves by", m)
	}
	// both forms compute the same output from the full numbers
	b, a := Direct(Butterworth(4, 0.8))
	x := []float64{1, -2, 0.5, 3, 0, 0, 1, 4, -1, 0, 0, 0}
	list(t, "two forms", RunSections(Butterworth(4, 0.8), x), Filter(b, a, x), 10)
}

// The bound of the proposition: the remainder after the first-order term is of the size ε².
func TestSensitivity(t *testing.T) {
	roots := []complex128{complex(0.9, 0.09), complex(0.9, -0.09), 0.3}
	c, p := FromRoots(roots), roots[0]
	shift := func(e float64) float64 {
		d := append([]complex128(nil), c...)
		first := complex(0, 0)
		for k := 1; k <= 3; k++ {
			v := complex(e/float64(k), 0)
			d[k] += v
			first += v * cmplx.Pow(p, complex(float64(3-k), 0))
		}
		first /= (p - roots[1]) * (p - roots[2])
		best := math.Inf(1)
		for _, z := range Roots(d) {
			if cmplx.Abs(z-p) < 0.05 {
				best = cmplx.Abs(z - p + first)
			}
		}
		return best
	}
	near(t, "ratio of the remainders", shift(1e-4)/shift(5e-5), 4, 1)
	near(t, "check 1", 0.001/0.18, 0.0056, 4)
	near(t, "constant term", 0.81+0.0081, 0.8181, 12)
}

// The Link section.
func TestLink(t *testing.T) {
	near(t, "sampled pole", math.Exp(-0.1), 0.90484, 5)
	near(t, "bilinear pole", 0.95/1.05, 0.90476, 5)
}
