package singular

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

var points = []float64{-0.9, -0.5, 0, 0.3, 0.8}

// bessel returns I_n(1).
func bessel(n int) float64 {
	term := 1.0
	for k := 1; k <= n; k++ {
		term /= 2 * float64(k)
	}
	sum := 0.0
	for k := 0; k < 30; k++ {
		sum += term
		term /= 4 * float64(k+1) * float64(k+1+n)
	}
	return sum
}

// Section 7.1: the flat plate with alpha = U = 1. The equation is T gamma = -2.
func TestPlate(t *testing.T) {
	kutta := func(x float64) float64 { return 2 * (1 - x) }
	other := func(x float64) float64 { return -2 * x }
	for _, x := range points {
		near(t, "first solution", PV(kutta, x, 60), -2, 1e-10)
		near(t, "second solution", PV(other, x, 60), -2, 1e-10)
	}
	d := Airfoil(func(x float64) float64 { return -2 }, 4)
	near(t, "circulation", d.Integral(), 2*math.Pi, 1e-12)
	for _, x := range points {
		near(t, "density", d.At(x), 2*math.Sqrt((1-x)/(1+x)), 1e-12)
	}
	t.Logf("strengths at -0.9, 0, 0.9: %.4f %.4f %.4f", d.At(-0.9), d.At(0), d.At(0.9))
}

// Section 7.5: the images of the Chebyshev polynomials.
func TestChebyshev(t *testing.T) {
	for n := 0; n <= 6; n++ {
		for _, x := range points {
			p := func(s float64) float64 { return First(n, s) }
			q := func(s float64) float64 { return (1 - s*s) * Second(n, s) }
			root := func(s float64) float64 { return math.Sqrt(1-s*s) * Second(n, s) }
			near(t, "T of T_n", PV(p, x, 80), Second(n-1, x), 1e-9)
			near(t, "T of U_n", PV(q, x, 80), -First(n+1, x), 1e-9)
			want := math.Ln2
			if n > 0 {
				want = First(n, x) / float64(n)
			}
			near(t, "log", LogIntegral(p, x, 80), want, 1e-9)
			near(t, "finite part", FinitePart(root, x, 1e-3, 120), -float64(n+1)*Second(n, x), 2e-5)
		}
	}
	for _, x := range []float64{1.05, 1.5, 3} {
		near(t, "log outside", LogIntegral(one, x, 200), math.Ln2-math.Log(x+math.Sqrt(x*x-1)), 1e-9)
	}
	for _, x := range points[:3] {
		t.Logf("x = %4.1f: finite part for U_2: %.6f, formula %.6f", x,
			FinitePart(func(s float64) float64 { return math.Sqrt(1-s*s) * Second(2, s) }, x, 1e-3, 120), -3*Second(2, x))
	}
}

// Section 7.5: the wing with the slope -beta x, and the right side e^x.
func TestAirfoil(t *testing.T) {
	alpha, beta := 0.1, 0.2
	d := Airfoil(func(x float64) float64 { return -2 * (alpha + beta*x) }, 5)
	for _, x := range points {
		near(t, "cambered wing", d.At(x), 2*(alpha*math.Sqrt((1-x)/(1+x))+beta*math.Sqrt(1-x*x)), 1e-12)
	}
	near(t, "lift", d.Integral(), 2*math.Pi*(alpha+beta/2), 1e-12)

	want := -math.Pi * (bessel(0) + bessel(1))
	t.Logf("exact integral %.10f", want)
	x := 0.5
	v := func(s float64) float64 { return (1 + s) * math.Exp(s) }
	exact := -math.Sqrt((1-x)/(1+x)) * PV(v, x, 80)
	t.Logf("value at 0.5 by the formula %.10f", exact)
	for _, n := range []int{2, 4, 6, 8, 10} {
		d := Airfoil(math.Exp, n)
		t.Logf("n = %2d: error of the integral %.1e, of the value %.1e, integral %.10f", n,
			math.Abs(d.Integral()-want), math.Abs(d.At(x)-exact), d.Integral())
	}
	d = Airfoil(math.Exp, 16)
	near(t, "integral for e^x", d.Integral(), want, 1e-12)
	for _, x := range points {
		near(t, "T phi", PV(d.Top, x, 80), math.Exp(x), 1e-10)
		near(t, "formula", d.At(x), -math.Sqrt((1-x)/(1+x))*PV(v, x, 80), 1e-9)
	}
	// f = x is orthogonal to 1/sqrt(1-t^2): bounded at both ends.
	d = Airfoil(func(x float64) float64 { return x }, 4)
	for _, x := range points {
		near(t, "bounded twice", d.At(x), -math.Sqrt(1-x*x), 1e-12)
	}
}

