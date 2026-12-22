package pde

import (
	"math"
	"math/cmplx"
	"testing"
)

const pi = math.Pi

func near(t *testing.T, name string, got, value, tol float64) {
	t.Helper()
	if !(math.Abs(got-value) <= tol) {
		t.Errorf("%s = %.15g, want %.15g", name, got, value)
	}
}

func gauss(x float64) complex128 { return complex(math.Exp(-pi*x*x), 0) }

func simpson(f func(float64) float64, a, b float64, n int) float64 {
	h := (b - a) / float64(n)
	s := f(a) + f(b)
	for j := 1; j < n; j++ {
		s += float64(2+2*(j%2)) * f(a+float64(j)*h)
	}
	return s * h / 3
}

// The transform and its inverse, and the direct sum.
func TestTransform(t *testing.T) {
	x := []complex128{1, 2i, -3, 4 - 1i, 0.5, 0, 7, 1i}
	c := Forward(x)
	for k := range c {
		var s complex128
		for j, v := range x {
			s += v * cmplx.Rect(1, -2*pi*float64(j*k)/8)
		}
		near(t, "fft", cmplx.Abs(c[k]-s), 0, 1e-13)
	}
	for j, v := range Backward(c) {
		near(t, "inverse", cmplx.Abs(v-x[j]), 0, 1e-14)
	}
}

// Section 12.2: the heights and the mass of the kernel, the semigroup rule,
// the indicator of [-1, 1], and alg:fpde-heat against the exact solution with
// the peak (1 + 4 pi t)^(-1/2).
func TestHeat(t *testing.T) {
	for _, c := range []struct{ t, h float64 }{{0.01, 2.8209}, {0.1, 0.8921}, {1, 0.2821}} {
		near(t, "height", HeatKernel(1, 0, c.t), c.h, 5e-5)
		near(t, "mass", simpson(func(x float64) float64 { return HeatKernel(1, x, c.t) }, -20, 20, 20000), 1, 1e-10)
		near(t, "variance", simpson(func(x float64) float64 { return x * x * HeatKernel(1, x, c.t) }, -30, 30, 30000), 2*c.t, 1e-9)
	}
	near(t, "K_s * K_t", simpson(func(y float64) float64 {
		return HeatKernel(1, 0.7-y, 0.3) * HeatKernel(1, y, 0.5)
	}, -20, 20, 4000), HeatKernel(1, 0.7, 0.8), 1e-12)
	near(t, "box at 0, 0.1", BoxHeat(0, 0.1), 0.9747, 5e-5)
	near(t, "box at 0, 1", BoxHeat(0, 1), 0.5205, 5e-5)
	near(t, "box at 1, 0.01", BoxHeat(1, 0.01), 0.5, 5e-5)
	near(t, "box at 3, 1", BoxHeat(3, 1), 0.0763, 5e-5)
	near(t, "box at 3, 0.01 positive", math.Log10(BoxHeat(3, 0.01)), -44.98, 0.01)
	near(t, "box as an integral", simpson(func(y float64) float64 { return HeatKernel(1, 0.4-y, 0.1) }, -1, 1, 4000), BoxHeat(0.4, 0.1), 1e-12)

	const n, length = 256, 32.0
	x := Points(n, length)
	f := Sample(gauss, x)
	for _, s := range []float64{0.01, 0.1, 1} {
		u := Heat(f, length, s)
		near(t, "peak", real(u[n/2]), 1/math.Sqrt(1+4*pi*s), 1e-13)
		near(t, "exact", MaxError(u, x, func(x float64) complex128 { return complex(GaussianHeat(x, s), 0) }), 0, 1e-13)
	}
	near(t, "peak at 1", GaussianHeat(0, 1), 0.2715, 5e-5)
}

