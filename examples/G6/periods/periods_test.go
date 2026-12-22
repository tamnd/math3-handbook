package periods

import (
	"math"
	"math/cmplx"
	"testing"
)

func near(a, b complex128, tol float64) bool { return cmplx.Abs(a-b) < tol }

func one(complex128) complex128 { return 1 }

// square returns a square with centre c and half side r, counterclockwise.
func square(c complex128, r float64) []complex128 {
	return []complex128{c + complex(-r, -r), c + complex(r, -r), c + complex(r, r), c + complex(-r, r)}
}

func TestAGM(t *testing.T) {
	m := AGM(math.Sqrt2, 1)
	if math.Abs(m-1.1981402347355922) > 1e-14 {
		t.Errorf("AGM(sqrt 2, 1) = %.16f", m)
	}
	if v := math.Pi / m; math.Abs(v-2.6220575542921198) > 1e-14 {
		t.Errorf("integral = %.16f", v)
	}
}

// The substitution x = 1 + tan^2(s) turns the integral of dx/sqrt(x^3 - x)
// from 1 to infinity into that of 2 ds/sqrt(1 + cos^2 s) from 0 to pi/2.
func TestQuadrature(t *testing.T) {
	x, w := Gauss(30)
	s := 0.0
	for i := range x {
		c := math.Cos(math.Pi / 4 * (x[i] + 1))
		s += math.Pi / 4 * w[i] * 2 / math.Sqrt(1+c*c)
	}
	if math.Abs(s-math.Pi/AGM(math.Sqrt2, 1)) > 1e-13 {
		t.Errorf("quadrature = %.15f", s)
	}
}

// The loop integral of dz/z round 0 is 2 pi i.
func TestLoopLog(t *testing.T) {
	inv := func(x, _ complex128) complex128 { return 1 / x }
	s, _, err := Loop(inv, one, 1, square(0, 1), 4)
	if err != nil || !near(s, complex(0, 2*math.Pi), 1e-12) {
		t.Errorf("loop integral of dz/z = %v, %v", s, err)
	}
	s, _, _ = Loop(inv, one, 1, square(3, 1), 4)
	if !near(s, 0, 1e-12) {
		t.Errorf("loop that does not go round 0: %v", s)
	}
}

// The residues of a rational differential on P^1 add to 0. The residue at
// infinity is the loop integral of -f(1/w)/w^2 dw round w = 0.
func TestResiduesSphere(t *testing.T) {
	f := func(z, _ complex128) complex128 { return (z*z*z + 2) / ((z*z + 1) * (z - 2)) }
	g := func(w, _ complex128) complex128 { return -f(1/w, 1) / (w * w) }
	res := func(f func(x, y complex128) complex128, a complex128, r float64) complex128 {
		s, _, err := Loop(f, one, 1, square(a, r), 8)
		if err != nil {
			t.Fatal(err)
		}
		return s / complex(0, 2*math.Pi)
	}
	want := []complex128{(complex(2, -1)) / (2i * (1i - 2)), (complex(2, 1)) / (-2i * (-1i - 2)), 2}
	sum := res(g, 0, 0.2)
	if !near(sum, -2, 1e-10) {
		t.Errorf("residue at infinity = %v, want -2", sum)
	}
	for i, a := range []complex128{1i, -1i, 2} {
		r := res(f, a, 0.5)
		if !near(r, want[i], 1e-10) {
			t.Errorf("residue at %v = %v, want %v", a, r, want[i])
		}
		sum += r
	}
	if !near(sum, 0, 1e-10) {
		t.Errorf("sum of the residues = %v", sum)
	}
}

func form(_, y complex128) complex128 { return 1 / y }

// The periods of dx/y on y^2 = x^3 - x: loops round {-1, 0} and {0, 1}.
func TestCubicPeriods(t *testing.T) {
	h := func(x complex128) complex128 { return x*x*x - x }
	w := RealPeriod(1, 0, -1)
	if math.Abs(w-5.2441151085842396) > 1e-13 || math.Abs(ImagPeriod(1, 0, -1)-w) > 1e-13 {
		t.Errorf("periods %v, %v", w, ImagPeriod(1, 0, -1))
	}
	for _, c := range []struct {
		mid  complex128
		want complex128
	}{{-0.5, complex(w, 0)}, {0.5, complex(0, w)}} {
		p := square(c.mid, 0.75)
		y0 := cmplx.Sqrt(h(p[0]))
		s, y, err := Loop(form, h, y0, p, 40)
		if err != nil || !near(y, y0, 1e-10) {
			t.Fatalf("lift not closed: %v, %v, %v", y, y0, err)
		}
		if !near(s, c.want, 1e-10) && !near(s, -c.want, 1e-10) {
			t.Errorf("period round %v = %v, want +-%v", c.mid, s, c.want)
		}
	}
}

// On y^2 = x^5 - 1 the period of dx/y round 1 and zeta has the absolute value
// 4 sin(pi/5) B(1/5, 1/2)/5, and the next one is zeta or -zeta times it.
func TestGenusTwoPeriods(t *testing.T) {
	h := func(x complex128) complex128 { return x*x*x*x*x - 1 }
	z := cmplx.Exp(complex(0, 2*math.Pi/5))
	loop := []complex128{0.7 - 0.35i, 1.3 - 0.35i, 1.3 * z * cmplx.Exp(0.25i), 0.7 * z * cmplx.Exp(0.45i)}
	run := func(c []complex128) complex128 {
		y0 := cmplx.Sqrt(h(c[0]))
		s, y, err := Loop(form, h, y0, c, 80)
		if err != nil || !near(y, y0, 1e-9) {
			t.Fatalf("lift not closed: %v %v %v", y, y0, err)
		}
		return s
	}
	p0 := run(loop)
	beta := math.Gamma(0.2) * math.Gamma(0.5) / math.Gamma(0.7)
	want := 4 * math.Sin(math.Pi/5) * beta / 5
	t.Logf("period %v, |p| = %.10f, B(1/5,1/2) = %.10f", p0, cmplx.Abs(p0), beta)
	if math.Abs(cmplx.Abs(p0)-want) > 1e-9 {
		t.Errorf("|p0| = %.12f, want %.12f", cmplx.Abs(p0), want)
	}
	next := make([]complex128, len(loop))
	for i := range loop {
		next[i] = z * loop[i]
	}
	if q := run(next) / p0; !near(q, z, 1e-9) && !near(q, -z, 1e-9) {
		t.Errorf("ratio of periods %v, want +-%v", q, z)
	}
}

// A loop round one root of h does not lift to a closed loop, and the
// polygon must not run through a root.
func TestLoopErrors(t *testing.T) {
	h := func(x complex128) complex128 { return x*x*x*x*x - 1 }
	c := square(1, 0.4)
	y0 := cmplx.Sqrt(h(c[0]))
	if _, y, err := Loop(form, h, y0, c, 40); err != nil || !near(y, -y0, 1e-9) {
		t.Errorf("one root: end value %v, %v, want %v", y, err, -y0)
	}
	if _, _, err := Loop(form, h, 1, []complex128{0.5, 1, 0.5 + 0.5i}, 4); err == nil {
		t.Error("no error for a polygon through a root")
	}
}