// Section 7.6: Symm's equation.
func TestSymm(t *testing.T) {
	d := Symm(one, 1, 4)
	near(t, "f = 1", d.At(0), 1/math.Ln2, 1e-12)
	d = Symm(math.Exp, 1, 14)
	for _, x := range points {
		near(t, "potential", LogIntegral(d.Top, x, 80), math.Exp(x), 1e-10)
	}
	for _, l := range []float64{1, 2, 3.9, 3.99, 4.01, 4.1, 8} {
		d := Symm(one, l/2, 4)
		t.Logf("length %5.2f: integral of phi %.4f", l, d.Integral())
	}
	// length 4 and f = x: phi = t/sqrt(4-t^2), that is u/sqrt(1-u^2) for t = 2u.
	near(t, "length 4", 2*LogIntegral(func(u float64) float64 { return u }, 0.35, 80), 0.7, 1e-10)
	near(t, "length 4 and f = 1", 2*LogIntegral(one, 0.35, 80)-math.Ln2*2, 0, 1e-10)
}

// Section 7.7: cracks.
func TestCrack(t *testing.T) {
	c := Crack(func(x float64) float64 { return -1 }, 4)
	for _, x := range points {
		near(t, "opening", Opening(c, x), math.Sqrt(1-x*x), 1e-12)
	}
	c = Crack(func(x float64) float64 { return -math.Exp(x) }, 14)
	phi := func(x float64) float64 { return Opening(c, x) }
	for _, x := range points {
		near(t, "equation", FinitePart(phi, x, 1e-3, 120), -math.Exp(x), 2e-5)
	}
	t.Logf("pressure e^x: opening at -0.5, 0, 0.5: %.4f %.4f %.4f", phi(-0.5), phi(0), phi(0.5))
	for _, n := range []int{1, 2, 4, 6} {
		c := Crack(func(x float64) float64 { return -math.Exp(x) }, n)
		t.Logf("n = %d: opening at 0.5 %.6f", n, Opening(c, 0.5))
	}
	// ahead of the crack
	for _, x := range []float64{1.01, 1.1, 1.5, 2} {
		stress := integrate(func(v float64) float64 {
			s := math.Sin(v)
			return s * s / math.Pow(math.Cos(v)-x, 2)
		}, 0, math.Pi, 400) / math.Pi
		near(t, "stress", stress, x/math.Sqrt(x*x-1)-1, 1e-8)
		t.Logf("x = %.2f: stress %.4f, first term %.4f", x, stress, 1/math.Sqrt(2*(x-1)))
	}
}

// Exercise: two intervals (-b, -a) and (a, b).
func TestPieces(t *testing.T) {
	near(t, "one piece", Pieces([]Piece{{0, 1}}, one, 8)[0].At(0), 1/math.Ln2, 1e-12)
	for _, ab := range [][2]float64{{1, 2}, {0.5, 1}, {1, 2.2}, {1, 3}} {
		a, b := ab[0], ab[1]
		p := []Piece{{-(a + b) / 2, (b - a) / 2}, {(a + b) / 2, (b - a) / 2}}
		for _, n := range []int{4, 8, 16} {
			d := Pieces(p, one, n)
			q := d[0].Integral() + d[1].Integral()
			c := math.Exp(-math.Pi / q)
			t.Logf("a = %.1f, b = %.1f, n = %2d: total %.8f, capacity %.10f, formula %.10f", a, b, n, q, c, math.Sqrt(b*b-a*a)/2)
			if n == 16 {
				near(t, "capacity", c, math.Sqrt(b*b-a*a)/2, 1e-9)
			}
		}
	}
	// near the exceptional size b^2 - a^2 = 4 with a = 1
	for _, s := range []float64{0.9, 0.99, 1.01, 1.1} {
		a, b := s, s*math.Sqrt(5)
		p := []Piece{{-(a + b) / 2, (b - a) / 2}, {(a + b) / 2, (b - a) / 2}}
		d := Pieces(p, one, 16)
		t.Logf("scale %.2f: total %.4f", s, d[0].Integral()+d[1].Integral())
	}
	// an odd right side at the exceptional size
	a, b := 1.0, math.Sqrt(5)
	p := []Piece{{-(a + b) / 2, (b - a) / 2}, {(a + b) / 2, (b - a) / 2}}
	for _, s := range []float64{1, 1.0001} {
		q := []Piece{{s * p[0].C, s * p[0].H}, {s * p[1].C, s * p[1].H}}
		d := Pieces(q, func(x float64) float64 { return x }, 16)
		t.Logf("f = x at scale %.4f: integrals %.8f %.8f", s, d[0].Integral(), d[1].Integral())
	}
}

