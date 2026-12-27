package rhp

import (
	"math"
	"math/cmplx"
	"testing"

	"github.com/tamnd/math3-handbook/examples/N24/cauchy"
)

func near(t *testing.T, name string, got, want complex128, tol float64) {
	t.Helper()
	if !(cmplx.Abs(got-want) <= tol) {
		t.Errorf("%s = %.10f, want %.10f", name, got, want)
	}
}

func onCircle(G Func) func(float64) complex128 {
	return func(s float64) complex128 { return G(cmplx.Exp(complex(0, s))) }
}

// Section 8.2: the index.
func TestWinding(t *testing.T) {
	for _, c := range []struct {
		name string
		G    Func
		want int
	}{
		{"t", func(t complex128) complex128 { return t }, 1},
		{"1/t^2", func(t complex128) complex128 { return 1 / (t * t) }, -2},
		{"(2t-1)/(t+3)", func(t complex128) complex128 { return (2*t - 1) / (t + 3) }, 1},
		{"(t-2)(2t-1)/t^3", func(t complex128) complex128 { return (t - 2) * (2*t - 1) / (t * t * t) }, -2},
		{"t^2 exp(t+1/t)", func(t complex128) complex128 { return t * t * cmplx.Exp(t+1/t) }, 2},
		{"2 + cos", func(t complex128) complex128 { return complex(2+real(t), 0) }, 0},
	} {
		if got := Winding(onCircle(c.G), 64); got != c.want {
			t.Errorf("index of %s = %d, want %d", c.name, got, c.want)
		}
	}
	// Too few steps give a wrong integer.
	g := func(s float64) complex128 { return cmplx.Exp(complex(0, 5*s)) }
	for _, n := range []int{4, 6, 8, 10, 11, 12, 16} {
		t.Logf("t^5 with %2d steps: %d", n, Winding(g, n))
	}
	if Winding(g, 8) != -3 || Winding(g, 11) != 5 {
		t.Error("the example with too few steps has changed")
	}
	// An ellipse around 1/2: t - 1/2 has the index 1, and t - 3 has the index 0.
	e := cauchy.Ellipse(2, 1)
	for _, c := range []struct {
		p    complex128
		want int
	}{{0.5, 1}, {3, 0}} {
		if got := Winding(func(s float64) complex128 { return e.G(s) - c.p }, 64); got != c.want {
			t.Errorf("index of t - %v on the ellipse = %d", c.p, got)
		}
	}
}

func jumpTest(t *testing.T, name string, x Canonical, G Func, tol float64) {
	t.Helper()
	for _, s := range []float64{0.3, 1.7, 4} {
		p := cmplx.Exp(complex(0, s))
		near(t, name, x.Inside(p), G(p)*x.Outside(p), tol)
	}
}

// Section 8.3: canonical solutions.
func TestCanonical(t *testing.T) {
	G := func(t complex128) complex128 { return (2*t - 1) / (t + 3) }
	x := NewCanonical(G, 128)
	jumpTest(t, "rational", x, G, 1e-12)
	near(t, "inside", x.Inside(0.5i), 2/(0.5i+3), 1e-12)
	near(t, "outside", x.Outside(2i), 1/(2i-0.5), 1e-12)

	G = func(t complex128) complex128 { return t * t * cmplx.Exp(t+1/t) }
	x = NewCanonical(G, 64)
	jumpTest(t, "exponential", x, G, 1e-12)
	near(t, "inside", x.Inside(0.5i), cmplx.Exp(0.5i), 1e-12)
	near(t, "outside", x.Outside(2i), cmplx.Exp(0.5i)/-4, 1e-12)
	t.Logf("X(i/2) = %.6f, X(2i) = %.6f", x.Inside(0.5i), x.Outside(2i))
}

