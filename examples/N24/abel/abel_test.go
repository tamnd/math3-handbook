package abel

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.10f, want %.10f", name, got, want)
	}
}

const g = 9.81

// The table of Section 4.1: a straight line, a parabola and a cycloid.
func TestDescent(t *testing.T) {
	line := func(y float64) float64 { return math.Sqrt2 }
	parabola := func(y float64) float64 { return math.Sqrt(1 + 2/y) } // y = x^2/8
	cycloid := func(y float64) float64 { return math.Sqrt(2 / y) }
	for _, h := range []float64{0.25, 0.5, 1, 2} {
		a, b, c := DescentTime(line, h, g, 2000), DescentTime(parabola, h, g, 2000), DescentTime(cycloid, h, g, 2000)
		near(t, "line", a, 2*math.Sqrt(h/g), 1e-6)
		near(t, "cycloid", c, math.Pi/math.Sqrt(g), 1e-9)
		if b <= c {
			t.Errorf("h = %g: the parabola is not slower", h)
		}
		t.Logf("h = %.2f: line %.4f, parabola %.4f, cycloid %.4f", h, a, b, c)
	}
	for h, want := range map[float64]float64{0.25: 1.0337, 0.5: 1.0631, 1: 1.1186, 2: 1.2197} {
		near(t, "parabola", DescentTime(parabola, h, g, 2000), want, 5e-5)
	}
	t.Logf("fall from 2 m: %.4f s, speed %.4f m/s", math.Sqrt(4/g), math.Sqrt(4*g))
}

func gamma(x float64) float64 { return math.Gamma(x) }

// Abel's equation with f = t^c, and the order of the error of Invert.
func TestPowers(t *testing.T) {
	for _, x := range []struct{ a, c float64 }{{0.5, 0.5}, {0.5, 1}, {0.25, 1}, {0.75, 0.6}, {0.5, 2}} {
		k := gamma(x.c+1) / (gamma(1-x.a) * gamma(x.c+x.a))
		u := func(s float64) float64 { return k * math.Pow(s, x.c+x.a-1) }
		last := 0.0
		for _, n := range []int{50, 100, 200, 400} {
			h := 1 / float64(n)
			f := make([]float64, n)
			for i := range f {
				f[i] = math.Pow(float64(i+1)*h, x.c)
			}
			v := Invert(One, x.a, f, h)
			e := 0.0
			for j := n / 2; j < n; j++ {
				e = math.Max(e, math.Abs(v[j]-u((float64(j)+0.5)*h)))
			}
			if last != 0 && e > last+1e-12 {
				t.Errorf("a = %g, c = %g, n = %d: error %.2e after %.2e", x.a, x.c, n, e, last)
			}
			last = e
			t.Logf("a = %g, c = %g, n = %3d: largest error on (1/2, 1) %.2e", x.a, x.c, n, e)
		}
		if last > 1e-3 {
			t.Errorf("a = %g, c = %g: error %.2e", x.a, x.c, last)
		}
	}
}

func TestForward(t *testing.T) {
	f := Forward(func(s float64) float64 { return 2 / math.Pi * math.Sqrt(s) }, 0.5, 1, 400)
	near(t, "f(1)", f[400], 1, 1e-3)
	near(t, "f(1/2)", f[200], 0.5, 1e-3)
}

// The equation of Section 4.4 with the kernel 1 + t - s and f = sqrt t.
func TestGeneralKernel(t *testing.T) {
	k := func(t, s float64) float64 { return 1 + t - s }
	for _, n := range []int{10, 20, 40, 80, 160} {
		h := 1 / float64(n)
		f := make([]float64, n)
		for i := range f {
			f[i] = math.Sqrt(float64(i+1) * h)
		}
		u := Invert(k, 0.5, f, h)
		e := 0.0
		for j := range u {
			e = math.Max(e, math.Abs(u[j]-math.Exp(-(float64(j)+0.5)*h/2)/2))
		}
		t.Logf("n = %3d: largest error %.2e, first value %.6f, last value %.6f", n, e, u[0], u[n-1])
		if e > 0.13/float64(n) {
			t.Errorf("n = %d: error %.2e", n, e)
		}
	}
	near(t, "u(1)", math.Exp(-0.5)/2, 0.303265, 5e-7)
	t.Logf("exact u(1) = %.6f", math.Exp(-0.5)/2)
}

