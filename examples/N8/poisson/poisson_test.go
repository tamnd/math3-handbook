package poisson

import (
	"math"
	"math/cmplx"
	"testing"
)

const pi = math.Pi

func near(t *testing.T, name string, got, value, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-value) > tol {
		t.Errorf("%s = %.15g, want %.15g", name, got, value)
	}
}

func nearC(t *testing.T, name string, got, value complex128, tol float64) {
	t.Helper()
	if cmplx.IsNaN(got) || cmplx.Abs(got-value) > tol {
		t.Errorf("%s = %.15g, want %.15g", name, got, value)
	}
}

// want checks that got, rounded to d decimals, is value.
func want(t *testing.T, name string, got, value float64, d int) {
	t.Helper()
	p := math.Pow(10, float64(d))
	if math.Round(got*p)/p != value {
		t.Errorf("%s = %.*f, want %.*f", name, d+3, got, d, value)
	}
}

func atMost(t *testing.T, name string, got, bound float64) {
	t.Helper()
	if !(got <= bound) {
		t.Errorf("%s = %.6g, not at most %.6g", name, got, bound)
	}
}

// sum adds g(n) over |n| <= N, the small terms first.
func sum(N int, g func(float64) float64) float64 {
	s := 0.0
	for n := N; n > 0; n-- {
		s += g(float64(n)) + g(-float64(n))
	}
	return s + g(0)
}

// integral is the midpoint rule with M points on [a, b].
func integral(a, b float64, M int, g func(float64) float64) float64 {
	h := (b - a) / float64(M)
	s := 0.0
	for j := range M {
		s += g(a + (float64(j)+0.5)*h)
	}
	return s * h
}

func tri(x float64) float64 { return math.Max(1-math.Abs(x), 0) }

// Opening and Section 7.1.
func TestTwoSums(t *testing.T) {
	f := func(x float64) float64 { return 1 / (1 + x*x) }
	g := func(k float64) float64 { return pi * math.Exp(-2*pi*math.Abs(k)) }
	c := pi / math.Tanh(pi)
	want(t, "pi coth pi", c, 3.1533481, 7)
	want(t, "N = 10", sum(10, f), 2.9635856, 7)
	want(t, "N = 100", sum(100, f), 3.1334484, 7)
	want(t, "N = 1000", sum(1000, f), 3.1513491, 7)
	want(t, "left out at 1000", c-sum(1000, f), 0.002, 4)
	near(t, "error near 2/N", (c-sum(1000, f))*500, 1, 1e-3)
	want(t, "K = 0", sum(0, g), 3.1415927, 7)
	want(t, "K = 1", sum(1, g), 3.1533261, 7)
	want(t, "K = 2", sum(2, g), 3.1533481, 7)
	want(t, "K = 3", sum(3, g), 3.1533481, 7)
	atMost(t, "error at K = 3", c-sum(3, g), 1e-10)
	want(t, "term k = 1", g(1), 0.00587, 5)
	want(t, "C_1", math.Sqrt(c), 1.7757669, 7)

	want(t, "sum of e^{-n^2}", sum(10, func(n float64) float64 { return math.Exp(-n * n) }), 1.7726372, 7)
	want(t, "dual sum", math.Sqrt(pi)*sum(3, func(k float64) float64 { return math.Exp(-pi * pi * k * k) }), 1.7726372, 7)
	want(t, "sqrt pi", math.Sqrt(pi), 1.7724539, 7)
	r := 2 * math.Exp(-pi*pi)
	want(t, "relative first terms", r, 0.000103, 6)
	atMost(t, "one part in 9000", r, 1.0/9000)
	atMost(t, "other terms", 2*math.Exp(-4*pi*pi)*1.01, 1e-16)
	// Check question 1: the sums for e^{-2 pi |x|} are coth pi.
	near(t, "check sum", sum(20, func(n float64) float64 { return math.Exp(-2 * pi * math.Abs(n)) }), c/pi, 1e-14)
}

