package cauchy

import (
	"math"
	"math/cmplx"
	"testing"
)

func near(t *testing.T, name string, got, want complex128, tol float64) {
	t.Helper()
	if !(cmplx.Abs(got-want) <= tol) {
		t.Errorf("%s = %.8f, want %.8f", name, got, want)
	}
}

// Section 6.1: the integral of 1/(tau - z) over the segment from -1 to 1.
func TestOpening(t *testing.T) {
	phi := func(z complex128) complex128 { return cmplx.Log((z-1)/(z+1)) / (2i * math.Pi) }
	for _, e := range []float64{0.1, 0.01, 0.001} {
		up, down := phi(complex(0.5, e)), phi(complex(0.5, -e))
		t.Logf("eps = %g: %.5f  %.5f  difference %.5f  mean %.5f", e, up, down, up-down, (up+down)/2)
	}
	mean := complex(0, math.Log(3)/(2*math.Pi))
	near(t, "from above", phi(0.5+1e-9i), 0.5+mean, 1e-8)
	near(t, "from below", phi(0.5-1e-9i), -0.5+mean, 1e-8)
	t.Logf("mean of the limits %.5f, integral %.5f", mean, -math.Log(3))
	for _, e := range []float64{0.1, 0.01} {
		equal := math.Log(e/1.5) + math.Log(0.5/e)
		other := math.Log(e/1.5) + math.Log(0.5/(2*e))
		t.Logf("cut %g: %.5f and %.5f", e, equal, other)
	}
}

// joukowski returns the Cauchy integral of Re tau over the ellipse with the
// half axes 2 and 1.
func joukowski(z complex128, inside bool) complex128 {
	if inside {
		return 2 * z / 3
	}
	r := cmplx.Sqrt(z-cmplx.Sqrt(3)) * cmplx.Sqrt(z+cmplx.Sqrt(3))
	return -2 * (z - r) / 3
}

func re(t complex128) complex128 { return complex(real(t), 0) }

// Section 6.4: the ellipse at three distances.
func TestDistances(t *testing.T) {
	c := Ellipse(2, 1)
	s0 := 1.0
	p := c.G(s0)
	normal := c.D(s0) / complex(cmplx.Abs(c.D(s0)), 0) / 1i
	for _, d := range []float64{0.1, 0.01, 0.001} {
		in, out := p-complex(d, 0)*normal, p+complex(d, 0)*normal
		a, b := joukowski(in, true), joukowski(out, false)
		t.Logf("d = %g: inside %.5f, outside %.5f, difference %.5f", d, a, b, a-b)
		for _, n := range []int{64, 256, 1024} {
			t.Logf("   n = %4d: plain %.1e %.1e, near %.1e %.1e", n,
				cmplx.Abs(Integral(c, re, in, n)-a), cmplx.Abs(Integral(c, re, out, n)-b),
				cmplx.Abs(Near(c, re, in, s0, 1, n)-a), cmplx.Abs(Near(c, re, out, s0, 0, n)-b))
		}
		near(t, "inside", Integral(c, re, in, 1<<16), a, 1e-9)
		near(t, "outside", Integral(c, re, out, 1<<16), b, 1e-9)
	}
	t.Logf("t = %.5f, limits %.5f and %.5f, density %.5f", p, joukowski(p, true), joukowski(p, false), real(p))
	near(t, "jump", joukowski(p, true)-joukowski(p, false), re(p), 1e-12)
	for _, n := range []int{8, 16, 32, 64} {
		e := 0.0
		for i, v := range S(c, re, n) {
			q := c.G(2 * math.Pi * float64(i) / float64(n))
			e = math.Max(e, cmplx.Abs(v-joukowski(q, true)-joukowski(q, false)))
		}
		t.Logf("S on the ellipse, n = %2d: error %.1e", n, e)
		if n == 64 && e > 1e-13 {
			t.Errorf("S on the ellipse: error %.2e", e)
		}
	}
}

