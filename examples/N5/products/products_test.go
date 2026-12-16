package products

import (
	"math"
	"math/cmplx"
	"testing"
)

func TestSineProductZeros(t *testing.T) {
	for k := 1; k <= 5; k++ {
		if v := SineProduct(complex(float64(k), 0), 10); cmplx.Abs(v) > 1e-12 {
			t.Errorf("P_10(%d) = %v, want 0", k, v)
		}
	}
}

func TestSineErrorRate(t *testing.T) {
	// The relative error is close to |z|^2 / N for large N.
	for _, z := range []complex128{0.5, 2.5, complex(0.5, 1)} {
		s := cmplx.Abs(cmplx.Sin(complex(math.Pi, 0) * z))
		want := cmplx.Abs(z * z)
		for _, n := range []int{1000, 4000} {
			got := SineError(z, n) / s * float64(n)
			if math.Abs(got-want) > 0.02*want {
				t.Errorf("z = %v, N = %d: N times the relative error is %v, want about %v", z, n, got, want)
			}
		}
	}
}

func TestSineErrorHalf(t *testing.T) {
	cases := []struct {
		n    int
		want float64
	}{{1, 0.1781}, {10, 0.02409}, {100, 0.002491}, {1000, 0.0002499}}
	for _, c := range cases {
		if got := SineError(0.5, c.n); math.Abs(got-c.want) > 1e-3*c.want {
			t.Errorf("N = %d: error %v, want %v", c.n, got, c.want)
		}
	}
}

func TestJensen(t *testing.T) {
	p := Poly{C: 1, Roots: []complex128{0.5, complex(0, -0.3), 2}}
	mean, right, err := Jensen(p, 1, 64)
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(right-math.Log(2)) > 1e-14 || math.Abs(mean-right) > 1e-13 {
		t.Errorf("mean %v, right side %v, want log 2", mean, right)
	}
	mean8, _, _ := Jensen(p, 1, 8)
	mean16, _, _ := Jensen(p, 1, 16)
	if e := math.Abs(mean8 - right); e < 1e-4 || e > 2e-3 {
		t.Errorf("m = 8: error %v", e)
	}
	if e := math.Abs(mean16 - right); e > 1e-5 {
		t.Errorf("m = 16: error %v", e)
	}
	for _, r := range []float64{0.4, 0.8, 1.5, 3} {
		mean, right, err := Jensen(p, r, 256)
		if err != nil {
			t.Fatal(err)
		}
		if math.Abs(mean-right) > 1e-10 {
			t.Errorf("r = %v: mean %v, right side %v", r, mean, right)
		}
	}
	if _, _, err := Jensen(p, 0.5, 64); err == nil {
		t.Error("want an error for a root on the circle")
	}
}