// Exercise exr:fpde-heat-compute: the largest error on an interval of the
// length L is at the ends, where the copy next door is as large as u.
func TestHeatInterval(t *testing.T) {
	for _, c := range []struct {
		length, err float64
		n           int
	}{{8, 6.68e-3, 128}, {16, 9.9e-8, 256}, {24, 3.0e-16, 512}} {
		x := Points(c.n, c.length)
		u := Heat(Sample(gauss, x), c.length, 1)
		e := MaxError(u, x, func(x float64) complex128 { return complex(GaussianHeat(x, 1), 0) })
		t.Logf("L = %g: error %.3e, copy %.3e, end %.3e", c.length, e, GaussianHeat(c.length/2, 1), cmplx.Abs(u[0]))
		if c.length < 20 {
			near(t, "error is the copy", e/GaussianHeat(c.length/2, 1), 1, 1e-3)
			near(t, "error", e/c.err, 1, 5e-3)
		} else if e > 1e-14 {
			t.Errorf("error %g for L = %g", e, c.length)
		}
	}
}

// Section 12.3: d'Alembert's formula for f = exp(-pi x^2) and g with the
// primitive exp(-pi x^2), and the constant energy.
func TestWave(t *testing.T) {
	const n, length = 512, 32.0
	x := Points(n, length)
	f := Sample(gauss, x)
	g := Sample(func(x float64) complex128 { return complex(-2*pi*x, 0) * gauss(x) }, x)
	for _, s := range []float64{0, 0.5, 1, 2.5} {
		u := Wave(f, g, length, s)
		near(t, "d'Alembert", MaxError(u, x, func(x float64) complex128 {
			return (gauss(x+s)+gauss(x-s))/2 + (gauss(x+s)-gauss(x-s))/2
		}), 0, 1e-12)
	}
	// The other velocity g = exp(-pi x^2): behind the front the value is half the integral of g.
	u := Wave(make([]complex128, n), f, length, 5)
	near(t, "middle", real(u[n/2]), 0.5, 1e-12)
	// The multiplier sin(2 pi t |xi|)/(2 pi |xi|) is the transform of 1/2 on [-t, t].
	for _, xi := range []float64{0.3, 1.7} {
		near(t, "S_t", simpson(func(y float64) float64 { return math.Cos(2*pi*y*xi) / 2 }, -1.5, 1.5, 4000), math.Sin(2*pi*1.5*xi)/(2*pi*xi), 1e-11)
	}
	// Kirchhoff: the mean of exp(-2 pi i y.xi) over the sphere of the radius t, times t, is S_t.
	near(t, "sphere", 1.5*simpson(func(c float64) float64 { return math.Cos(2*pi*1.5*0.7*c) / 2 }, -1, 1, 4000), math.Sin(2*pi*1.5*0.7)/(2*pi*0.7), 1e-11)
}

// Section 12.4: the kernel, its transform, the Moebius map, and the exercise
// with the indicator of [-1, 1].
func TestHalfPlane(t *testing.T) {
	near(t, "P_0.1(0)", HalfPlaneKernel(0, 0.1), 3.1831, 5e-5)
	near(t, "P_0.5(0)", HalfPlaneKernel(0, 0.5), 0.6366, 5e-5)
	near(t, "P_1(0)", HalfPlaneKernel(0, 1), 0.3183, 5e-5)
	x, y := 0.3, 0.8
	inv := 2 * simpson(func(s float64) float64 { return math.Exp(-2*pi*y*s) * math.Cos(2*pi*x*s) }, 0, 12, 40000)
	near(t, "transform", inv, HalfPlaneKernel(x, y), 1e-10)
	conj := 2 * simpson(func(s float64) float64 { return math.Exp(-2*pi*y*s) * math.Sin(2*pi*x*s) }, 0, 12, 40000)
	near(t, "conjugate", conj, x/(pi*(x*x+y*y)), 1e-10)
	m := func(z complex128) complex128 { return (z - 1i) / (z + 1i) }
	for _, s := range []float64{-2, 0.1, 5} {
		p, q := m(complex(x, y)), m(complex(s, 0))
		disc := (1 - real(p*cmplx.Conj(p))) / math.Pow(cmplx.Abs(q-p), 2)
		near(t, "disc kernel", disc/(2*pi)*2/(1+s*s), HalfPlaneKernel(x-s, y), 1e-14)
	}
	near(t, "u(0, 1) for the indicator", simpson(func(s float64) float64 { return HalfPlaneKernel(s, 1) }, -1, 1, 1000), 0.5, 1e-12)
	// The example 1/(1 + x^2) and its value at (0, 1).
	near(t, "semigroup", simpson(func(s float64) float64 { return HalfPlaneKernel(s, 1) / (1 + s*s) }, -400, 400, 400000), 0.5, 1e-6)
}