// Sections 7.2 to 7.4: equations on the unit circle.
func TestCircle(t *testing.T) {
	same := func(name string, p, q Laurent) {
		t.Helper()
		for k, c := range p.Add(-1, q) {
			if cmplx.Abs(c) > 1e-14 {
				t.Errorf("%s: the coefficient of t^%d differs by %v", name, k, c)
			}
		}
	}
	c := func(x complex128) Laurent { return Laurent{0: x} }
	same("2 phi + S phi", Apply(c(2), c(1), Laurent{2: 1.0 / 3, -1: 1}), Laurent{2: 1, -1: 1})
	same("phi + 2 S phi", Apply(c(1), c(2), Laurent{1: 1.0 / 3}), Laurent{1: 1})
	a, b := Laurent{0: 1, 1: 1}, Laurent{0: 1, 1: -1}
	same("null space", Apply(a, b, Laurent{0: 1, -1: -1}), Laurent{})
	same("null space of the transposed equation", Transposed(a, b.Mul(c(-1)), Laurent{-1: 1}), Laurent{})
	// B A phi = phi + phi_{-1}(1 - 1/t)
	phi := Laurent{-3: 2, -1: 5, 0: 1i, 2: 7}
	aphi := Apply(a, b, phi)
	e := Laurent{-1: 0.25}
	same("B A", Apply(a.Mul(e), b.Mul(e).Mul(c(-1)), aphi), phi.Add(5, Laurent{0: 1, -1: -1}))
	// f = t^2 + 1/t, with phi_{-1} = 0
	same("a solution", Apply(a, b, Laurent{2: 0.5, -2: 0.5}), Laurent{2: 1, -1: 1})
	// sin 2s: H phi = i(S phi - mean)
	minus := Laurent{2: -0.5, -2: -0.5}
	same("Hilbert kernel", minus.S().Mul(c(1i)), Laurent{2: -0.5i, -2: 0.5i})
}

// Exercise: the plate with a flap. The slope is -delta for x > c, and the mean
// of both values at x = c. For n + 1 = 3m the point c is a node.
func TestFlap(t *testing.T) {
	c := 0.5
	f := func(x float64) float64 {
		switch {
		case math.Abs(x-c) < 1e-12:
			return -1
		case x > c:
			return -2
		}
		return 0
	}
	theta := math.Acos(c)
	want := 2 * (theta + math.Sin(theta))
	t.Logf("exact lift for delta = 1: %.6f", want)
	for _, n := range []int{8, 16, 32, 64, 128, 256} {
		d := Airfoil(f, n)
		t.Logf("n = %3d: lift %.6f, error %.1e", n, d.Integral(), d.Integral()-want)
	}
	near(t, "flap", Airfoil(f, 2000).Integral(), want, 1e-2)
}

// Exercise: phi + lambda T phi = 1 with a power of (1-t)/(1+t).
func TestPower(t *testing.T) {
	for _, mu := range []float64{0.25, -0.25, 0.4} {
		x := 0.3
		rho := func(s float64) float64 { return math.Pow((1-s)/(1+s), mu) }
		// t = tanh(q) for the powers at the ends
		pv := 0.0
		u := math.Atanh(x)
		pv = integrate(func(s float64) float64 {
			h := func(q float64) float64 {
				w := math.Tanh(q)
				return rho(w) * (1 - w*w) / (w - x)
			}
			if s < 1e-9 {
				return 0
			}
			return h(u+s) + h(u-s)
		}, 0, 1, 40)
		for k := 1; k < 40; k++ {
			pv += integrate(func(s float64) float64 {
				h := func(q float64) float64 {
					w := math.Tanh(q)
					c := math.Cosh(q)
					return math.Exp(-2*mu*q) / (c * c) / (w - x)
				}
				return h(u+s) + h(u-s)
			}, float64(k), float64(k+1), 20)
		}
		pv /= math.Pi
		want := rho(x)/math.Tan(math.Pi*mu) - 1/math.Sin(math.Pi*mu)
		t.Logf("mu = %.2f: T of the power %.8f, formula %.8f", mu, pv, want)
		near(t, "power", pv, want, 1e-8)
	}
}
