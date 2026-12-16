package series

import (
	"math"
	"math/cmplx"
	"testing"
)

// The computed e^z agrees with cmplx.Exp within the bound, and the bound
// grows like 2^k u < 4|z| u.
func TestExp(t *testing.T) {
	for _, z := range []complex128{0, 1, 1i, -1, complex(0.3, -0.2), complex(2, 3), 10i, 100i,
		complex(-20, 50), complex(30, -40), complex(0, 2*math.Pi), complex(200, 0)} {
		r := Exp(z)
		want := cmplx.Exp(z)
		rel := cmplx.Abs(r.Value-want) / cmplx.Abs(want)
		if rel > r.Bound {
			t.Errorf("z = %v: relative error %.3g exceeds the bound %.3g", z, rel, r.Bound)
		}
		if lim := (600*cmplx.Abs(z) + 200) * Unit; r.Bound > lim {
			t.Errorf("z = %v: bound %.3g is above %.3g", z, r.Bound, lim)
		}
		if cmplx.Abs(z)/math.Ldexp(1, r.Halves) > 0.5 {
			t.Errorf("z = %v: %d halvings are too few", z, r.Halves)
		}
	}
}

// At u = z/2^k with |u| <= 1/2, at most 17 terms are needed.
func TestTerms(t *testing.T) {
	for _, z := range []complex128{0.5, 0.5i, complex(0.3, 0.4), 1000i} {
		if r := Exp(z); r.Terms > 17 || r.Tail > Unit/4 {
			t.Errorf("z = %v: %d terms, tail %.3g", z, r.Terms, r.Tail)
		}
	}
}

// The period 2 pi i: e^(z + 2 pi i) = e^z within the bounds.
func TestPeriod(t *testing.T) {
	z := complex(0.7, -1.1)
	a, b := Exp(z), Exp(z+complex(0, 2*math.Pi))
	if d := cmplx.Abs(a.Value-b.Value) / cmplx.Abs(a.Value); d > a.Bound+b.Bound+8*Unit {
		t.Errorf("e^z and e^(z + 2 pi i) differ by %.3g", d)
	}
}

func coeffs(n int, f func(k int) complex128) []complex128 {
	a := make([]complex128, n+1)
	for k := range a {
		a[k] = f(k)
	}
	return a
}

func TestRadius(t *testing.T) {
	// 1/(1 + z^2): a_2k = (-1)^k and a_odd = 0. Radius 1; no ratio.
	e := Radius(coeffs(200, func(k int) complex128 {
		if k%2 == 1 {
			return 0
		}
		return complex(math.Pow(-1, float64(k/2)), 0)
	}))
	if math.Abs(e.Root-1) > 1e-12 || e.HasRatio {
		t.Errorf("1/(1+z^2): %+v", e)
	}
	// a_n = n: radius 1. The root estimate is 50^(-1/50), the least n^(-1/n)
	// on the second half, and the last ratio is 99/100.
	e = Radius(coeffs(100, func(k int) complex128 { return complex(float64(k), 0) }))
	if math.Abs(e.Root-math.Pow(50, -0.02)) > 1e-12 || math.Abs(e.Ratio-99.0/100) > 1e-12 {
		t.Errorf("a_n = n: %+v", e)
	}
	// a_n = (2i)^n / (n + 1): radius 1/2.
	e = Radius(coeffs(400, func(k int) complex128 {
		return cmplx.Pow(2i, complex(float64(k), 0)) / complex(float64(k+1), 0)
	}))
	if math.Abs(e.Root-0.5) > 0.01 || math.Abs(e.Ratio-0.5) > 0.01 {
		t.Errorf("(2i)^n/(n+1): %+v", e)
	}
	// a_n = 1/n!: radius infinite; both estimates grow with N.
	e = Radius(coeffs(100, func(k int) complex128 {
		lg, _ := math.Lgamma(float64(k + 1))
		return complex(math.Exp(-lg), 0)
	}))
	if e.Root < 15 || math.Abs(e.Ratio-100) > 1e-9 {
		t.Errorf("1/n!: %+v", e)
	}
}