// Section 7.2: periodizations and the heat kernel.
func TestPeriodization(t *testing.T) {
	per := func(sigma, x float64) float64 {
		return sum(30, func(n float64) float64 { return math.Exp(-pi*(x+n)*(x+n)/sigma/sigma) / sigma })
	}
	want(t, "narrow, height", per(0.2, 0), 5, 10)
	want(t, "wide, smallest", per(1, 0.5), 0.9136, 4)
	want(t, "wide, largest", per(1, 0), 1.0864, 4)
	for x := 0.0; x < 1; x += 0.01 {
		if v := per(1, x); v < 0.91357 || v > 1.08644 {
			t.Errorf("wide at %v = %v", x, v)
		}
		near(t, "triangle", tri(x)+tri(x-1), 1, 1e-15)
	}
	fourier := func(tt, th float64) float64 {
		return sum(60, func(n float64) float64 { return math.Exp(-n*n*tt) * math.Cos(n*th) })
	}
	gauss := func(tt, th float64) float64 {
		return math.Sqrt(pi/tt) * sum(20, func(k float64) float64 { return math.Exp(-(th - 2*pi*k) * (th - 2*pi*k) / 4 / tt) })
	}
	for _, tt := range []float64{0.1, 0.5, 1, 3} {
		for th := -3.0; th <= 3; th += 0.5 {
			near(t, "heat kernel", fourier(tt, th), gauss(tt, th), 1e-13)
			d := gauss(tt, th) - math.Sqrt(pi/tt)*math.Exp(-th*th/4/tt)
			atMost(t, "other Gaussians", d, gauss(tt, pi)*(1+1e-12))
		}
	}
	want(t, "H_1(0)", gauss(1, 0), 1.77264, 5)
	want(t, "middle Gaussian", math.Sqrt(pi), 1.77245, 5)
	want(t, "H_1(pi)", gauss(1, pi), 0.30063, 5)
	want(t, "one Gaussian at pi", math.Sqrt(pi)*math.Exp(-pi*pi/4), 0.15031, 5)
	// exr:psum-heat-small.
	want(t, "10^10 H_{0.1}(pi)", 1e10*gauss(0.1, pi), 2.16, 2)
	near(t, "two terms", 2*math.Sqrt(10*pi)*math.Exp(-2.5*pi*pi)/gauss(0.1, pi), 1, 1e-13)
	atMost(t, "rounding of the Fourier series", math.Abs(fourier(0.1, pi)-gauss(0.1, pi)), 1e-14)
	// The Poisson kernel.
	y, x := 0.3, 0.2
	r := math.Exp(-2 * pi * y)
	left := sum(2000000, func(n float64) float64 { return y / pi / ((x+n)*(x+n) + y*y) })
	near(t, "Poisson kernel", left, (1-r*r)/(1-2*r*math.Cos(2*pi*x)+r*r), 1e-6)
	// exr:psum-exp.
	for x := 0.0; x <= 1; x += 0.125 {
		s := sum(60, func(n float64) float64 { return math.Exp(-math.Abs(x + n)) })
		near(t, "periodization of e^{-|x|}", s, math.Cosh(x-0.5)/math.Sinh(0.5), 1e-14)
	}
	want(t, "coth 1/2", 1/math.Tanh(0.5), 2.1640, 4)
}

// tent is T_j of ex:psum-failure at u in [0, 1].
func tent(j int, u float64) float64 {
	p := func(j int) float64 {
		if j <= 0 {
			return math.Pow(2, float64(j-1))
		}
		return 1 - math.Pow(2, float64(-j-1))
	}
	switch a, b, c := p(j-1), p(j), p(j+1); {
	case a < u && u <= b:
		return (u - a) / (b - a)
	case b < u && u < c:
		return (c - u) / (c - b)
	}
	return 0
}

