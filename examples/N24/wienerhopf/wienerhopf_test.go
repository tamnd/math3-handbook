package wienerhopf

import (
	"math"
	"math/cmplx"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.10f, want %.10f", name, got, want)
	}
}

func one(x float64) float64 { return 1 }

func exponential(lambda float64) Kernel {
	return func(x float64) float64 { return lambda * math.Exp(-math.Abs(x)) }
}

func edge(x float64) float64 { return 4 - 2*math.Exp(-x/2) }

// Sections 9.1 and 9.5: lambda = 3/8 and g = 1.
func TestEdge(t *testing.T) {
	s := Cut(exponential(0.375), one, 30, 1000)
	for _, x := range []float64{0, 1, 2, 4, 8} {
		near(t, "u", s.At(x), edge(x), 1e-3)
	}
}

func mobius(w complex128) complex128 { return (w - 1i) / (w + 1i) }

// Sections 9.2 to 9.5: indices and factors.
func TestFactors(t *testing.T) {
	quotient := func(a, b float64) Symbol { // (w^2 + a^2)/(w^2 + b^2)
		return func(w complex128) complex128 {
			return (w*w + complex(a*a, 0)) / (w*w + complex(b*b, 0))
		}
	}
	for _, c := range []struct {
		name  string
		sigma Symbol
		want  int
	}{
		{"lambda = 3/8", quotient(0.5, 1), 0},
		{"t", mobius, 1},
		{"1/t", func(w complex128) complex128 { return 1 / mobius(w) }, -1},
		{"t^2 (w^2+1/4)/(w^2+1)", func(w complex128) complex128 {
			return mobius(w) * mobius(w) * quotient(0.5, 1)(w)
		}, 2},
		{"(w-2i)/(w+i)", func(w complex128) complex128 { return (w - 2i) / (w + 1i) }, 1},
	} {
		f := Factor(c.sigma, 1024)
		if f.Kappa != c.want {
			t.Errorf("index of %s = %d, want %d", c.name, f.Kappa, c.want)
		}
		for _, w := range []complex128{0, 0.7, -3} {
			got := f.Minus(w) * cmplx.Pow(mobius(w), complex(float64(f.Kappa), 0)) * f.Plus(w)
			if cmplx.Abs(got-c.sigma(w)) > 1e-10 {
				t.Errorf("%s: product of the factors at %v = %v", c.name, w, got)
			}
		}
	}
	f := Factor(quotient(0.5, 1), 1024)
	for _, w := range []complex128{0, 1, 2i, 3 + 1i} {
		if d := f.Plus(w) - (w+0.5i)/(w+1i); cmplx.Abs(d) > 1e-10 {
			t.Errorf("plus factor at %v is wrong by %v", w, d)
		}
	}
	xs := []float64{0, 1, 3}
	for i, y := range f.Gamma(xs, 300) {
		near(t, "gamma", real(y), 0.5*math.Exp(-xs[i]/2), 1e-9)
	}
}

// Section 9.5: the kernel (3/4) exp(-|x|) cos x.
func TestCosine(t *testing.T) {
	k := func(x float64) float64 { return 0.75 * math.Exp(-math.Abs(x)) * math.Cos(x) }
	sigma := func(w complex128) complex128 {
		return (w*w*w*w - 1.5*w*w + 1) / (w*w*w*w + 4)
	}
	b, a := 1/(2*math.Sqrt2), math.Sqrt(7.0/8)
	B := (math.Sqrt2/2 + math.Sqrt2 - 4) / a
	t.Logf("B = %.4f", B)
	u := func(x float64) float64 {
		return 4 - math.Exp(-b*x)*(2*math.Cos(a*x)+B*math.Sin(a*x))
	}
	f := Factor(sigma, 1024)
	if f.Kappa != 0 {
		t.Error("index is not 0")
	}
	s := Cut(k, one, 30, 1000)
	for _, x := range []float64{0, 1, 2, 3, 4, 6} {
		t.Logf("x = %g  u = %.4f", x, u(x))
		near(t, "u", s.At(x), u(x), 4e-3)
		w := complex(x, 0)
		want := (w*w + 1i*w/math.Sqrt2 - 1) / (w*w + 2i*w - 2)
		if cmplx.Abs(f.Plus(w)-want) > 1e-9 {
			t.Errorf("plus factor at %v", w)
		}
	}
}

