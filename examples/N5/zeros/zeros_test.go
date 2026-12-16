package zeros

import (
	"math"
	"math/cmplx"
	"testing"
)

func square(c complex128, h float64) []complex128 {
	return []complex128{
		c + complex(-h, -h), c + complex(h, -h),
		c + complex(h, h), c + complex(-h, h),
	}
}

// z^5 + 3z + 1 has one zero in |z| < 1/2 and five in |z| < 2.
func TestCountQuintic(t *testing.T) {
	f := func(z complex128) complex128 { return z*z*z*z*z + 3*z + 1 }
	for _, c := range []struct {
		h    float64
		want int
	}{{0.4, 1}, {2, 5}, {0.9, 1}} {
		got, err := Count(f, square(0, c.h), 8)
		if err != nil {
			t.Fatal(err)
		}
		if got != c.want {
			t.Fatalf("h=%v: got %d zeros, want %d", c.h, got, c.want)
		}
	}
}

// sin z has the zeros 0, pi, -pi in the square of half side 4, and
// 1/sin z has three poles there.
func TestCountPoles(t *testing.T) {
	got, err := Count(cmplx.Sin, square(0, 4), 4)
	if err != nil || got != 3 {
		t.Fatalf("sin: got %d, %v", got, err)
	}
	inv := func(z complex128) complex128 { return 1 / cmplx.Sin(z) }
	got, err = Count(inv, square(0, 4), 4)
	if err != nil || got != -3 {
		t.Fatalf("1/sin: got %d, %v", got, err)
	}
}

// A zero on the curve is reported.
func TestZeroOnPath(t *testing.T) {
	f := func(z complex128) complex128 { return z - 1 }
	if _, err := Count(f, square(0, 1), 4); err != ErrZeroOnPath {
		t.Fatalf("want ErrZeroOnPath, got %v", err)
	}
}

// z^3 - 1 inside |z| = 1.5: s_0 = 3, s_1 = s_2 = 0, s_3 = 3, and the
// polynomial is z^3 - 1 again.
func TestPowerSumsCubic(t *testing.T) {
	f := func(z complex128) complex128 { return z*z*z - 1 }
	df := func(z complex128) complex128 { return 3 * z * z }
	s, err := PowerSums(f, df, 0, 1.5, 64, 3)
	if err != nil {
		t.Fatal(err)
	}
	want := []complex128{3, 0, 0, 3}
	for p := range want {
		if d := cmplx.Abs(s[p] - want[p]); d > 1e-9 {
			t.Fatalf("s_%d = %v, want %v", p, s[p], want[p])
		}
	}
	a, _ := Polynomial(s, 3)
	wantA := []complex128{-1, 0, 0, 1}
	for k := range wantA {
		if d := cmplx.Abs(a[k] - wantA[k]); d > 1e-9 {
			t.Fatalf("a_%d = %v, want %v", k, a[k], wantA[k])
		}
	}
}

// sin z inside |z| = 4: zeros 0, pi, -pi, so the polynomial is z^3 - pi^2 z.
func TestPowerSumsSine(t *testing.T) {
	s, err := PowerSums(cmplx.Sin, cmplx.Cos, 0, 4, 128, 3)
	if err != nil {
		t.Fatal(err)
	}
	if d := cmplx.Abs(s[0] - 3); d > 1e-9 {
		t.Fatalf("s_0 = %v", s[0])
	}
	if d := cmplx.Abs(s[2] - complex(2*math.Pi*math.Pi, 0)); d > 1e-8 {
		t.Fatalf("s_2 = %v", s[2])
	}
	a, _ := Polynomial(s, 3)
	want := []complex128{0, complex(-math.Pi*math.Pi, 0), 0, 1}
	for k := range want {
		if d := cmplx.Abs(a[k] - want[k]); d > 1e-8 {
			t.Fatalf("a_%d = %v, want %v", k, a[k], want[k])
		}
	}
}
