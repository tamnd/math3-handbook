package cubic

import (
	"math/big"
	"testing"
)

// The four running curves of T4, and two singular cubics.
var (
	e1    = Curve{0, 0, 0, 0, -2} // y^2 = x^3 - 2
	e2    = Curve{0, 0, 0, 0, 1}  // y^2 = x^3 + 1
	e3    = Curve{0, 0, 0, -1, 0} // y^2 = x^3 - x
	e4    = Curve{0, 0, 1, -1, 0} // y^2 + y = x^3 - x
	node  = Curve{0, 1, 0, 0, 0}  // y^2 = x^3 + x^2
	cusp  = Curve{0, 0, 0, 0, 0}  // y^2 = x^3
	e17   = Curve{0, 0, 0, 0, 17} // y^2 = x^3 + 17
	plane = map[int64]int{2: 7, 3: 13, 5: 31, 7: 57}
)

func TestPlanePoints(t *testing.T) {
	for p, n := range plane {
		pts := PlanePoints(p)
		if len(pts) != n || int64(n) != p*p+p+1 {
			t.Errorf("P^2(F_%d) has %d points, want %d", p, len(pts), n)
		}
	}
	// The seven lines of P^2(F_2): each has three points.
	pts := PlanePoints(2)
	for _, l := range pts {
		k := 0
		for _, q := range pts {
			if (l.X*q.X+l.Y*q.Y+l.Z*q.Z)%2 == 0 {
				k++
			}
		}
		if k != 3 {
			t.Errorf("the line %v of P^2(F_2) has %d points", l, k)
		}
	}
}

func TestCurvePoints(t *testing.T) {
	got := CurvePoints(e2.Cubic(), 5)
	want := []ProjPoint{{4, 0, 1}, {0, 1, 1}, {2, 2, 1}, {2, 3, 1}, {0, 4, 1}, {0, 1, 0}}
	if len(got) != len(want) {
		t.Fatalf("y^2 = x^3 + 1 over F_5: %v", got)
	}
	for i := range want {
		if got[i] != want[i] {
			t.Errorf("y^2 = x^3 + 1 over F_5: point %d is %v, want %v", i, got[i], want[i])
		}
	}
	if n := len(CurvePoints(e3.Cubic(), 5)); n != 8 {
		t.Errorf("y^2 = x^3 - x over F_5 has %d points, want 8", n)
	}
}

func TestSingularPoints(t *testing.T) {
	cases := []struct {
		name string
		E    Curve
		p    int64
		want []ProjPoint
	}{
		{"y^2 = x^3 - x over F_2", e3, 2, []ProjPoint{{1, 0, 1}}},
		{"y^2 = x^3 - x over F_5", e3, 5, nil},
		{"y^2 = x^3 - 2 over F_3", e1, 3, []ProjPoint{{2, 0, 1}}},
		{"y^2 = x^3 - 2 over F_5", e1, 5, nil},
		{"y^2 + y = x^3 - x over F_2", e4, 2, nil},
		{"y^2 = x^3 + x^2 over F_7", node, 7, []ProjPoint{{0, 0, 1}}},
		{"y^2 = x^3 over F_5", cusp, 5, []ProjPoint{{0, 0, 1}}},
	}
	for _, c := range cases {
		got := SingularPoints(c.E.Cubic(), c.p)
		if len(got) != len(c.want) {
			t.Errorf("%s: singular points %v, want %v", c.name, got, c.want)
			continue
		}
		for i := range got {
			if got[i] != c.want[i] {
				t.Errorf("%s: singular points %v, want %v", c.name, got, c.want)
			}
		}
	}
}

func check(t *testing.T, what string, got Point, err error, want Point) {
	t.Helper()
	if err != nil {
		t.Errorf("%s: %v", what, err)
		return
	}
	if !got.Equal(want) {
		t.Errorf("%s = %v, want %v", what, got, want)
	}
}

