package tauber

import (
	"math"
	"math/cmplx"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.12g, want %.12g within %.1e", name, got, want, tol)
	}
}

// The table of the section on the prime number theorem.
func TestCounts(t *testing.T) {
	pi, psi := Counts(1000000)
	for _, c := range []struct {
		n, pi    int
		quot, ps float64
	}{
		{100, 25, 1.1513, 0.940453}, {1000, 168, 1.1605, 0.996681}, {10000, 1229, 1.1320, 1.001340},
		{100000, 9592, 1.1043, 1.000516}, {1000000, 78498, 1.0845, 0.999587},
	} {
		x := float64(c.n)
		if pi[c.n] != c.pi {
			t.Errorf("pi(%d) = %d, want %d", c.n, pi[c.n], c.pi)
		}
		near(t, "pi(x) ln x / x", float64(pi[c.n])*math.Log(x)/x, c.quot, 5.1e-5)
		near(t, "psi(x) / x", psi[c.n]/x, c.ps, 5.1e-7)
	}
	// The sum of psi(x/n) is ln x! for an integer x.
	sum := 0.0
	for n := 1; n <= 1000; n++ {
		sum += psi[1000/n]
	}
	want, _ := math.Lgamma(1001)
	near(t, "sum of psi(1000/n)", sum, want, 1e-8)
	// The bound of the lemma, and the largest value of psi(n)/n.
	largest, at := 0.0, 0
	for n := 1; n < len(psi); n++ {
		if q := psi[n] / float64(n); q > largest {
			largest, at = q, n
		}
	}
	near(t, "largest psi(n)/n", largest, 1.038821, 5.1e-7)
	near(t, "its place", float64(at), 113, 0)
}

func TestMobius(t *testing.T) {
	sum, squarefree := 0, 0
	for _, m := range Mobius(1000000) {
		sum += m
		squarefree += m * m
	}
	near(t, "M(10^6)", float64(sum), 212, 0)
	near(t, "squarefree numbers", float64(squarefree), 607926, 0)
}

func TestKernel(t *testing.T) {
	for v := 0.0; v < 12; v += 0.001 {
		k := Kernel(v)
		if v >= math.Sqrt2 && math.Abs(k) > (math.E+math.Exp(math.Sqrt2))*math.Exp(-v)+1e-12 || k < -1 || k > 2 {
			t.Fatalf("K(%g) = %g", v, k)
		}
	}
	near(t, "K(0)", Kernel(0), 2, 0)
}

// The value at 0 by numerical integration up to V = ln(10^8).
func TestIntegralAtZero(t *testing.T) {
	s, bound := Integral(0, math.Log(1e8))
	near(t, "transform at 0", real(s), 2.4142136, bound+4e-8)
	near(t, "imaginary part", imag(s), 0, 0)
	near(t, "bound", bound, 6.83e-8, 1e-10)
}

func TestTransform(t *testing.T) {
	for _, xi := range []float64{0.1, 0.5, -1, 3.7} {
		s, bound := Integral(xi, 13)
		near(t, "transform", cmplx.Abs(s-Transform(xi)), 0, bound)
	}
	near(t, "abs at 1/2", cmplx.Abs(Transform(0.5)), 0.66096609, 1e-8)
	near(t, "abs at 1", cmplx.Abs(Transform(1)), 0.29022101, 1e-8)
}

func TestMinima(t *testing.T) {
	least := func(f func(float64) float64, points []float64) (x, y float64) {
		y = math.Inf(1)
		for _, p := range points {
			if v := f(p); v < y {
				x, y = p, v
			}
		}
		return x, y
	}
	factor := func(y float64) float64 { return cmplx.Abs(Factor(complex(0, y))) }
	x, v := least(factor, Minima(factor, 1, 200, 0.1))
	near(t, "place of the least factor", x, 182.1806376, 1e-6)
	near(t, "least factor", v, 0.00100695167, 1e-9)
	transform := func(xi float64) float64 { return cmplx.Abs(Transform(xi)) }
	points := Minima(transform, 0.1, 20, 0.05)
	x, v = least(transform, points)
	near(t, "place of the least transform", x, 12.0121995, 1e-6)
	near(t, "least transform", v, 4.995791e-5, 1e-10)
}

// The walk of the exercise on the least value of the transform of K.
func TestAbove(t *testing.T) {
	transform := func(xi float64) float64 { return cmplx.Abs(Transform(xi)) }
	steps, ok := Above(transform, 0, 20, 38, 4.99e-5)
	t.Logf("%d steps", steps)
	if !ok {
		t.Errorf("the walk stops after %d steps", steps)
	}
	if _, ok := Above(transform, 0, 20, 38, 5.01e-5); ok {
		t.Error("the walk does not see the least value")
	}
	points := Minima(transform, 20, 30, 0.05)
	x, v := points[0], transform(points[0])
	for _, p := range points {
		if transform(p) < v {
			x, v = p, transform(p)
		}
	}
	near(t, "place of the least value up to 30", x, 28.994949, 1e-5)
	near(t, "least value up to 30", v, 6.52934e-6, 1e-10)
}