// Exercise: a Gaussian kernel.
func TestGauss(t *testing.T) {
	sigma := func(w complex128) complex128 { return 1 - 0.5*cmplx.Exp(-w*w/2) }
	k := func(x float64) float64 { return 0.5 * math.Exp(-x*x/2) / math.Sqrt(2*math.Pi) }
	for _, n := range []int{64, 256, 1024} {
		f := Factor(sigma, n)
		t.Logf("n = %4d  kappa = %d  plus(0) = %.8f  plus(i) = %.8f  plus(1) = %.8f", n, f.Kappa, real(f.Plus(0)), real(f.Plus(1i)), f.Plus(1))
	}
	f := Factor(sigma, 1024)
	near(t, "plus(0)", real(f.Plus(0)), math.Sqrt(0.5), 1e-9)
	s := Cut(k, one, 20, 1000)
	near(t, "u(0)", s.At(0), math.Sqrt2, 1e-4)
	xs := []float64{0, 0.5, 1, 2}
	g := f.Gamma(xs, 200)
	for i, x := range xs {
		t.Logf("x = %.1f  u = %.5f  gamma = %.6f", x, s.At(x), real(g[i]))
	}
	near(t, "u(20/2)", s.At(10), 2, 1e-4)
}

// Section 9.8: the cut equations.
func TestCut(t *testing.T) {
	for _, T := range []float64{2, 4, 8} {
		C := -6 / (3 + math.Exp(-T/2))
		u := func(x float64) float64 { return 4 + C*(math.Exp(-x/2)+math.Exp(-(T-x)/2)) }
		s := Cut(exponential(0.375), one, T, 400)
		for _, x := range []float64{0, T / 2, T} {
			near(t, "cut", s.At(x), u(x), 1e-3)
		}
		t.Logf("T = %g  u(0) = %.4f  u(T/2) = %.4f, half-line: 2 and %.4f", T, u(0), u(T/2), edge(T/2))
	}
	g := func(x float64) float64 { return math.Exp(-x) }
	up := func(x float64) float64 { // the symbol t: 2 exp(-x) for x > 0
		if x < 0 {
			return 0
		} else if x == 0 {
			return 1
		}
		return 2 * math.Exp(-x)
	}
	down := func(x float64) float64 { return up(-x) }
	for _, T := range []float64{2, 4, 8} {
		a, b := Cut(up, g, T, 800), Cut(down, g, T, 800)
		t.Logf("T = %g  kappa = 1: u(T) = %.4f  kappa = -1: u(0) = %.4f", T, a.At(T), b.At(0))
		near(t, "kappa = 1", a.At(T)/math.Exp(T), 1, 1e-3)
		near(t, "kappa = -1", b.At(0)/(1+2*T), 1, 1e-3)
	}
}

// Section 9.7: Milne's equation by three methods.
func TestMilne(t *testing.T) {
	near(t, "E1(1)", E(1, 1), 0.21938393439552, 1e-13)
	near(t, "E1(2)", E(1, 2), 0.04890051070806, 1e-13)
	near(t, "E1 at the change", E(1, 1.9999999), E(1, 2.0000001), 1e-7)
	t.Logf("q = %.10f", Hopf())
	near(t, "q", Hopf(), 0.7104460896, 1e-10)
	near(t, "J(0)", J(0), 1/math.Sqrt(3), 1e-7)
	x, v := Atmosphere(20, 400)
	near(t, "q from the equation", v[len(v)-1], Hopf(), 1e-4)
	t.Logf("program: J(0) = %.6f  q = %.6f", v[0], v[len(v)-1])
	for i := range x {
		if i%10 == 0 && i < 110 {
			near(t, "J", x[i]+v[i], J(x[i]), 1e-4)
		}
	}
	for _, x := range []float64{0, 0.1, 0.5, 1, 2, 3, 5} {
		t.Logf("x = %g  J = %.4f  J - x = %.4f", x, J(x), J(x)-x)
	}
	t.Logf("H(0.25), H(0.5), H(1) = %.4f %.4f %.4f", H(0.25), H(0.5), H(1))
	t.Logf("surface temperature %.4f", math.Pow(0.75*J(0), 0.25))
	x, w := Bounded(func(x float64) float64 { return math.Exp(-x) }, 20, 400)
	near(t, "source: J(0)", w[0], H(1), 1e-3)
	near(t, "source: limit", w[len(w)-1], math.Sqrt(3)*H(1), 2e-3)
	t.Logf("source: %.5f %.5f, exact %.5f %.5f", w[0], w[len(w)-1], H(1), math.Sqrt(3)*H(1))
}
