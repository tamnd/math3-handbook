package riesz

import (
	"math"
	"testing"
)

func one(float64) float64 { return 1 }

func ident(x float64) float64 { return x }

// widths returns 2^-k for k = from, ..., to.
func widths(from, to int) []float64 {
	var hs []float64
	for k := from; k <= to; k++ {
		hs = append(hs, math.Ldexp(1, -k))
	}
	return hs
}

// The kinks of the tents lie on the cell edges when h = 2^-k with k <= 16
// and the cells of [0, 3] have width 2^-16, so the Gauss rule is exact up to
// rounding.
const cells = 3 << 16

func TestBoundsLebesguePlusPoint(t *testing.T) {
	// Lambda f = integral of f over [0, 3] + f(2)/2, the functional of the
	// opening figure: mu((1, 2)) = 1 and mu([1, 2]) = 3/2.
	L := Sum([]float64{1, 0.5}, []Functional{Integral(one, 0, 3, cells), Eval(2)})
	hs := widths(2, 12)
	lower, upper := Bounds(L, 1, 2, hs)
	for i, h := range hs {
		if math.Abs(lower[i]-(1-3*h)) > 1e-9 || math.Abs(upper[i]-(1.5+h)) > 1e-9 {
			t.Errorf("h = %g: got %.12f, %.12f, want %.12f, %.12f", h, lower[i], upper[i], 1-3*h, 1.5+h)
		}
		t.Logf("h = 2^-%-2d  lower = %.10f  upper = %.10f", i+2, lower[i], upper[i])
	}
}

func TestBoundsWeightAndPoint(t *testing.T) {
	// Lambda f = integral of x f(x) over [0, 3] + f(1): mu((1, 2)) = 3/2 and
	// mu([1, 2]) = 5/2. The tents are symmetric about 3/2, so the weighted
	// integrals are 3/2 times the plain ones.
	L := Sum([]float64{1, 1}, []Functional{Integral(ident, 0, 3, cells), Eval(1)})
	hs := widths(2, 12)
	lower, upper := Bounds(L, 1, 2, hs)
	for i, h := range hs {
		wantLo, wantUp := 1.5*(1-3*h), 1.5*(1+h)+1
		if math.Abs(lower[i]-wantLo) > 1e-9 || math.Abs(upper[i]-wantUp) > 1e-9 {
			t.Errorf("h = %g: got %.12f, %.12f, want %.12f, %.12f", h, lower[i], upper[i], wantLo, wantUp)
		}
		t.Logf("h = 2^-%-2d  lower = %.10f  upper = %.10f", i+2, lower[i], upper[i])
	}
}

func TestBoundsDirac(t *testing.T) {
	// Lambda f = f(1): the Dirac measure at 1, with mu((1, 2)) = 0 and
	// mu([1, 2]) = 1, for every h.
	lower, upper := Bounds(Eval(1), 1, 2, widths(2, 12))
	for i := range lower {
		if lower[i] != 0 || upper[i] != 1 {
			t.Errorf("index %d: got %g, %g, want 0, 1", i, lower[i], upper[i])
		}
	}
}

func TestTentsMonotone(t *testing.T) {
	// The inner tents increase and the outer tents decrease as h halves.
	for x := -0.5; x <= 3.5; x += 1.0 / 64 {
		for _, h := range widths(2, 10) {
			if InnerTent(1, 2, h/2)(x) < InnerTent(1, 2, h)(x) {
				t.Fatalf("inner tent not increasing at x = %g, h = %g", x, h)
			}
			if OuterTent(1, 2, h/2)(x) > OuterTent(1, 2, h)(x) {
				t.Fatalf("outer tent not decreasing at x = %g, h = %g", x, h)
			}
		}
	}
}

func TestRiemannSums(t *testing.T) {
	sq := func(x float64) float64 { return x * x }
	sn := func(x float64) float64 { return math.Sin(math.Pi * x) }
	for _, n := range []int{4, 8, 16, 64, 256, 1024} {
		nf := float64(n)
		e1 := RiemannSum(sq, n) - 1.0/3
		e2 := 2/math.Pi - RiemannSum(sn, n)
		// For x^2 the error is exactly 1/(2n) + 1/(6n^2), below the bound
		// L/(2n) = 1/n with the Lipschitz constant L = 2.
		if math.Abs(e1-(1/(2*nf)+1/(6*nf*nf))) > 1e-13 || e1 > 1/nf {
			t.Errorf("x^2, n = %d: error %g", n, e1)
		}
		// For sin(pi x) the sum is cot(pi/(2n))/n, and the error is about
		// pi/(6 n^2), much less than the bound pi/(2n).
		want := 2/math.Pi - 1/(nf*math.Tan(math.Pi/(2*nf)))
		if math.Abs(e2-want) > 1e-13 || math.Abs(e2*nf*nf-math.Pi/6) > 0.2/nf {
			t.Errorf("sin, n = %d: error %g", n, e2)
		}
		t.Logf("n = %4d  error x^2 = %.3e  error sin = %.3e", n, e1, e2)
	}
}