// S 1 = 1, S^2 = I, the pairing, and the action on powers.
func TestOperator(t *testing.T) {
	const n = 256
	h := 2 * math.Pi / n
	one := func(complex128) complex128 { return 1 }
	for name, c := range map[string]Curve{"circle": Ellipse(1, 1), "ellipse": Ellipse(2, 1), "kite": Kite()} {
		phi := func(p complex128) complex128 { return cmplx.Exp(complex(math.Sin(real(p)), imag(p)*0.3)) }
		psi := func(p complex128) complex128 { return complex(imag(p)*imag(p), real(p)) }
		index := map[complex128]int{}
		for i := 0; i < n; i++ {
			index[c.G(float64(i)*h)] = i
		}
		a, b := S(c, phi, n), S(c, psi, n)
		twice := S(c, func(p complex128) complex128 { return a[index[p]] }, n)
		ones := S(c, one, n)
		left, right := 0i, 0i
		for i := 0; i < n; i++ {
			s := float64(i) * h
			near(t, name+": S1", ones[i], 1, 1e-10)
			near(t, name+": S^2", twice[i], phi(c.G(s)), 1e-9)
			left += a[i] * psi(c.G(s)) * c.D(s)
			right += phi(c.G(s)) * b[i] * c.D(s)
		}
		near(t, name+": pairing", left*complex(h, 0), -right*complex(h, 0), 1e-9)
	}
	for k := -3; k <= 3; k++ {
		sign := complex(1, 0)
		if k < 0 {
			sign = -1
		}
		for i, v := range S(Ellipse(1, 1), func(p complex128) complex128 { return cmplx.Pow(p, complex(float64(k), 0)) }, 16) {
			near(t, "S of a power", v, sign*cmplx.Rect(1, float64(k)*2*math.Pi*float64(i)/16), 1e-12)
		}
	}
}

// Section 6.3: cuts that are not symmetric.
func TestCut(t *testing.T) {
	c := Ellipse(2, 1)
	one := func(complex128) complex128 { return 1 }
	for _, e := range []float64{0.1, 0.01, 0.001} {
		a, b := Cut(c, one, 1, e, e, 4000), Cut(c, one, 1, e, 2*e, 4000)
		t.Logf("cut %g: equal %.5f, unequal %.5f", e, a, b)
	}
	near(t, "equal", Cut(c, one, 1, 1e-6, 1e-6, 4000), complex(0, math.Pi), 1e-5)
	near(t, "unequal", Cut(c, one, 1, 1e-6, 2e-6, 4000), complex(-math.Ln2, math.Pi), 1e-5)
}

// Section 6.5: both sides of the formula of Poincare and Bertrand on a curve,
// for a density that is not a product.
func TestPoincareBertrand(t *testing.T) {
	const n = 256
	h := 2 * math.Pi / n
	for name, c := range map[string]Curve{"circle": Ellipse(1, 1), "ellipse": Ellipse(2, 1)} {
		phi := func(u, v complex128) complex128 { return 1/(u+2*v+7) + complex(real(u)*imag(v), 0) }
		p := make([]complex128, n)
		inner := map[complex128]complex128{}
		for i := range p {
			p[i] = c.G(float64(i) * h)
		}
		for i := range p {
			inner[p[i]] = 1i * math.Pi * S(c, func(v complex128) complex128 { return phi(p[i], v) }, n)[i]
		}
		left := 1i * math.Pi * S(c, func(u complex128) complex128 { return inner[u] }, n)[0]
		// the second order: for tau1 != t the inner integral is a difference of two values of S
		right := 0i
		for j := 1; j < n; j += 2 {
			v := S(c, func(u complex128) complex128 { return phi(u, p[j]) }, n)
			right += 1i * math.Pi * (v[0] - v[j]) / (p[j] - p[0]) * c.D(float64(j)*h) * complex(2*h, 0)
		}
		extra := complex(-math.Pi*math.Pi, 0) * phi(p[0], p[0])
		t.Logf("%s: first order %.6f, second order %.6f, difference %.6f, -pi^2 phi(t,t) %.6f", name, left, right, left-right, extra)
		near(t, name, left-right, extra, 1e-9)
	}
}

// Section 6.8: the density (1 - t^2)^(1/2), and the factors at an end.
func TestArcs(t *testing.T) {
	root := func(z complex128) complex128 { return cmplx.Sqrt(z-1) * cmplx.Sqrt(z+1) }
	one := func(float64) complex128 { return 1 }
	for _, z := range []complex128{0.5 + 0.1i, 0.5 - 0.1i, 2, -2, -0.3 + 1i} {
		v := Segment(one, z, 4000)
		near(t, "root density", v, 0.5i*(z-root(z)), 1e-10)
		t.Logf("z = %.1f: %.5f", z, v)
	}
	for _, g := range []float64{0.25, 0.5, 0.75} {
		l, r, m := PowerFactors(g)
		t.Logf("gamma = %.2f: left %.4f, right %.4f, S %.4f", g, l, r, m)
		x := 1e-5
		s := complex(math.Pow(x, -g), 0)
		near(t, "left", Power(g, complex(x, 0.01*x), 4000)/s, l, 0.06)
		near(t, "right", Power(g, complex(x, -0.01*x), 4000)/s, r, 0.06)
		for _, z := range []complex128{-1e-5, 1e-5i, -1e-5i} { // off the arc, with 0 < arg z < 2 pi
			arg := math.Mod(cmplx.Phase(z)+2*math.Pi, 2*math.Pi)
			near(t, "off", Power(g, z, 400)/(s*cmplx.Exp(complex(0, -g*arg))), l, 0.06)
		}
	}
}
