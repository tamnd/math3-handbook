package bochner

import (
	"math"
	"math/rand/v2"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %.12g, want %.12g (tolerance %g)", name, got, want, tol)
	}
}

const h = 0.02

func TestSphere(t *testing.T) {
	a2 := Spheroid(1).Table(h, 1e-5)
	lam, _ := First(Spheroid(1), h)
	near(t, "first eigenvalue", lam, 2, 1e-8)
	// The eigenvalues for the frequency m are l(l+1) with l = m, m+1, ...
	for m := range 3 {
		for j := 1; j <= 3; j++ {
			l := float64(m + j - 1)
			near(t, "eigenvalue", Eigenvalue(a2, h, m, j), l*(l+1), 1e-5)
		}
	}
}

// TestTen checks the bound of Lichnerowicz for ten metrics with K >= k > 0.
func TestTen(t *testing.T) {
	type metric struct {
		p Profile
		k float64
	}
	var ten []metric
	for _, c := range []float64{0.5, 0.8, 0.95, 1.25, 2} {
		ten = append(ten, metric{Spheroid(c), min(c*c, 1/(c*c))})
	}
	for _, e := range []float64{-0.03, -0.01, 0.01, 0.04, 0.1} {
		ten = append(ten, metric{Wave(e), min((1-9*e)/(1-e), (1+27*e)/(1+3*e))})
	}
	for i, x := range ten {
		lam, m := First(x.p, h)
		t.Logf("%d: k = %.6f, 2k = %.6f, lambda = %.6f, frequency %d", i, x.k, 2*x.k, lam, m)
		if x.k <= 0 || lam < 2*x.k {
			t.Errorf("metric %d: lambda = %v, 2k = %v", i, lam, 2*x.k)
		}
	}
}

// TestSpheroids has the numbers of the text and of exr:boch-spheroids.
func TestSpheroids(t *testing.T) {
	for _, x := range []struct {
		c, h, even, odd float64
	}{{0.5, h, 3.7407, 2.5751}, {1, h, 2, 2}, {2, h, 0.7288, 1.5336}, {0.9, h, 2.2589, 2.0856}, {1.1, h, 1.7771, 1.9250},
		{0.2, 0.004, 5.1988, 3.1215}, {0.1, 0.002, 5.5923, 3.2962}, {0.05, 0.002, 5.7249, 3.3602}} {
		h := x.h
		a2 := Spheroid(x.c).Table(h, 1e-5)
		even, odd := Eigenvalue(a2, h, 0, 2), Eigenvalue(a2, h, 1, 1)
		t.Logf("c = %g: frequency 0: %.8f, frequency 1: %.8f", x.c, even, odd)
		near(t, "frequency 0", even, x.even, 5e-5)
		near(t, "frequency 1", odd, x.odd, 5e-5)
		fine := Spheroid(x.c).Table(h/2, 1e-5)
		near(t, "half the step", Eigenvalue(fine, h/2, 0, 2), even, 1e-6)
		near(t, "half the step", Eigenvalue(fine, h/2, 1, 1), odd, 1e-6)
	}
}

func TestHarmonic(t *testing.T) {
	r := rand.New(rand.NewPCG(12, 8))
	for _, n := range []int{32, 64} {
		T := NewTorus(n, Bump)
		dx := T.Const(1, 0)
		w, steps := T.Harmonic(dx, 1e-10)
		worst := 0.0
		for _, s := range T.Delta(w) {
			worst = max(worst, math.Abs(s))
		}
		near(t, "closed", T.Curl(w), 0, 1e-8)
		near(t, "coclosed", worst, 0, 1e-8)
		sq := T.Inner(w, w)
		t.Logf("n = %d: %d steps, |dx|^2 = %.8f, |h|^2 = %.8f", n, steps, T.Inner(dx, dx), sq)
		near(t, "square of the length of dx", T.Inner(dx, dx), 1.06471, 5e-6)
		near(t, "square of the length", sq, map[int]float64{32: 1.00117, 64: 1.00030}[n], 5e-6)
		for range 20 {
			f := make([]float64, n*n)
			for i := range f {
				f[i] = r.Float64() / float64(n)
			}
			df := T.D(f)
			v := T.Plus(w, 1, df)
			if T.Inner(v, v) <= sq {
				t.Error("a form of the class is shorter")
			}
			near(t, "Pythagoras", T.Inner(v, v), sq+T.Inner(df, df), 1e-9)
			near(t, "same harmonic form", T.Inner(w, df), 0, 1e-10)
		}
	}
}