func TestSingularValues(t *testing.T) {
	one := SingularValues(1, 80)
	for n := 1; n <= 20; n++ {
		near(t, "s_n(V)", one[n-1], 1/((float64(n)-0.5)*math.Pi), 1e-9)
	}
	half, coarse := SingularValues(0.5, 120), SingularValues(0.5, 80)
	for _, n := range []int{1, 2, 3, 4, 8, 16, 32} {
		near(t, "s_n(J^(1/2))", half[n-1], coarse[n-1], 1e-6)
		x := float64(n)
		t.Logf("n = %2d: J^(1/2) %.5f (coarse %.5f), times sqrt n %.5f; J %.5f, times n %.5f",
			n, half[n-1], coarse[n-1], half[n-1]*math.Sqrt(x), one[n-1], one[n-1]*x)
	}
	for i, want := range []float64{0.82696, 0.45912, 0.35726, 0.30141} {
		near(t, "table", half[i], want, 6e-6)
	}
	t.Logf("pi^(-1/2) = %.5f", 1/math.Sqrt(math.Pi))
	for n := 1; n <= 40; n++ { // the two bounds of the theorem for b = 1/2
		x := float64(n)
		if s := half[n-1] * math.Sqrt(x); s < gamma(1.5)*math.Pow(2, -2.5)/math.Pi || s > math.Pow(2, 1.5)/gamma(1.5) {
			t.Errorf("n = %d: %.5f", n, s)
		}
		if n%2 == 1 && one[n-1] > half[(n-1)/2]*half[(n-1)/2]+1e-12 {
			t.Errorf("product rule fails for n = %d", n)
		}
	}
	t.Logf("bounds for b = 1/2: %.5f and %.5f", gamma(1.5)*math.Pow(2, -2.5)/math.Pi, math.Pow(2, 1.5)/gamma(1.5))
}

func profile(r float64) float64 { // the plasma column of Section 4.6
	w := 1 - r*r
	return w * w * (1 + 4*r*r)
}

func views(p float64) float64 { // its line integrals
	w := 1 - p*p
	return 16.0/3*math.Pow(w, 2.5) - 128.0/35*math.Pow(w, 3.5)
}

// The radial functions 1 - r^2 and the plasma column, with and without noise.
func TestRadial(t *testing.T) {
	in := func(f func(float64) float64) func(x, y float64) float64 {
		return func(x, y float64) float64 { return f(math.Hypot(x, y)) }
	}
	for _, p := range []float64{0, 0.25, 0.5, 0.75} {
		near(t, "1 - r^2", Line(in(func(r float64) float64 { return 1 - r*r }), 1, p, 1, 4000),
			4.0/3*math.Pow(1-p*p, 1.5), 1e-6)
		near(t, "column", Line(in(profile), 2, p, 1, 4000), views(p), 1e-6)
		t.Logf("p = %.2f: disc %.5f, 1 - r^2 %.5f, gaussian %.5f, column %.5f", p, 2*math.Sqrt(1-p*p),
			4.0/3*math.Pow(1-p*p, 1.5), math.Exp(-math.Pi*p*p), views(p))
	}
	for _, n := range []int{10, 20, 40, 80, 160, 320} {
		F, G := make([]float64, n), make([]float64, n)
		r := Noise{State: 1}
		for i := range F {
			F[i] = views(float64(i) / float64(n))
			G[i] = F[i] + 0.01*views(0)*r.Next()
		}
		a, b := Rings(F, 1), Rings(G, 1)
		var ea, eb, ma, mb float64
		for j := range a {
			x := profile((float64(j) + 0.5) / float64(n))
			ea += (a[j] - x) * (a[j] - x) / float64(n)
			eb += (b[j] - x) * (b[j] - x) / float64(n)
			ma = math.Max(ma, math.Abs(a[j]-x))
			mb = math.Max(mb, math.Abs(b[j]-x))
		}
		t.Logf("n = %3d: root mean square error exact %.5f, noisy %.5f; largest %.5f, %.5f", n,
			math.Sqrt(ea), math.Sqrt(eb), ma, mb)
	}
}

// Radon's formula at (0.5, 0) for (1 - r^2)^3.
func TestRadon(t *testing.T) {
	f := func(x, y float64) float64 { return math.Pow(math.Max(0, 1-x*x-y*y), 3) }
	c := 32.0 / 35
	near(t, "line", Line(f, 0.7, 0.3, 1, 2000), c*math.Pow(1-0.09, 3.5), 1e-6)
	for _, q := range []float64{0, 0.25, 0.5, 0.75, 1, 1.25, 1.5} {
		t.Logf("q = %.2f: F = %.5f", q, Tangents(f, 0.5, 0, q, 1, 400, 400))
	}
	for _, d := range []float64{0.1, 0.05, 0.025} {
		n := int(math.Round(1.5 / d))
		mean := make([]float64, n+1)
		for j := range mean {
			mean[j] = Tangents(f, 0.5, 0, float64(j)*d, 1, 400, 400)
		}
		v := Radon(mean, d)
		half := 0.0 // the part from the lines at a distance less than 1/2
		for j := 0; float64(j)*d < 0.5-1e-9; j++ {
			half -= (mean[j+1] - mean[j]) / ((float64(j) + 0.5) * d) / math.Pi
		}
		t.Logf("d = %.3f: f = %.6f, exact %.6f, part from q < 1/2 %.6f", d, v, f(0.5, 0), half)
		near(t, "Radon", v, f(0.5, 0), d*d)
	}
}