// Section 7.3: the failing example, the trapezoid rule and lattices.
func TestFormula(t *testing.T) {
	for u := 0.01; u < 1; u += 0.01 {
		s := 0.0
		for j := -12; j <= 12; j++ {
			s += tent(j, u)
		}
		near(t, "tents add up to 1", s, 1, 1e-12)
	}
	trap := func(h float64) float64 { return 2 * (math.Exp(-pi/h/h) + math.Exp(-4*pi/h/h)) }
	want(t, "10^6 error, h = 1/2", 1e6*trap(0.5), 7.0, 1)
	near(t, "trapezoid sum, h = 1/2", 0.5*sum(20, func(n float64) float64 { return math.Exp(-pi * n * n / 4) }), 1+trap(0.5), 1e-15)
	want(t, "10^22 error, h = 1/4", 1e22*trap(0.25), 3, 0)
	h := 0.01
	near(t, "e^{-|x|}", h/math.Tanh(h/2)-2, h*h/6, 1e-9)
	near(t, "its dual series", sum(200000, func(k float64) float64 { return 2 * h * h / (h*h + 4*pi*pi*k*k) })-2, h*h/6, 1e-9)

	want(t, "sqrt 3/2", math.Sqrt(3)/2, 0.8660, 4)
	want(t, "2/sqrt 3", 2/math.Sqrt(3), 1.1547, 4)
	// Rows of A and of the dual basis: the hexagonal lattice, and the
	// lattice of exr:psum-dual-lattice.
	s3 := math.Sqrt(3)
	for _, c := range [][4][2]float64{
		{{1, 0}, {0.5, s3 / 2}, {1, -1 / s3}, {0, 2 / s3}},
		{{1, 0}, {0.5, 1}, {1, -0.5}, {0, 1}},
	} {
		for i := range 2 {
			for j := range 2 {
				d := 0.0
				if i == j {
					d = 1
				}
				near(t, "dual basis", c[i][0]*c[2+j][0]+c[i][1]*c[2+j][1], d, 1e-15)
			}
		}
		area := c[0][0]*c[1][1] - c[0][1]*c[1][0]
		th := func(a, b [2]float64, tt float64) float64 {
			return sum(30, func(m float64) float64 {
				return sum(30, func(n float64) float64 {
					x, y := m*a[0]+n*b[0], m*a[1]+n*b[1]
					return math.Exp(-pi * tt * (x*x + y*y))
				})
			})
		}
		near(t, "lattice formula", th(c[0], c[1], 0.7), th(c[2], c[3], 1/0.7)/0.7/area, 1e-13)
	}
	u, w := [2]float64{1, -1 / s3}, [2]float64{0, 2 / s3}
	cos := (u[0]*w[0] + u[1]*w[1]) / math.Hypot(u[0], u[1]) / math.Hypot(w[0], w[1])
	near(t, "angle", cos, -0.5, 1e-15)
	want(t, "check question 1", sum(5, func(n float64) float64 { return math.Exp(-4 * pi * n * n) }), 1.00001, 5)
	want(t, "check question 1, dual", Theta(0.25)/2, 1.00001, 5)
}

