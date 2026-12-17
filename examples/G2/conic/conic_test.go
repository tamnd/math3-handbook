package conic

import (
	"math/big"
	"testing"
)

// The nine normal forms of the affine classification.
var normal = []struct {
	q    Conic
	kind Kind
}{
	{New(1, 0, 1, 0, 0, -1), Ellipse},
	{New(1, 0, 1, 0, 0, 1), ImaginaryEllipse},
	{New(1, 0, -1, 0, 0, -1), Hyperbola},
	{New(1, 0, 0, 0, -1, 0), Parabola},
	{New(1, 0, 1, 0, 0, 0), OnePoint},
	{New(1, 0, -1, 0, 0, 0), CrossingLines},
	{New(1, 0, 0, 0, 0, -1), ParallelLines},
	{New(1, 0, 0, 0, 0, 1), ImaginaryParallelLines},
	{New(1, 0, 0, 0, 0, 0), DoubleLine},
}

func TestNormalForms(t *testing.T) {
	for _, tc := range normal {
		for _, s := range []int64{1, -3} {
			q := scale(tc.q, R(s, 1))
			k, err := Classify(q)
			if err != nil || k != tc.kind {
				t.Errorf("Classify(%v) = %v, %v; want %v", q, k, err, tc.kind)
			}
		}
	}
}

// scale returns s q.
func scale(q Conic, s *big.Rat) Conic {
	return Conic{mul(s, q.XX), mul(s, q.XY), mul(s, q.YY), mul(s, q.X), mul(s, q.Y), mul(s, q.One)}
}

// substitute returns the conic q(M x + t) for the affine map with the 2 x 2
// matrix M and the vector t.
func substitute(q Conic, m [2][2]int64, t [2]int64) Conic {
	x := []*big.Rat{R(m[0][0], 1), R(m[1][0], 1), R(0, 1)} // coefficients of x
	y := []*big.Rat{R(m[0][1], 1), R(m[1][1], 1), R(0, 1)} // coefficients of y
	c := []*big.Rat{R(t[0], 1), R(t[1], 1), R(1, 1)}       // constants
	// Each of X = x[0] x + y[0] y + c[0] and Y = ... is a linear polynomial,
	// stored as the coefficients of x, y and 1.
	lin := func(i int) [3]*big.Rat { return [3]*big.Rat{x[i], y[i], c[i]} }
	prod := func(a, b [3]*big.Rat) Conic {
		return Conic{mul(a[0], b[0]), add(mul(a[0], b[1]), mul(a[1], b[0])), mul(a[1], b[1]),
			add(mul(a[0], b[2]), mul(a[2], b[0])), add(mul(a[1], b[2]), mul(a[2], b[1])), mul(a[2], b[2])}
	}
	sum := func(a, b Conic) Conic {
		return Conic{add(a.XX, b.XX), add(a.XY, b.XY), add(a.YY, b.YY), add(a.X, b.X), add(a.Y, b.Y), add(a.One, b.One)}
	}
	X, Y, one := lin(0), lin(1), lin(2)
	r := scale(prod(X, X), q.XX)
	r = sum(r, scale(prod(X, Y), q.XY))
	r = sum(r, scale(prod(Y, Y), q.YY))
	r = sum(r, scale(prod(X, one), q.X))
	r = sum(r, scale(prod(Y, one), q.Y))
	return sum(r, scale(prod(one, one), q.One))
}

func TestAffineInvariance(t *testing.T) {
	maps := []struct {
		m [2][2]int64
		t [2]int64
	}{
		{[2][2]int64{{2, 1}, {1, 1}}, [2]int64{3, -1}},
		{[2][2]int64{{0, 3}, {-2, 5}}, [2]int64{-4, 7}},
	}
	for _, f := range maps {
		for _, tc := range normal {
			q := substitute(tc.q, f.m, f.t)
			if k, err := Classify(q); err != nil || k != tc.kind {
				t.Errorf("Classify(%v) = %v, %v; want %v", q, k, err, tc.kind)
			}
		}
	}
}

func TestSignature(t *testing.T) {
	// A matrix with zeros on the diagonal needs the second kind of step.
	m := [][]*big.Rat{{R(0, 1), R(1, 1), R(2, 1)}, {R(1, 1), R(0, 1), R(3, 1)}, {R(2, 1), R(3, 1), R(0, 1)}}
	if p, n := Signature(m); p != 1 || n != 2 {
		t.Errorf("Signature = (%d, %d), want (1, 2)", p, n)
	}
}