func TestThird(t *testing.T) {
	P := AffineInt(3, 1, 5, 1)
	R, err := Third(e1.Cubic(), P, P)
	check(t, "the tangent at (3, 5) on y^2 = x^3 - 2", R, err, AffineInt(129, 100, 383, 1000))
	R, err = e1.Add(P, P)
	check(t, "2(3, 5) on y^2 = x^3 - 2", R, err, AffineInt(129, 100, -383, 1000))

	R, err = Third(e2.Cubic(), AffineInt(-1, 1, 0, 1), AffineInt(0, 1, 1, 1))
	check(t, "(-1, 0) * (0, 1) on y^2 = x^3 + 1", R, err, AffineInt(2, 1, 3, 1))
	R, err = Third(e2.Cubic(), AffineInt(2, 1, 3, 1), AffineInt(2, 1, 3, 1))
	check(t, "the tangent at (2, 3) on y^2 = x^3 + 1", R, err, AffineInt(0, 1, -1, 1))
	R, err = Third(e2.Cubic(), AffineInt(0, 1, 1, 1), AffineInt(0, 1, 1, 1))
	check(t, "the tangent at the flex (0, 1) on y^2 = x^3 + 1", R, err, AffineInt(0, 1, 1, 1))

	R, err = Third(e17.Cubic(), AffineInt(-2, 1, 3, 1), AffineInt(-1, 1, 4, 1))
	check(t, "(-2, 3) * (-1, 4) on y^2 = x^3 + 17", R, err, AffineInt(4, 1, 9, 1))
	R, err = Third(e17.Cubic(), AffineInt(-1, 1, 4, 1), AffineInt(-1, 1, 4, 1))
	check(t, "the tangent at (-1, 4) on y^2 = x^3 + 17", R, err, AffineInt(137, 64, 2651, 512))

	// a vertical chord meets the curve at O
	R, err = Third(e2.Cubic(), AffineInt(2, 1, 3, 1), AffineInt(2, 1, -3, 1))
	check(t, "(2, 3) * (2, -3) on y^2 = x^3 + 1", R, err, O())

	// the node: the line y = x/2 through (0, 0) and (-3/4, -3/8)
	if _, err := Third(node.Cubic(), AffineInt(0, 1, 0, 1), AffineInt(0, 1, 0, 1)); err != ErrSingular {
		t.Errorf("the tangent at the node: error %v, want ErrSingular", err)
	}
	R, err = Third(node.Cubic(), AffineInt(0, 1, 0, 1), AffineInt(-3, 4, -3, 8))
	check(t, "(0, 0) * (-3/4, -3/8) on the node", R, err, AffineInt(0, 1, 0, 1))
}

func TestMultiples(t *testing.T) {
	got, err := e4.Multiples(AffineInt(0, 1, 0, 1), 7)
	if err != nil {
		t.Fatal(err)
	}
	want := []Point{AffineInt(0, 1, 0, 1), AffineInt(1, 1, 0, 1), AffineInt(-1, 1, -1, 1), AffineInt(2, 1, -3, 1),
		AffineInt(1, 4, -5, 8), AffineInt(6, 1, 14, 1), AffineInt(-5, 9, 8, 27)}
	for i := range want {
		if !got[i].Equal(want[i]) {
			t.Errorf("%dP on y^2 + y = x^3 - x is %v, want %v", i+1, got[i], want[i])
		}
	}
	// y^2 = x^3 + 1: (2, 3) has order 6
	Q, err := e2.Multiples(AffineInt(2, 1, 3, 1), 6)
	if err != nil {
		t.Fatal(err)
	}
	wantQ := []Point{AffineInt(2, 1, 3, 1), AffineInt(0, 1, 1, 1), AffineInt(-1, 1, 0, 1), AffineInt(0, 1, -1, 1),
		AffineInt(2, 1, -3, 1), O()}
	for i := range wantQ {
		if !Q[i].Equal(wantQ[i]) {
			t.Errorf("%d(2, 3) on y^2 = x^3 + 1 is %v, want %v", i+1, Q[i], wantQ[i])
		}
	}
}

// The exercise of the chapter: the multiples nP of P = (-2, 3) on
// y^2 = x^3 + 17 for n up to 10, and the digits of the denominator of x(nP).
func TestChordSequence(t *testing.T) {
	pts, err := e17.Multiples(AffineInt(-2, 1, 3, 1), 10)
	if err != nil {
		t.Fatal(err)
	}
	digits := []int{1, 1, 2, 3, 5, 7, 8, 13, 16, 20}
	for i, P := range pts {
		v, _, _ := e17.Cubic().at(P.X, P.Y)
		if v.Sign() != 0 {
			t.Errorf("%dP = %v is not on the curve", i+1, P)
		}
		if d := len(P.X.Denom().String()); d != digits[i] {
			t.Errorf("the denominator of x(%dP) has %d digits, want %d", i+1, d, digits[i])
		}
	}
	if s := pts[2].String(); s != "(19/25, 522/125)" {
		t.Errorf("3P = %s", s)
	}
	want := new(big.Rat)
	want.SetString("2621479238320017368/21550466484219504001")
	if pts[9].X.Cmp(want) != 0 {
		t.Errorf("x(10P) = %v", pts[9].X.RatString())
	}
}
