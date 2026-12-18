package transcend

import (
	"math"
	"math/big"
	"testing"
)

// The polynomials of height 1 and degree 2 with a real root: x^2 + bx + c
// with c = -1 (three) or c = 0 (three), and their negatives.
func TestCountHeightOne(t *testing.T) {
	if n := CountWithRealRoots(2, 1); n != 12 {
		t.Errorf("degree 2, height 1: %d polynomials with a real root, want 12", n)
	}
	if n := CountWithRealRoots(2, 2); n != 64 {
		t.Errorf("degree 2, height 2: %d, want 64", n)
	}
	if n := CountWithRealRoots(3, 1); n != 54 { // every real cubic has a root
		t.Errorf("degree 3, height 1: %d, want 54", n)
	}
}

// The real algebraic numbers of degree at most 2 and height at most 1 are
// 0, +-1, (+-1 +- sqrt 5)/2. The larger counts were checked with sympy.
func TestAlgebraicPoints(t *testing.T) {
	phi := (1 + math.Sqrt(5)) / 2
	want := []float64{-phi, -1, -1 / phi, 0, 1 / phi, 1, phi}
	got := AlgebraicPoints(2, 1)
	if len(got) != len(want) {
		t.Fatalf("AlgebraicPoints(2, 1) = %v", got)
	}
	for i := range want {
		if math.Abs(got[i]-want[i]) > 1e-12 {
			t.Errorf("point %d: %v, want %v", i, got[i], want[i])
		}
	}
	for _, c := range []struct{ d, h, n int }{{1, 1, 3}, {2, 2, 31}, {3, 1, 19}, {3, 2, 187}} {
		if n := len(AlgebraicPoints(c.d, c.h)); n != c.n {
			t.Errorf("degree <= %d, height <= %d: %d points, want %d", c.d, c.h, n, c.n)
		}
	}
}

func TestRealRoots(t *testing.T) {
	r := RealRoots(Poly{-2, 0, 0, 1}) // x^3 - 2
	if len(r) != 1 || math.Abs(r[0]-math.Cbrt(2)) > 1e-12 {
		t.Errorf("x^3 - 2: %v", r)
	}
	r = RealRoots(Poly{1, -2, 1}) // (x - 1)^2
	if len(r) != 1 || math.Abs(r[0]-1) > 1e-9 {
		t.Errorf("(x - 1)^2: %v", r)
	}
	if r := RealRoots(Poly{1, 0, 1}); len(r) != 0 {
		t.Errorf("x^2 + 1: %v", r)
	}
}

// The third partial sum 1/10 + 1/100 + 1/10^6 has q = 10^6, and the
// number lies within q^-3 of it but not within q^-4.
func TestLiouville(t *testing.T) {
	p, q := LiouvillePartial(3)
	if p.Int64() != 110001 || q.Int64() != 1000000 {
		t.Errorf("third partial sum %v/%v, want 110001/1000000", p, q)
	}
	if e := LogScaledError(3, 3); e != -6 {
		t.Errorf("log10 q^3|x - p/q| = %v, want -6", e)
	}
	if e := LogScaledError(3, 4); e != 0 {
		t.Errorf("log10 q^4|x - p/q| = %v, want 0", e)
	}
	// Exactly: x - p/q > 10^-24 = q^-4, so q^4 |x - p/q| > 1.
	tail := new(big.Rat).SetFrac(big.NewInt(1), new(big.Int).Exp(big.NewInt(10), big.NewInt(24), nil))
	q4 := new(big.Rat).SetInt(new(big.Int).Exp(q, big.NewInt(4), nil))
	if new(big.Rat).Mul(q4, tail).Cmp(big.NewRat(1, 1)) != 0 {
		t.Error("q^4 10^-24 should be 1")
	}
	// The n-th sum reaches the exponent n + 1: q^(n+1)|x - p/q| is about 1.
	for n := 1; n <= 6; n++ {
		if e := LogScaledError(n, n+1); e != 0 {
			t.Errorf("n = %d: log10 q^(n+1)|x - p/q| = %v", n, e)
		}
	}
	if d := Digits(30); d != "110001000000000000000001000000" {
		t.Errorf("digits %s", d)
	}
}

// Liouville's bound for sqrt 2, against the true values.
func TestSqrtTwo(t *testing.T) {
	m := SqrtTwoMin(1000)
	if m < 1/(2*math.Sqrt2+1) {
		t.Errorf("min q^2|sqrt2 - p/q| = %v breaks Liouville's bound", m)
	}
	// The least value is at q = 2, p = 3: 4|sqrt 2 - 3/2| = 6 - 4 sqrt 2.
	if math.Abs(m-(6-4*math.Sqrt2)) > 1e-12 {
		t.Errorf("min = %v, want 6 - 4 sqrt 2", m)
	}
}

func TestTrDeg(t *testing.T) {
	x := Term{1, []int{1, 0}}
	y := Term{1, []int{0, 1}}
	xy := Term{1, []int{1, 1}}
	cases := []struct {
		name string
		fs   []MPoly
		n, d int
	}{
		{"x, x^2", []MPoly{{x}, {Term{1, []int{2, 0}}}}, 2, 1},
		{"x + y, xy, x^2 + y^2", []MPoly{{x, y}, {xy}, PowerSum(2, 2)}, 2, 2},
		{"x, y", []MPoly{{x}, {y}}, 2, 2},
		{"e1, e2, e3", []MPoly{Elementary(3, 1), Elementary(3, 2), Elementary(3, 3)}, 3, 3},
		{"p1, p2, p3, p4", []MPoly{PowerSum(3, 1), PowerSum(3, 2), PowerSum(3, 3), PowerSum(3, 4)}, 3, 3},
		{"p2 of 3", []MPoly{PowerSum(3, 2)}, 3, 1},
		{"x^2 + y^2 - z^2, x, y", []MPoly{{Term{1, []int{2, 0, 0}}, Term{1, []int{0, 2, 0}}, Term{-1, []int{0, 0, 2}}}, {Term{1, []int{1, 0, 0}}}, {Term{1, []int{0, 1, 0}}}}, 3, 3},
	}
	for _, c := range cases {
		if d := TrDeg(c.fs, c.n); d != c.d {
			t.Errorf("%s: transcendence degree %d, want %d", c.name, d, c.d)
		}
	}
}