// The function z^(-2) on three lines, cut off at the distance L.
func TestPower(t *testing.T) {
	for _, l := range []struct{ phi, p float64 }{{0, 1}, {math.Pi / 6, 0.5}, {math.Pi / 2, 0.25}} {
		for _, L := range []float64{1, 10, 100, 1000} {
			re, im := 0.0, 0.0
			const n = 400000
			// t = p sinh v spreads the points
			V := math.Asinh(L / l.p)
			d := 2 * V / n
			for i := 0; i < n; i++ {
				v := -V + (float64(i)+0.5)*d
				s := l.p * math.Sinh(v)
				z := complex(l.p*math.Cos(l.phi)-s*math.Sin(l.phi), l.p*math.Sin(l.phi)+s*math.Cos(l.phi))
				w := 1 / (z * z)
				re += real(w) * l.p * math.Cosh(v) * d
				im += imag(w) * l.p * math.Cosh(v) * d
			}
			want := 2 * L / (l.p*l.p + L*L)
			near(t, "size", math.Hypot(re, im), want, 1e-6)
			t.Logf("phi = %.4f, p = %.2f, L = %4.0f: %.6f %+.6fi, size %.6f", l.phi, l.p, L, re, im, math.Hypot(re, im))
		}
	}
}

// Cormack's formula for the disc with the radius 0.3 and the center (0.5, 0).
func TestCormack(t *testing.T) {
	const c, rho = 0.5, 0.3
	fl := func(l int) func(float64) float64 {
		return func(r float64) float64 {
			x := (r*r + c*c - rho*rho) / (2 * r * c)
			if x >= 1 {
				return 0
			}
			b := math.Acos(math.Max(-1, x))
			if l == 0 {
				return b / math.Pi
			}
			return math.Sin(float64(l)*b) / (float64(l) * math.Pi)
		}
	}
	for _, l := range []int{0, 1, 2, 3} {
		for _, p := range []float64{0.1, 0.3, 0.5, 0.7} {
			gl := func(phi float64) float64 {
				e := p - c*math.Cos(phi)
				return 2 * math.Sqrt(math.Max(0, rho*rho-e*e))
			}
			a, b := Coefficient(gl, l, 200000), Cormack(fl(l), l, p, 0.9, 200000)
			near(t, "g_l", a, b, 1e-5)
			t.Logf("l = %d, p = %.1f: mean over the angle %.5f, Cormack %.5f", l, p, a, b)
		}
		t.Logf("l = %d: f_l(0.3) = %.5f, f_l(0.5) = %.5f, f_l(0.7) = %.5f", l, fl(l)(0.3), fl(l)(0.5), fl(l)(0.7))
	}
}

// The radial phantom of the exercise: 1 for 0.9 < r < 1, 0.4 for 0.35 < r < 0.9
// and 0.7 for r < 0.35.
func TestPhantom(t *testing.T) {
	jump := []struct{ r, a float64 }{{1, 1}, {0.9, -0.6}, {0.35, 0.3}}
	f := func(r float64) float64 {
		s := 0.0
		for _, j := range jump {
			if r < j.r {
				s += j.a
			}
		}
		return s
	}
	for _, n := range []int{32, 64, 128, 256} {
		F := make([]float64, n)
		for i := range F {
			p := float64(i) / float64(n)
			for _, j := range jump {
				if p < j.r {
					F[i] += 2 * j.a * math.Sqrt(j.r*j.r-p*p)
				}
			}
		}
		v := Rings(F, 1)
		const fine = 64
		e, e1, big := 0.0, 0.0, 0.0
		for j := range v {
			for k := 0; k < fine; k++ {
				d := math.Abs(v[j] - f((float64(j)+(float64(k)+0.5)/fine)/float64(n)))
				e += d * d / float64(n*fine)
				e1 += d / float64(n*fine)
				big = math.Max(big, d)
			}
		}
		t.Logf("n = %3d: root mean square %.4f, mean %.5f, largest %.4f, center %.5f, r = 0.6: %.5f, 0.95: %.5f", n, math.Sqrt(e), e1, big,
			v[0], v[int(0.6*float64(n))], v[int(0.95*float64(n))])
	}
}