// Exercise with the fast Fourier transform: G = t/(5/4 - cos s).
func TestFFT(t *testing.T) {
	G := func(t complex128) complex128 { return t / complex(1.25-real(t), 0) }
	for _, n := range []int{8, 16, 32, 64} {
		x := NewCanonical(G, n)
		e, f := 0.0, 0.0
		for j := 0; j < 1000; j++ {
			p := Point(j, 1000)
			e = math.Max(e, cmplx.Abs(x.Inside(p)-1/(1-p/2)))
			f = math.Max(f, cmplx.Abs(x.Outside(p)-(1-1/(2*p))/p))
		}
		t.Logf("n = %2d: index %d, errors %.1e and %.1e", n, x.Kappa, e, f)
	}
	// Zeros of 1/G near the circle: the coefficients of the logarithm fall slowly.
	H := func(t complex128) complex128 { return t / complex(1.01-real(t), 0) }
	r := 1.01 - math.Sqrt(1.01*1.01-1)
	for _, n := range []int{16, 32, 64, 128, 256} {
		x := NewCanonical(H, n)
		e := 0.0
		for j := 0; j < 1000; j++ {
			p := Point(j, 1000)
			e = math.Max(e, cmplx.Abs(x.Inside(p)/(complex(2*r, 0)/(1-complex(r, 0)*p))-1))
		}
		t.Logf("1.01: n = %3d: relative error %.1e", n, e)
	}
}

// Section 8.4: conditions and solutions.
func TestNonhomogeneous(t *testing.T) {
	x := NewCanonical(func(t complex128) complex128 { return 1 / (t * t) }, 64)
	good := func(t complex128) complex128 { return 2*t + 5/(t*t) }
	bad := func(t complex128) complex128 { return 2*t + 1/t }
	near(t, "moment", x.Moments(good, 1)[0], 0, 1e-12)
	near(t, "moment", x.Moments(bad, 1)[0], 2i*math.Pi, 1e-12)
	d := x.Density(good)
	near(t, "inside", x.Inside(0.5)*Plus(d, 0.5), 1, 1e-12)
	near(t, "outside", x.Outside(2)*Minus(d, 2), -5, 1e-12)

	x = NewCanonical(func(t complex128) complex128 { return (2*t - 1) / (t + 3) }, 128)
	d = x.Density(func(t complex128) complex128 { return 1 / t })
	near(t, "inside", x.Inside(0.5i)*Plus(d, 0.5i), 1/(3+0.5i), 1e-12)
	near(t, "outside", x.Outside(2i)*Minus(d, 2i), -3/(2i*(4i-1)), 1e-12)

	// Conditions for G = t^(-3).
	x = NewCanonical(func(t complex128) complex128 { return 1 / (t * t * t) }, 64)
	m := x.Moments(func(t complex128) complex128 { return 4/t - 7/(t*t) + 1/(t*t*t) }, 2)
	near(t, "m = 0", m[0], 8i*math.Pi, 1e-12)
	near(t, "m = 1", m[1], -14i*math.Pi, 1e-12)
}

// residual returns the largest error of a phi + b S phi = f. It computes S with
// the rule of Chapter 6, from the values of phi only.
func residual(phi []complex128, a, b, f Func) float64 {
	n, e := len(phi), 0.0
	for i := range phi {
		t := Point(i, n)
		var s complex128
		for j := range phi {
			if (i+j)%2 != 0 {
				u := Point(j, n)
				s += phi[j] * u / (u - t) * complex(4/float64(n), 0)
			}
		}
		e = math.Max(e, cmplx.Abs(a(t)*phi[i]+b(t)*s-f(t)))
	}
	return e
}

