package cauchy

import (
	"math"
	"math/cmplx"
	"testing"
)

// The coefficients of e^z about 0 are 1/m!.
func TestExp(t *testing.T) {
	a, err := Coefficients(cmplx.Exp, 0, 1, 32, 10)
	if err != nil {
		t.Fatal(err)
	}
	fact := 1.0
	for m := 0; m <= 10; m++ {
		if m > 0 {
			fact *= float64(m)
		}
		if d := cmplx.Abs(a[m] - complex(1/fact, 0)); d > 1e-14 {
			t.Fatalf("a_%d is off by %v", m, d)
		}
	}
}

// For 1/(1 - z) on the circle of radius r the computed a_m is the sum of
// a_{m + jN} r^{jN} over j >= 0, that is 1/(1 - r^N): the aliasing error.
func TestAliasing(t *testing.T) {
	f := func(z complex128) complex128 { return 1 / (1 - z) }
	for _, n := range []int{8, 16, 32} {
		r := 0.5
		a, _ := Coefficients(f, 0, r, n, 3)
		want := 1 / (1 - math.Pow(r, float64(n)))
		for m := 0; m <= 3; m++ {
			if d := cmplx.Abs(a[m] - complex(want, 0)); d > 1e-12 {
				t.Fatalf("n=%d a_%d=%v want %v", n, m, a[m], want)
			}
		}
	}
}

// The error for e^z/(1 + z^2) falls geometrically as N grows, at the rate
// r, since the poles at i and -i lie on the unit circle.
func TestGeometric(t *testing.T) {
	f := func(z complex128) complex128 { return cmplx.Exp(z) / (1 + z*z) }
	exact, _ := Coefficients(f, 0, 0.5, 256, 4)
	prev := math.Inf(1)
	for _, n := range []int{8, 16, 32} {
		a, _ := Coefficients(f, 0, 0.5, n, 4)
		e := cmplx.Abs(a[4] - exact[4])
		if e >= prev/50 {
			t.Fatalf("n=%d error %v did not fall from %v", n, e, prev)
		}
		prev = e
	}
}

// The second derivative of sin at 1 is -sin 1, about 1 + 2i.
func TestDerivative(t *testing.T) {
	d, err := Derivative(cmplx.Sin, complex(1, 2), 1, 40, 2)
	if err != nil {
		t.Fatal(err)
	}
	if e := cmplx.Abs(d + cmplx.Sin(complex(1, 2))); e > 1e-12 {
		t.Fatalf("error %v", e)
	}
	if _, err := Coefficients(cmplx.Sin, 0, 1, 4, 4); err == nil {
		t.Fatal("expected an error for m >= n")
	}
}
