package mellin

import (
	"math"
	"math/cmplx"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.14g, want %.14g", name, got, want)
	}
}

func TestDivisors(t *testing.T) {
	near(t, "D(0.1)", Divisors(0.1), 29.04731312293595, 1e-11)
	near(t, "D(0.01)", Divisors(0.01), 518.4885156445064, 1e-9)
	near(t, "three terms at 0.1", Poles(0.1, 3), 29.0473131345, 5e-11)
	near(t, "four terms at 0.1", Poles(0.1, 4), Divisors(0.1), 2e-11)
}

func TestBinary(t *testing.T) {
	for _, x := range []float64{16, 40, 100, 1000} {
		v := math.Log2(x)
		p := Binary(x) - v - eulerGamma/math.Ln2 - 0.5
		if math.Abs(p) > 1.6e-6 {
			t.Errorf("the periodic term at %g is %g", x, p)
		}
	}
}

func TestSum(t *testing.T) {
	f := func(x float64) float64 { return math.Exp(-x) }
	root := math.Sqrt(math.Pi)
	for _, c := range []struct{ h, tol float64 }{{1, 2e-4}, {0.5, 2e-8}, {0.25, 1e-13}} {
		got := Sum(f, 0.5, -64, c.h, int(68/c.h)+1)
		t.Logf("h = %g: error %.3g", c.h, real(got)-root)
		near(t, "Gamma(1/2)", real(got), root, c.tol)
	}
}

func TestLine(t *testing.T) {
	// the transform of 1/(1+x) at c + it is pi/sin(pi s)
	const n, h, u0, c = 1024, 0.125, -64, 0.5
	got := Line(func(x float64) float64 { return 1 / (1 + x) }, c, u0, h, n)
	for k := -80; k <= 80; k++ {
		s := complex(c, 2*math.Pi*float64(k)/(n*h))
		want := complex(math.Pi, 0) / cmplx.Sin(complex(math.Pi, 0)*s)
		if cmplx.Abs(got[k+n/2]-want) > 1e-12 {
			t.Errorf("at %v: %v, want %v", s, got[k+n/2], want)
		}
	}
}

func hankelTwice(t *testing.T, f func(float64) float64, n int, lo, hi float64) (one, two []float64, x []float64) {
	t.Helper()
	h := (hi - lo) / float64(n-1)
	x = make([]float64, n)
	v := make([]float64, n)
	for j := range x {
		x[j] = math.Exp(lo + float64(j)*h)
		v[j] = f(x[j])
	}
	one = Hankel(v, math.J0, lo, lo, h)
	return one, Hankel(one, math.J0, lo, lo, h), x
}

func TestHankel(t *testing.T) {
	f := func(x float64) float64 { return math.Exp(-x * x) }
	for _, n := range []int{64, 128, 256, 512} {
		g, back, x := hankelTwice(t, f, n, -11.5, 2.3)
		e1, e2 := 0.0, 0.0
		for j := range x {
			e1 = max(e1, math.Abs(g[j]-math.Exp(-x[j]*x[j]/4)/2))
			e2 = max(e2, math.Abs(back[j]-f(x[j])))
		}
		t.Logf("n = %d: errors %.2g and %.2g", n, e1, e2)
		if n == 512 && (e1 > 1e-9 || e2 > 1e-8) {
			t.Errorf("errors %g and %g with 512 points", e1, e2)
		}
	}
}

func TestEigenfunctions(t *testing.T) {
	for i, f := range []func(float64) float64{
		func(x float64) float64 { return math.Exp(-x * x / 2) },
		func(x float64) float64 { return math.Exp(-x*x/2) * (1 - x*x) },
	} {
		for _, n := range []int{32, 64, 128, 256} {
			g, _, x := hankelTwice(t, f, n, -11.5, 2.3)
			e := 0.0
			for j := range x {
				e = max(e, math.Abs(g[j]-(1-2*float64(i))*f(x[j])))
			}
			t.Logf("phi_%d, n = %d: error %.2g", i, n, e)
			if n == 256 && e > 1e-9 {
				t.Errorf("phi_%d: error %g", i, e)
			}
		}
	}
}

func TestCutoff(t *testing.T) {
	// the integral of sqrt(x) J0(x) over [0, R] with the substitution x = v^2 and Simpson's rule
	for _, c := range []struct{ r, want float64 }{{50, -0.2154}, {51, 0.4355}, {52, 1.1254}, {53, 1.2201}} {
		const n = 20000
		b := math.Sqrt(c.r)
		sum := 0.0
		for j := 0; j <= n; j++ {
			w := 2.0
			if j%2 == 1 {
				w = 4
			}
			if j == 0 || j == n {
				w = 1
			}
			v := b * float64(j) / n
			sum += w * 2 * v * v * math.J0(v*v)
		}
		near(t, "integral", sum*b/n/3, c.want, 6e-5)
	}
}