// Section 8.5: the dominant equation.
func TestDominant(t *testing.T) {
	a := func(t complex128) complex128 { return 1 + t }
	b := func(t complex128) complex128 { return 1 - t }
	f := func(t complex128) complex128 { return t + 1/t }
	phi, kappa := Dominant(a, b, f, []complex128{0}, 64)
	if kappa != 1 {
		t.Errorf("index %d", kappa)
	}
	for j, v := range phi {
		p := Point(j, 64)
		near(t, "solution", v, (p+1/(p*p))/2, 1e-12)
	}
	if e := residual(phi, a, b, f); e > 1e-12 {
		t.Errorf("residual %.1e", e)
	}
	// Two free constants, and coefficients that are not rational.
	a = func(t complex128) complex128 { return cmplx.Exp(t) + t*t }
	b = func(t complex128) complex128 { return cmplx.Exp(t) - t*t }
	f = func(t complex128) complex128 { return complex(1/(1.5+real(t)), 0) }
	for _, p := range [][]complex128{{0, 0}, {1, -2}} {
		phi, kappa = Dominant(a, b, f, p, 128)
		e := residual(phi, a, b, f)
		t.Logf("index %d, residual %.1e", kappa, e)
		if kappa != 2 || e > 1e-9 {
			t.Errorf("index %d, residual %.1e", kappa, e)
		}
	}
}

// Section 8.6: the power and the airfoil equation.
func TestArc(t *testing.T) {
	for _, g := range []complex128{0.25, 0.5, -0.5, 0.3 + 0.2i} {
		G := cmplx.Exp(2i * math.Pi * g)
		near(t, "jump", Power(0.3+1e-12i, g), G*Power(0.3-1e-12i, g), 1e-9)
	}
	z := complex(0.4, 1.1)
	near(t, "root", (z+1)*Power(z, 0.5), cmplx.Sqrt(z-1)*cmplx.Sqrt(z+1), 1e-12)
	for _, x := range []float64{-0.5, 0, 0.5, 2} {
		t.Logf("x = %4.1f: %.4f %.4f %.4f", x, cmplx.Abs(Power(complex(x, 1e-13), 0.25)),
			cmplx.Abs(Power(complex(x, 1e-13), 0.5)), cmplx.Abs(Power(complex(x, 1e-13), -0.5)))
	}

	unit := func(float64) float64 { return 1 }
	for _, x := range []float64{-0.9, -0.5, 0.1, 0.5, 0.9} {
		l, r := Airfoil(unit, true, false, x, 64), Airfoil(unit, false, true, x, 64)
		n := Airfoil(unit, false, false, x, 64)
		w := math.Sqrt(1 - x*x)
		near(t, "bounded at -1", complex(l, 0), complex((1+x)/w, 0), 1e-12)
		near(t, "bounded at 1", complex(r, 0), complex(-(1-x)/w, 0), 1e-12)
		near(t, "unbounded", complex(n, 0), complex(x/w, 0), 1e-12)
	}
	// The three solutions for exp differ by multiples of 1/sqrt(1 - x^2).
	x0 := 0.31
	for _, c := range [][2]bool{{true, false}, {false, true}, {false, false}} {
		phi := func(x float64) float64 { return Airfoil(math.Exp, c[0], c[1], x, 64) }
		got := finiteHilbert(phi, x0, 400)
		if math.Abs(got-math.Exp(x0)) > 1e-10 {
			t.Errorf("%v: T phi = %.8f, want %.8f", c, got, math.Exp(x0))
		}
		t.Logf("%v: %.5f %.5f %.5f %.5f %.5f", c, phi(-0.9), phi(-0.5), phi(0.1), phi(0.5), phi(0.9))
	}
	// With both ends bounded there is no solution for exp, and one for t exp(t^2).
	phi := func(x float64) float64 { return Airfoil(math.Exp, true, true, x, 64) }
	t.Logf("both ends, exp: %.5f, want %.5f", finiteHilbert(phi, x0, 400), math.Exp(x0))
	odd := func(t float64) float64 { return t * math.Exp(t*t) }
	phi = func(x float64) float64 { return Airfoil(odd, true, true, x, 64) }
	near(t, "both ends", complex(finiteHilbert(phi, x0, 400), 0), complex(odd(x0), 0), 1e-10)
}