// Section 7.4.
func TestTheta(t *testing.T) {
	want(t, "theta(1)", Theta(1), 1.0864348, 7)
	want(t, "theta(1), ten decimals", Theta(1), 1.0864348112, 10)
	want(t, "theta(1), closed form", math.Pow(pi, 0.25)/math.Gamma(0.75), 1.0864348, 7)
	K := integral(0, pi/2, 200, func(p float64) float64 { return 1 / math.Sqrt(1-math.Sin(p)*math.Sin(p)/2) })
	near(t, "theta(1)^2 = 2K/pi", Theta(1)*Theta(1), 2*K/pi, 1e-14)
	want(t, "theta(4)", Theta(4), 1.000007, 6)
	want(t, "theta(1/4)", Theta(0.25), 2.000014, 6)
	want(t, "10^13 (theta(0.1) - 0.1^{-1/2})", 2e13*math.Sqrt(10)*math.Exp(-10*pi), 1.4, 1)
	want(t, "theta(0.01)", Theta(0.01), 10, 10)
	atMost(t, "log10 e^{-100 pi}", -100*pi/math.Ln10, -136)
	atMost(t, "terms |n| >= 4", 2*math.Exp(-16*pi)/(1-math.Exp(-9*pi)), 3e-22)
	for _, x := range []float64{0.05, 0.3, 0.8, 1, 1.7} {
		near(t, "against the series", Theta(x), series(x, 60), 1e-13)
	}
	d := func(h float64) float64 { return (Theta(1+h) - Theta(1-h)) / 2 / h }
	near(t, "slope at 1", d(1e-4), -Theta(1)/4, 1e-7)
	// Two variables, at complex points.
	th := func(x, z complex128) complex128 {
		var s complex128
		for n := -40; n <= 40; n++ {
			m := complex(float64(n), 0)
			s += cmplx.Exp(-pi*m*m*z + 2i*pi*m*x)
		}
		return s
	}
	x, z := 0.3+0.2i, 0.8-0.6i
	nearC(t, "law in two variables", th(x, 1/z), cmplx.Sqrt(z)*cmplx.Exp(-pi*z*x*x)*th(1i*x*z, z), 1e-12)
	nearC(t, "shift by iz", th(x+1i*z, z), cmplx.Exp(pi*z-2i*pi*x)*th(x, z), 1e-10)
	nearC(t, "period 2i", th(0, z+2i), th(0, z), 1e-12)
	near(t, "alternating", real(th(0.5, 0.4)), sum(20, func(k float64) float64 { return math.Exp(-pi * (k + 0.5) * (k + 0.5) / 0.4) })/math.Sqrt(0.4), 1e-14)
	// exr:psum-theta-hermite, part 2.
	near(t, "Hermite sum", sum(10, func(n float64) float64 { return (n*n - 0.25/pi) * math.Exp(-pi*n*n) }), 0, 1e-15)
	// exr:psum-jacobi.
	t2 := func(t float64) float64 {
		return sum(40, func(n float64) float64 { return math.Exp(-pi * (n + 0.5) * (n + 0.5) * t) })
	}
	t4 := func(t float64) float64 {
		return sum(40, func(n float64) float64 { return math.Cos(pi*n) * math.Exp(-pi*n*n*t) })
	}
	for _, x := range []float64{0.3, 1, 1.9} {
		near(t, "Jacobi", math.Pow(Theta(x), 4), math.Pow(t2(x), 4)+math.Pow(t4(x), 4), 1e-12)
		near(t, "sum of squares", Theta(x)*Theta(x)+t4(x)*t4(x), 2*Theta(2*x)*Theta(2*x), 1e-13)
		near(t, "difference of squares", Theta(x)*Theta(x)-t4(x)*t4(x), 2*t2(2*x)*t2(2*x), 1e-13)
		near(t, "square of theta_2", t2(x)*t2(x), 2*t2(2*x)*Theta(2*x), 1e-13)
		near(t, "theta_4 and theta_2", t4(1/x), math.Sqrt(x)*t2(x), 1e-13)
	}
}

// series is the sum of e^{-pi n^2 t} over |n| <= N.
func series(t float64, N int) float64 {
	return sum(N, func(n float64) float64 { return math.Exp(-pi * n * n * t) })
}

// exr:psum-theta-compute: the smallest N for an error below 5e-10.
func TestThetaTerms(t *testing.T) {
	smallest := func(x, scale float64) int {
		for N := 0; ; N++ {
			tail := 0.0
			for n := N + 200; n > N; n-- {
				tail += 2 * math.Exp(-pi*float64(n*n)*x)
			}
			if scale*tail < 5e-10 {
				return N
			}
		}
	}
	for _, c := range []struct {
		t       float64
		N, dual int
	}{{0.01, 26, 0}, {0.1, 8, 0}, {1, 2, 2}} {
		if N := smallest(c.t, 1); N != c.N {
			t.Errorf("t = %v: N = %d, want %d", c.t, N, c.N)
		}
		if N := smallest(1/c.t, 1/math.Sqrt(c.t)); N != c.dual {
			t.Errorf("t = %v: N' = %d, want %d", c.t, N, c.dual)
		}
	}
	want(t, "53 terms at 0.01", series(0.01, 26), 10, 9)
	want(t, "sqrt t theta(t)", math.Sqrt(0.01)*series(0.01, 26), 1, 10)
	want(t, "theta(0.1)", Theta(0.1), 3.1622776602, 10)
}

