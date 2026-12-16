package contour

import (
	"math"
	"math/cmplx"
	"testing"
)

const twoPiI = complex(0, 2*math.Pi)

// The powers (z - c)^n over C(c, r) give 2 pi i for n = -1 and 0 otherwise.
// The rule with n points is exact for these powers when |n + 1| < points.
func TestCirclePowers(t *testing.T) {
	c := complex(0.5, -1)
	for n := -3; n <= 3; n++ {
		f := func(z complex128) complex128 { return cmplx.Pow(z-c, complex(float64(n), 0)) }
		got := Circle(f, c, 2, 16)
		want := complex128(0)
		if n == -1 {
			want = twoPiI
		}
		if cmplx.Abs(got-want) > 1e-12 {
			t.Errorf("n = %d: got %v, want %v", n, got, want)
		}
	}
}

// For f(z) = 1/(z - 2) on the unit circle the exact integral is 0 and the
// rule with n points gives -2 pi i / (2^n - 1).
func TestGeometricError(t *testing.T) {
	f := func(z complex128) complex128 { return 1 / (z - 2) }
	for _, n := range []int{4, 10, 20, 40} {
		got := Circle(f, 0, 1, n)
		want := -twoPiI / complex(math.Pow(2, float64(n))-1, 0)
		if cmplx.Abs(got-want) > 1e-14 {
			t.Errorf("n = %d: got %v, want %v", n, got, want)
		}
	}
	if e := cmplx.Abs(Circle(f, 0, 1, 20)); math.Abs(e-5.992e-6) > 1e-9 {
		t.Errorf("error with 20 points is %v", e)
	}
}

// Taylor coefficients from a circle: (1/2 pi i) int e^z / z^{k+1} dz = 1/k!.
func TestCoefficients(t *testing.T) {
	fact := 1.0
	for k := 0; k <= 6; k++ {
		if k > 0 {
			fact *= float64(k)
		}
		f := func(z complex128) complex128 { return cmplx.Exp(z) / cmplx.Pow(z, complex(float64(k+1), 0)) }
		got := Circle(f, 0, 1, 32) / twoPiI
		if cmplx.Abs(got-complex(1/fact, 0)) > 1e-14 {
			t.Errorf("k = %d: got %v, want %v", k, got, 1/fact)
		}
	}
}

// Over the boundary of the unit square, z^2 integrates to 0 and conj(z) to 2i,
// which is 2i times the area. On each side conj(z) dz is linear in t, so one
// trapezoid per side is exact for it.
func TestPolygon(t *testing.T) {
	sq := []complex128{0, 1, 1 + 1i, 1i, 0}
	if got := Polygon(func(z complex128) complex128 { return z * z }, sq, 1000); cmplx.Abs(got) > 1e-6 {
		t.Errorf("z^2: got %v", got)
	}
	if got := Polygon(cmplx.Conj, sq, 1); cmplx.Abs(got-2i) > 1e-14 {
		t.Errorf("conj: got %v", got)
	}
	inv := func(z complex128) complex128 { return 1 / (z - complex(0.5, 0.5)) }
	if got := Polygon(inv, sq, 4000); cmplx.Abs(got-twoPiI) > 1e-6 {
		t.Errorf("1/(z - a): got %v", got)
	}
}

func TestIndex(t *testing.T) {
	sq := []complex128{1 + 1i, -1 + 1i, -1 - 1i, 1 - 1i}
	cases := []struct {
		v    []complex128
		a    complex128
		want int
	}{
		{sq, 0, 1},
		{sq, 3, 0},
		{[]complex128{1 - 1i, -1 - 1i, -1 + 1i, 1 + 1i}, 0, -1},
		{append(append([]complex128{}, sq...), sq...), 0.2i, 2},
	}
	for _, c := range cases {
		got, err := Index(c.v, c.a)
		if err != nil || got != c.want {
			t.Errorf("Index(%v, %v) = %d, %v; want %d", c.v, c.a, got, err, c.want)
		}
	}
	if _, err := Index(sq, 1); err != ErrOnCurve {
		t.Errorf("point on the polygon: err = %v", err)
	}
}

// A polygon with 400 corners on the limacon r = 1 + 2 cos t turns twice about
// a point of its inner loop and once about a point between the loops.
func TestLimacon(t *testing.T) {
	v := make([]complex128, 400)
	for k := range v {
		s := 2 * math.Pi * float64(k) / 400
		v[k] = cmplx.Rect(1+2*math.Cos(s), s)
	}
	for _, c := range []struct {
		a    complex128
		want int
	}{{0.5, 2}, {2, 1}, {-1, 0}} {
		got, err := Index(v, c.a)
		if err != nil || got != c.want {
			t.Errorf("a = %v: got %d, %v; want %d", c.a, got, err, c.want)
		}
	}
}

// The curve e^{2it} + 0.8 e^{it} of the index figure, as a polygon with 400
// corners, has the indices 2, 1 and 0 about the points 0, 1.2 and 3.
func TestTwoTurns(t *testing.T) {
	v := make([]complex128, 400)
	for k := range v {
		s := 2 * math.Pi * float64(k) / 400
		v[k] = cmplx.Exp(complex(0, 2*s)) + 0.8*cmplx.Exp(complex(0, s))
	}
	for _, c := range []struct {
		a    complex128
		want int
	}{{0, 2}, {1.2, 1}, {3, 0}} {
		got, err := Index(v, c.a)
		if err != nil || got != c.want {
			t.Errorf("a = %v: got %d, %v; want %d", c.a, got, err, c.want)
		}
	}
}