// finiteHilbert returns (1/pi) PV int phi(t)/(t - x) dt for a function that is a
// smooth function divided by sqrt(1 - t^2).
func finiteHilbert(phi func(float64) float64, x float64, n int) float64 {
	w := func(t float64) float64 { return phi(t) * math.Sqrt(1-t*t) }
	sum := 0.0
	for j := 0; j < n; j++ {
		t := math.Cos(math.Pi * (float64(j) + 0.5) / float64(n))
		sum += (w(t) - w(x)) / (t - x) / float64(n)
	}
	return sum
}

// Section 8.7: Hilbert's problem.
func TestHilbert(t *testing.T) {
	id := func(t complex128) complex128 { return t }
	c := func(t complex128) complex128 { return complex(1+2*real(t*t), 0) }
	h := NewHilbert(id, c, 64)
	near(t, "F", h.At(0.5), 0.5*(1+2*0.25), 1e-12) // F = z(1 + 2z^2)
	if h.Kappa != 1 {
		t.Errorf("index %d", h.Kappa)
	}
	inv := func(t complex128) complex128 { return 1 / t }
	h = NewHilbert(inv, func(t complex128) complex128 { return complex(real(t), 0) }, 64)
	near(t, "F = 1", h.At(0.3i), 1, 1e-12)
	lam := func(t complex128) complex128 { return (3 + t) * cmplx.Exp(t*t) / t }
	h = NewHilbert(lam, func(t complex128) complex128 { return complex(real(t)*imag(t), 0) }, 128)
	if h.Kappa != -1 {
		t.Errorf("index %d", h.Kappa)
	}
	t.Logf("index %d, K0 = %.4f", h.Kappa, h.K[0])
	for _, s := range []float64{0.2, 2, 5} {
		p := cmplx.Exp(complex(0, s))
		near(t, "boundary value", complex(real(cmplx.Conj(lam(p))*h.At(p)), 0),
			complex(real(p)*imag(p), 0), 1e-10)
	}
}

// Section 8.8: the triangular example.
func TestCount(t *testing.T) {
	for _, eps := range []complex128{0, 0.1, 1} {
		G := Laurent{1: {{1, 0}, {0, 0}}, 0: {{0, 0}, {eps, 0}}, -1: {{0, 0}, {0, 1}}}
		var got []int
		for m := -3; m <= 2; m++ {
			got = append(got, Count(G, 2, m, 8))
		}
		t.Logf("eps = %v: %v", eps, got)
		for m := -3; m <= 2; m++ {
			want := 2 * max(m+1, 0)
			if eps == 0 {
				want = max(m+2, 0) + max(m, 0)
			}
			if got[m+3] != want {
				t.Errorf("eps = %v, m = %d: %d, want %d", eps, m, got[m+3], want)
			}
		}
	}
}

// Section 8.9: the Neumann series.
func TestNeumann(t *testing.T) {
	for _, d := range []float64{0.1, 0.3, 0.6} {
		delta := func(t complex128) [][]complex128 { return [][]complex128{{complex(d*real(t), 0)}} }
		sums := Neumann(delta, 4, 256)
		r := (1 - math.Sqrt(1-d*d)) / d
		var errs []float64
		for _, s := range sums {
			e, p := 0.0, complex(1, 0)
			for k := 0; k < 100; k++ { // 1/(1 + r/z) has the coefficients (-r)^k
				got := s[0][0][(256-k)%256]
				e += math.Pow(cmplx.Abs(got-p), 2)
				p *= complex(-r, 0)
			}
			errs = append(errs, math.Sqrt(e))
		}
		t.Logf("delta = %.1f: r = %.5f, errors %.5f, |Phi-1| bound %.5f", d, r, errs, d/math.Sqrt(1-d*d))
	}
	d := complex(0.4, 0)
	two := func(t complex128) [][]complex128 { return [][]complex128{{0, d * t}, {d / t, 0}} }
	s := Neumann(two, 3, 16)
	near(t, "entry 21", s[1][1][0][15], -d, 1e-14)
	near(t, "entry 11", s[2][0][0][0], 1, 1e-14)
	near(t, "entry 22", s[2][1][1][0], 1, 1e-14)
	near(t, "entry 21, two terms", s[2][1][0][15], -d, 1e-14)
}
