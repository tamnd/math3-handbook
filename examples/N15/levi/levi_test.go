package levi

import (
	"math"
	"math/cmplx"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v", name, got, want)
	}
}

// The function |z|^2 - |w|^2 + |zw|^2 at the four points of the text.
func TestFourPoints(t *testing.T) {
	v := Poly{
		{1, [4]int{1, 1, 0, 0}},
		{-1, [4]int{0, 0, 1, 1}},
		{1, [4]int{1, 1, 1, 1}},
	}
	// The entries of the matrix: first, last, and the real part of the other.
	for _, c := range []struct{ z, w, first, last, mixed float64 }{
		{0, 0, 1, -1, 0},
		{1, 0, 1, 0, 0},
		{2, 0, 1, 3, 0},
		{1, 1, 2, 0, 1},
	} {
		z, w := complex(c.z, 0), complex(c.w, 0)
		near(t, "first entry", Form(v, z, w, 1, 0), c.first, 1e-12)
		near(t, "last entry", Form(v, z, w, 0, 1), c.last, 1e-12)
		mixed := (Form(v, z, w, 1, 1) - Form(v, z, w, 1, -1)) / 4
		near(t, "mixed entry", mixed, c.mixed, 1e-12)
	}
	// At complex points: the formula of the text for the matrix.
	z, w, s, u := 0.3+0.8i, -0.5+0.2i, 1.1-0.4i, 0.7+0.9i
	want := (1+abs2(w))*abs2(s) + (abs2(z)-1)*abs2(u) +
		2*real(cmplx.Conj(z)*w*s*cmplx.Conj(u))
	near(t, "form", Form(v, z, w, s, u), want, 1e-12)
}

// The mean of v over a small circle exceeds v(0) by about r^2 times the form.
func TestMean(t *testing.T) {
	v := Quartic(-0.5)
	z, w, s, u := 0.3+0.8i, -0.5+0.2i, 1.1-0.4i, 0.7+0.9i
	f := func(x complex128) float64 { return real(v.Eval(z+x*s, w+x*u)) }
	r := 1e-3
	got := (CircleMean(f, 0, r, 64) - f(0)) / (r * r)
	near(t, "second order mean", got, Form(v, z, w, s, u), 1e-4)
}

func TestEllipsoid(t *testing.T) {
	rho := Poly{{1, [4]int{1, 1, 0, 0}}, {1, [4]int{0, 0, 2, 2}}, {-1, [4]int{}}}
	best, at := 0.0, 0.0
	for i := 0; i <= 10000; i++ {
		x := float64(i) / 10000
		z, w := complex(math.Sqrt(1-x*x), 0), complex(math.Sqrt(x), 0)
		s, u := Tangent(rho, z, w)
		got := Form(rho, z, w, s, u)
		if want := 4 * x / (1 - x*x + 4*x*x*x); math.Abs(got-want) > 1e-9 {
			t.Fatalf("at x = %v got %v, want %v", x, got, want)
		}
		if got > best {
			best, at = got, x
		}
	}
	near(t, "maximum", best, 1.614, 5e-4)
	near(t, "place of the maximum", at, 0.545, 5e-4)
}

func TestTangentMin(t *testing.T) {
	for _, c := range []struct{ a, want float64 }{{1, 1}, {0, 0}, {-0.5, -0.5}} {
		least, z, w := TangentMin(c.a, 4000)
		near(t, "least value", least, c.want, 1e-9)
		near(t, "z", z, 1, 1e-9)
		near(t, "w", w, 0, 1e-9)
		// The symmetric point (0, 1) has the same value.
		rho := Quartic(c.a)
		s, u := Tangent(rho, 0, 1)
		near(t, "value at (0, 1)", Form(rho, 0, 1, s, u), c.want, 1e-9)
	}
}

func TestLogMean(t *testing.T) {
	f := func(z complex128) float64 { return math.Log(cmplx.Abs(z - 0.5)) }
	for _, r := range []float64{0.1, 0.3, 0.5, 0.8, 1.2} {
		got := CircleMean(f, 0, r, 4000)
		near(t, "mean", got, math.Max(math.Log(0.5), math.Log(r)), 2e-4)
	}
}

func TestTubeDiscs(t *testing.T) {
	size := func(d float64, zeta complex128) float64 {
		z, w := TubeDisc(d, zeta)
		return real(z)*real(z) + real(w)*real(w)
	}
	low, high := math.Inf(1), 0.0
	for i := 0; i <= 400; i++ {
		for j := 0; j < 400; j++ {
			x := size(float64(i)/400, cmplx.Rect(1, math.Pi*float64(j)/200))
			low, high = math.Min(low, x), math.Max(high, x)
		}
	}
	near(t, "least square", low, 351.0/256, 1e-5)
	near(t, "largest square", high, 2.5, 1e-9)
	near(t, "center of the first disc", size(0, 0), 2.25, 1e-12)
	near(t, "center of the last disc", size(1, 0), 0.25, 1e-12)
}