// Section 12.5: u - u” = f for the indicator f of [-1, 1], the kernel of the
// integral equation, and the heat kernels added up over time.
func TestElliptic(t *testing.T) {
	u := func(x float64) float64 {
		if x = math.Abs(x); x <= 1 {
			return 1 - math.Exp(-1)*math.Cosh(x)
		}
		return math.Sinh(1) * math.Exp(-x)
	}
	for _, x := range []float64{0, 0.6, 1, 2.2} {
		got := simpson(func(y float64) float64 { return math.Exp(-math.Abs(x-y)) / 2 }, -1, math.Min(x, 1), 2000)
		if x < 1 {
			got += simpson(func(y float64) float64 { return math.Exp(-math.Abs(x-y)) / 2 }, x, 1, 2000)
		}
		near(t, "u", got, u(x), 1e-11)
	}
	near(t, "u(0)", u(0), 0.6321, 5e-5)
	near(t, "u(1)", u(1), 0.4323, 5e-5)
	near(t, "time integral", simpson(func(s float64) float64 { // t = e^s
		return HeatKernel(3, 1.3, math.Exp(s)) * math.Exp(s)
	}, -10, 60, 200000), 1/(4*pi*1.3), 1e-10)
	near(t, "time integral with e^-t", simpson(func(s float64) float64 {
		return HeatKernel(3, 1.3, math.Exp(s)) * math.Exp(s-math.Exp(s))
	}, -10, 6, 200000), math.Exp(-1.3)/(4*pi*1.3), 1e-10)
	a, xi := math.Sqrt(3), 0.4
	near(t, "integral equation", 1/(1+2/(1+4*pi*pi*xi*xi)), 1-(2*a/(3+4*pi*pi*xi*xi))/a, 1e-14)
}

// Section 12.6: alg:fpde-schrodinger against the packet, the L^2 norm to 12
// digits, the heights and the widths of |u|^2.
func TestSchrodinger(t *testing.T) {
	const n, length, k = 1024, 64.0, 1.0
	x := Points(n, length)
	f := Sample(func(x float64) complex128 { return Packet(x, 0, k) }, x)
	near(t, "norm", Norm(f, length), math.Pow(2, -0.25), 1e-13)
	for _, s := range []float64{0.1, 0.25, -0.2} {
		u := Schrodinger(f, length, s)
		near(t, "packet", MaxError(u, x, func(x float64) complex128 { return Packet(x, s, k) }), 0, 1e-12)
		near(t, "norm constant", Norm(u, length)/Norm(f, length), 1, 1e-12)
	}
	for _, c := range []struct{ t, center, height, width float64 }{{0, 0, 1, 1}, {0.1, 1.2566, 0.6227, 1.6060}, {0.25, 3.1416, 0.3033, 3.2969}} {
		w := math.Sqrt(1 + 16*pi*pi*c.t*c.t)
		near(t, "center", 4*pi*c.t, c.center, 5e-5)
		near(t, "height", math.Pow(cmplx.Abs(Packet(4*pi*c.t, c.t, k)), 2), c.height, 5e-5)
		near(t, "width", w, c.width, 5e-5)
		near(t, "height by width", c.height*c.width, 1, 1e-3)
	}
	// The dispersive bound for f = exp(-pi x^2), with ||f||_1 = 1.
	if h := cmplx.Abs(Packet(0, 1, 0)); h > 1/math.Sqrt(4*pi) {
		t.Errorf("dispersive bound fails: %g", h)
	}
}