// Section 7.5.
func TestGaussSum(t *testing.T) {
	factor := [4]complex128{1 + 1i, 1, 0, 1i}
	for N := 1; N <= 200; N++ {
		p := GaussPath(N)
		g := p[N-1]
		nearC(t, "Gauss sum", g, factor[N%4]*complex(math.Sqrt(float64(N)), 0), 1e-11)
		formula := (1 + 1i) * (1 + cmplx.Pow(1i, complex(float64(-(N%4)), 0))) / 2
		nearC(t, "factor", formula, factor[N%4], 1e-14)
	}
	last := func(N int) complex128 { return GaussPath(N)[N-1] }
	want(t, "G(5)", real(last(5)), 2.2360680, 7)
	want(t, "1 + 4 cos 72", 1+4*math.Cos(2*pi/5), 2.2360680, 7)
	want(t, "G(7)/i", imag(last(7)), 2.6457513, 7)
	want(t, "G(13)", real(last(13)), 3.6055513, 7)
	nearC(t, "G(3)", last(3), complex(0, math.Sqrt(3)), 1e-14)
	nearC(t, "G(8)", last(8), complex(2*math.Sqrt2, 2*math.Sqrt2), 1e-13)
	// exr:psum-gauss-small.
	z := cmplx.Exp(2i * pi / 7)
	eta := z + z*z + z*z*z*z
	nearC(t, "eta", eta, complex(-0.5, math.Sqrt(7)/2), 1e-14)
	// The estimate eq:psum-gauss-class and the two limits for N = 5.
	eps := 1e-4
	N := 5.0
	left := complex(0, 0)
	for n := -800; n <= 800; n++ {
		m := float64(n)
		left += cmplx.Exp(complex(-pi*eps*m*m, 2*pi*float64(n*n%5)/N))
	}
	nearC(t, "limit", left*complex(math.Sqrt(eps), 0), last(5)/5, 1e-6)
}

// f1 is the function of ex:psum-sampling, sinc(x/2)^2/2.
func f1(x float64) float64 { return Sinc(x/2) * Sinc(x/2) / 2 }

func samples(f func(float64) float64, W float64, N int) []float64 {
	a := make([]float64, 2*N+1)
	for n := -N; n <= N; n++ {
		a[n+N] = f(float64(n) / W)
	}
	return a
}