func TestEuclideanExample(t *testing.T) {
	// The ellipse 5x^2 + 4xy + 8y^2 - 18x - 36y + 9 = 0 of the text, with
	// the normal form x^2/9 + y^2/4 = 1.
	q := New(5, 4, 8, -18, -36, 9)
	if k, _ := Classify(q); k != Ellipse {
		t.Errorf("type %v, want ellipse", k)
	}
	tr, detA, detM := Invariants(q)
	if tr.Cmp(R(13, 1)) != 0 || detA.Cmp(R(36, 1)) != 0 || detM.Cmp(R(-1296, 1)) != 0 {
		t.Errorf("invariants %v %v %v, want 13, 36, -1296", tr, detA, detM)
	}
	if v := q.At(Pt(1, 2)); v.Cmp(R(-36, 1)) != 0 {
		t.Errorf("q(centre) = %v, want -36", v)
	}
}

func TestFivePoints(t *testing.T) {
	cases := []struct {
		p    [5]Point
		kind Kind
	}{
		{[5]Point{Pt(5, 0), Pt(3, 4), Pt(0, 5), Pt(-3, 4), Pt(-4, -3)}, Ellipse},
		{[5]Point{Pt(1, 1), {R(2, 1), R(1, 2)}, Pt(-1, -1), {R(1, 3), R(3, 1)}, {R(4, 1), R(1, 4)}}, Hyperbola},
		{[5]Point{Pt(0, 0), Pt(1, 1), Pt(2, 4), Pt(-1, 1), Pt(3, 9)}, Parabola},
		{[5]Point{Pt(0, 0), Pt(1, 0), Pt(2, 0), Pt(0, 1), Pt(1, 2)}, CrossingLines},
		{[5]Point{Pt(0, 0), Pt(1, 0), Pt(2, 0), Pt(0, 1), Pt(1, 1)}, ParallelLines},
	}
	for _, tc := range cases {
		q, err := FivePoints(tc.p)
		if err != nil {
			t.Fatal(err)
		}
		for _, v := range tc.p {
			if q.At(v).Sign() != 0 {
				t.Errorf("q(%v) != 0 for %v", v, q)
			}
		}
		if k, err := Classify(q); err != nil || k != tc.kind {
			t.Errorf("FivePoints gives %v of type %v, want %v", q, k, tc.kind)
		}
	}
	// The circle x^2 + y^2 = 25, up to a factor.
	q, _ := FivePoints(cases[0].p)
	if want := scale(New(1, 0, 1, 0, 0, -25), q.XX); q.String() != want.String() {
		t.Errorf("FivePoints gives %v, want %v", q, want)
	}
	if _, err := FivePoints([5]Point{Pt(0, 0), Pt(1, 0), Pt(2, 0), Pt(3, 0), Pt(0, 1)}); err == nil {
		t.Error("four points on a line gave one conic")
	}
}

func TestMeets(t *testing.T) {
	circle := New(1, 0, 1, 0, 0, -1)
	cases := []struct {
		p, v Point
		want int
	}{
		{Pt(0, 0), Pt(1, 0), 2},
		{Pt(0, 1), Pt(1, 0), 1},
		{Pt(0, 2), Pt(1, 0), 0},
	}
	for _, tc := range cases {
		if got := Meets(circle, tc.p, tc.v); got != tc.want {
			t.Errorf("Meets(circle, %v, %v) = %d, want %d", tc.p, tc.v, got, tc.want)
		}
	}
	parabola := New(1, 0, 0, 0, -1, 0)
	if got := Meets(parabola, Pt(3, 0), Pt(0, 1)); got != 1 {
		t.Errorf("a line parallel to the axis meets the parabola %d times, want 1", got)
	}
	lines := New(1, 0, -1, 0, 0, 0)
	if got := Meets(lines, Pt(2, 2), Pt(1, 1)); got != -1 {
		t.Errorf("Meets on a line of the conic = %d, want -1", got)
	}
}

func TestTextExamples(t *testing.T) {
	// The conic through five points of the text.
	q, err := FivePoints([5]Point{Pt(0, 0), Pt(3, 1), Pt(1, 3), Pt(-1, 2), Pt(2, -1)})
	if err != nil {
		t.Fatal(err)
	}
	if want := scale(New(11, 10, 11, -35, -35, 0), quo(q.XX, R(11, 1))); q.String() != want.String() {
		t.Errorf("FivePoints gives %v, want %v", q, want)
	}
	if k, _ := Classify(q); k != Ellipse {
		t.Errorf("type %v, want ellipse", k)
	}
	if _, _, detM := Invariants(New(11, 10, 11, -35, -35, 0)); detM.Cmp(R(-3675, 1)) != 0 {
		t.Errorf("det M = %v, want -3675", detM)
	}
	// The hyperbola xy = 1 needs the second kind of step in Signature.
	if k, _ := Classify(New(0, 1, 0, 0, 0, -1)); k != Hyperbola {
		t.Errorf("type of xy - 1 is %v, want hyperbola", k)
	}
	// The line y = 1 meets the parabola y = x^2 twice.
	if got := Meets(New(1, 0, 0, 0, -1, 0), Pt(0, 1), Pt(1, 0)); got != 2 {
		t.Errorf("Meets = %d, want 2", got)
	}
}
