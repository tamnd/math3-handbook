package torus

import (
	"math"
	"math/cmplx"
	"testing"
)

func example(z, w complex128) complex128 { return 1 / (3 - z - w) }

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.6g, want %.6g", name, got, want)
	}
}

// The errors of Section 1.3 at (1/2, 1/2), where the value is 1/2.
func TestErrors(t *testing.T) {
	for _, c := range []struct {
		n    int
		want float64
	}{{4, 0.1059}, {8, 0.00480}, {16, 1.6e-5}, {32, 2.3e-10}} {
		e := cmplx.Abs(Value(example, 1, 1, c.n, 0.5, 0.5) - 0.5)
		near(t, "error", e, c.want, 0.02*c.want)
	}
}

// The error at the origin follows the coefficient of (zw)^N.
func TestOrigin(t *testing.T) {
	for _, c := range []struct {
		n    int
		want float64
	}{{4, 0.0127}, {8, 2.03e-4}, {16, 1.24e-7}, {32, 1.8e-13}} {
		e := cmplx.Abs(Value(example, 1, 1, c.n, 0, 0) - complex(1.0/3, 0))
		near(t, "origin", e, c.want, 0.02*c.want)
	}
}

// The bound of the exercise, with R = 3/2 and M = 2.
func TestBound(t *testing.T) {
	const q = 2.0 / 3
	for n := 1; n <= 40; n++ {
		qn := math.Pow(q, float64(n))
		bound := 3 * 2 * 2 * qn / ((1 - q) * (1 - q) * (1 - qn))
		for _, z := range []complex128{0, 0.5, -0.6, 0.3 + 0.4i} {
			for _, w := range []complex128{0, 0.5i, 0.65} {
				e := cmplx.Abs(Value(example, 1, 1, n, z, w) - example(z, w))
				if e > bound {
					t.Errorf("N = %d at (%v, %v): error %g above %g", n, z, w, e, bound)
				}
			}
		}
	}
}

// The coefficients are binomial(j+k, j) / 3^(j+k+1).
func TestCoefficients(t *testing.T) {
	for j := 0; j <= 6; j++ {
		for k := 0; k <= 6; k++ {
			want := 1.0 / 3
			for i := 1; i <= k; i++ {
				want *= float64(j+i) / float64(i) / 3
			}
			want /= math.Pow(3, float64(j))
			got := Coefficient(example, 1, 1, 32, j, k)
			near(t, "coefficient", cmplx.Abs(got-complex(want, 0)), 0, 1e-11)
		}
	}
	near(t, "zw", real(Coefficient(example, 1, 1, 32, 1, 1)), 2.0/27, 1e-13)
}

// On a torus the function conj(z) looks like 1/z. The sum is not its value.
func TestNotHolomorphic(t *testing.T) {
	f := func(z, w complex128) complex128 { return cmplx.Conj(z) }
	near(t, "conj", cmplx.Abs(Value(f, 1, 1, 32, 0.5, 0)), 0, 1e-8)
}