// Section 7.6.
func TestSampling(t *testing.T) {
	want(t, "f(1/2)", f1(0.5), 0.405285, 6)
	near(t, "4/pi^2", f1(0.5), 4/pi/pi, 1e-15)
	near(t, "sample at 3", f1(3), 2/pi/pi/9, 1e-15)
	near(t, "sample at 2", f1(2), 0, 1e-30)
	a := samples(f1, 1, 1)
	want(t, "term 0", a[1]*Sinc(0.5), 0.318310, 6)
	want(t, "term 1", a[2]*Sinc(-0.5), 0.129006, 6)
	want(t, "term -1", a[0]*Sinc(1.5), -0.043002, 6)
	want(t, "three terms", Sample(1, a, 0.5), 0.404314, 6)
	want(t, "error", f1(0.5)-Sample(1, a, 0.5), 0.00097, 5)
	tail := func(f func(float64) float64, N int) float64 {
		s := 0.0
		for n := 400000; n > N; n-- {
			s += f(float64(n))*f(float64(n)) + f(-float64(n))*f(-float64(n))
		}
		return math.Sqrt(s)
	}
	want(t, "bound, N = 1", tail(f1, 1), 0.0347, 4)
	want(t, "10^5 error, N = 9", 1e5*(f1(0.5)-Sample(1, samples(f1, 1, 9), 0.5)), 1.1, 1)
	near(t, "value at a sample", Sample(1, a, 1), a[2], 0)
	sup := func(f func(float64) float64, N int) float64 {
		a, m := samples(f, 1, N), 0.0
		for x := -float64(N) - 10; x <= float64(N)+10; x += 0.05 {
			m = math.Max(m, math.Abs(f(x)-Sample(1, a, x)))
		}
		return m
	}
	f0 := func(x float64) float64 { return Sinc(x - 0.5) }
	for _, N := range []int{1, 9, 30} {
		atMost(t, "sup, f1", sup(f1, N), tail(f1, N))
		atMost(t, "sup, f0", sup(f0, N), tail(f0, N))
	}
	near(t, "energy of f1", sum(100000, func(n float64) float64 { return f1(n) * f1(n) }), 1.0/3, 1e-12)
	near(t, "sinc squares", sum(200000, func(n float64) float64 { return Sinc(0.3-n) * Sinc(0.3-n) }), 1, 1e-5)
	// Check question 3 and exr:psum-zeta-four.
	near(t, "sinc^4", 0.5*sum(20000, func(n float64) float64 { return math.Pow(Sinc(n/2), 4) }), 2.0/3, 1e-12)
	near(t, "g(0)", integral(-1, 1, 2000, func(x float64) float64 { return tri(x) * tri(x) }), 2.0/3, 1e-6)
	z4 := 0.0
	for k := 5000; k > 0; k-- {
		z4 += math.Pow(float64(k), -4)
	}
	near(t, "zeta(4)", z4, math.Pow(pi, 4)/90, 1e-11)
	// Folding: 7 at the rate 10 looks like -3; exr:psum-nyquist.
	for n := -20; n <= 20; n++ {
		x := float64(n)
		near(t, "7 and -3", math.Cos(2*pi*7*x/10+0.4), math.Cos(-2*pi*3*x/10+0.4), 1e-12)
		s := x / 250
		near(t, "250 samples", math.Cos(200*pi*s)+math.Sin(300*pi*s), math.Cos(200*pi*s)-math.Sin(200*pi*s), 1e-12)
		near(t, "1 and 5 at 4", math.Sin(2*pi*x/4), math.Sin(10*pi*x/4), 1e-12)
	}
}

// exr:psum-coth-a, exr:psum-fejer, exr:psum-oversampling, Section 7.7.
func TestExercises(t *testing.T) {
	s := sum(1000000, func(n float64) float64 { return 1 / (4 + n*n) })
	near(t, "a = 2", s, pi/2/math.Tanh(2*pi), 3e-6)
	x := 0.3
	near(t, "1/sin^2", sum(1000000, func(n float64) float64 { return 1 / (x + n) / (x + n) }), pi*pi/math.Pow(math.Sin(pi*x), 2), 3e-6)
	N := 4.0
	per := sum(1000000, func(n float64) float64 { return N * math.Pow(Sinc(N*(x+n)), 2) })
	near(t, "Fejer", per, sum(3, func(k float64) float64 { return (1 - math.Abs(k)/N) * math.Cos(2*pi*k*x) }), 1e-6)
	near(t, "odd squares", sum(1000000, func(n float64) float64 { return 1 / (2*n + 1) / (2*n + 1) }), pi*pi/4, 1e-6)
	// Oversampling at W = 2 of the function f1.
	W := 2.0
	kappa := func(x float64) float64 { return W * Sinc(W*x) * Sinc((W-1)*x) }
	near(t, "oversampling", sum(4000, func(n float64) float64 { return f1(n/W) * kappa(x-n/W) })/W, f1(x), 1e-9)
	near(t, "transform of kappa at 0.9", integral(-400, 400, 160000, func(x float64) float64 { return kappa(x) * math.Cos(2*pi*0.9*x) }), 0.6, 1e-4)
	// exr:psum-shannon, part 3: f from f and f' at every other sample point.
	df := func(x float64) float64 { return (f1(x+1e-5) - f1(x-1e-5)) / 2e-5 }
	v := sum(2000, func(n float64) float64 {
		u := Sinc((x - 2*n) / 2)
		return (f1(2*n) + (x-2*n)*df(2*n)) * u * u
	})
	near(t, "f and f'", v, f1(x), 1e-6)
	// Section 7.7.
	near(t, "FFT count", 512*math.Log2(1024), 5120, 0)
	if 1024*1024 != 1048576 {
		t.Error("N^2")
	}
	near(t, "finite formula", 1+3, (10.0+(1-2+3-4))/2, 0)
}
