package ellcurve

import (
	"errors"
	"math/big"
	"math/rand/v2"
	"testing"
)

func pt(c *Curve[*big.Rat], x, y string) Point[*big.Rat] {
	X, _ := new(big.Rat).SetString(x)
	Y, _ := new(big.Rat).SetString(y)
	return c.Point(X, Y)
}

func mustAdd[E any](t *testing.T, c *Curve[E], P, Q Point[E]) Point[E] {
	t.Helper()
	R, err := c.Add(P, Q)
	if err != nil {
		t.Fatal(err)
	}
	if !c.OnCurve(R) {
		t.Fatalf("%s + %s = %s is not on the curve", c.FormatPoint(P), c.FormatPoint(Q), c.FormatPoint(R))
	}
	return R
}

// The running curves of T4: y^2 = x^3 - 2, y^2 = x^3 + 1, y^2 = x^3 - x and
// y^2 + y = x^3 - x.
func TestInvariantsRunningCurves(t *testing.T) {
	cases := []struct {
		name     string
		c        *Curve[*big.Rat]
		delta, j string
		c4, c6   string
	}{
		{"x^3-2", NewQ(0, 0, 0, 0, -2), "-1728", "0", "0", "1728"},
		{"x^3+1", NewQ(0, 0, 0, 0, 1), "-432", "0", "0", "-864"},
		{"x^3-x", NewQ(0, 0, 0, -1, 0), "64", "1728", "48", "0"},
		{"37a", NewQ(0, 0, 1, -1, 0), "37", "110592/37", "48", "-216"},
		{"xy", NewQ(1, 0, 0, 0, -1), "-431", "-1/431", "1", "863"},
	}
	for _, tc := range cases {
		iv := tc.c.Invariants()
		j, err := tc.c.J()
		if err != nil {
			t.Fatal(err)
		}
		got := []string{iv.Delta.RatString(), j.RatString(), iv.C4.RatString(), iv.C6.RatString()}
		want := []string{tc.delta, tc.j, tc.c4, tc.c6}
		for i := range got {
			if got[i] != want[i] {
				t.Errorf("%s: got %v, want %v", tc.name, got, want)
				break
			}
		}
		// c4^3 - c6^2 = 1728 Delta and 4 b8 = b2 b6 - b4^2
		l := Q.Sub(Q.Mul(iv.C4, Q.Mul(iv.C4, iv.C4)), Q.Mul(iv.C6, iv.C6))
		if !Q.Equal(l, Q.Mul(Q.Int(1728), iv.Delta)) {
			t.Errorf("%s: c4^3 - c6^2 != 1728 Delta", tc.name)
		}
		if !Q.Equal(Q.Mul(Q.Int(4), iv.B8), Q.Sub(Q.Mul(iv.B2, iv.B6), Q.Mul(iv.B4, iv.B4))) {
			t.Errorf("%s: 4 b8 != b2 b6 - b4^2", tc.name)
		}
	}
	if NewQ(0, 0, 0, 0, 0).IsElliptic() {
		t.Error("y^2 = x^3 is singular")
	}
	if _, err := NewQ(0, 1, 0, 0, 0).J(); !errors.Is(err, ErrSingular) {
		t.Error("y^2 = x^3 + x^2 has no j-invariant")
	}
}

func TestDoubleOnMordellCurve(t *testing.T) {
	c := NewQ(0, 0, 0, 0, -2)
	P := c.PointInt(3, 5)
	if !c.OnCurve(P) {
		t.Fatal("(3, 5) is on y^2 = x^3 - 2")
	}
	P2, _ := c.Double(P)
	if !c.Equal(P2, pt(c, "129/100", "-383/1000")) {
		t.Errorf("2P = %s", c.FormatPoint(P2))
	}
	P3, _ := c.Mul(3, P)
	if !c.Equal(P3, pt(c, "164323/29241", "-66234835/5000211")) {
		t.Errorf("3P = %s", c.FormatPoint(P3))
	}
}

func TestCyclicOfOrderSix(t *testing.T) {
	c := NewQ(0, 0, 0, 0, 1)
	P := c.PointInt(2, 3)
	ms, _ := c.Multiples(P, 6)
	want := []Point[*big.Rat]{c.PointInt(2, 3), c.PointInt(0, 1), c.PointInt(-1, 0),
		c.PointInt(0, -1), c.PointInt(2, -3), c.O()}
	for i := range want {
		if !c.Equal(ms[i], want[i]) {
			t.Errorf("%dP = %s", i+1, c.FormatPoint(ms[i]))
		}
	}
	if k, _ := c.Order(P, 20); k != 6 {
		t.Errorf("order %d", k)
	}
}

func TestMultiples37a(t *testing.T) {
	c := NewQ(0, 0, 1, -1, 0)
	P := c.PointInt(0, 0)
	want := [][2]string{{"0", "0"}, {"1", "0"}, {"-1", "-1"}, {"2", "-3"}, {"1/4", "-5/8"},
		{"6", "14"}, {"-5/9", "8/27"}, {"21/25", "-69/125"}, {"-20/49", "-435/343"},
		{"161/16", "-2065/64"}}
	R := c.O()
	for i, w := range want {
		R = mustAdd(t, c, R, P)
		if !c.Equal(R, pt(c, w[0], w[1])) {
			t.Errorf("%dP = %s", i+1, c.FormatPoint(R))
		}
		M, _ := c.Mul(int64(i+1), P)
		if !c.Equal(M, R) {
			t.Errorf("Mul(%d) = %s", i+1, c.FormatPoint(M))
		}
	}
	if !c.Equal(c.Neg(c.PointInt(2, -3)), c.PointInt(2, 2)) {
		t.Error("-(2, -3) = (2, 2)")
	}
	if S, _ := c.Add(c.PointInt(2, -3), c.PointInt(2, 2)); !S.Inf {
		t.Error("P + (-P) = O")
	}
	M, _ := c.Mul(-4, P)
	if !c.Equal(M, c.PointInt(2, 2)) {
		t.Errorf("-4P = %s", c.FormatPoint(M))
	}
}

func TestAssociativityRandom(t *testing.T) {
	c := NewQ(0, 0, 0, 0, -2)
	P := c.PointInt(3, 5)
	ms, _ := c.Multiples(P, 6)
	pool := append(ms, c.Neg(ms[0]), c.Neg(ms[2]))
	r := rand.New(rand.NewPCG(1, 2))
	for range 200 {
		A, B, C := pool[r.IntN(len(pool))], pool[r.IntN(len(pool))], pool[r.IntN(len(pool))]
		L := mustAdd(t, c, mustAdd(t, c, A, B), C)
		R := mustAdd(t, c, A, mustAdd(t, c, B, C))
		if !c.Equal(L, R) {
			t.Fatalf("(A+B)+C != A+(B+C) for %s, %s, %s", c.FormatPoint(A), c.FormatPoint(B), c.FormatPoint(C))
		}
		if !c.Equal(mustAdd(t, c, A, B), mustAdd(t, c, B, A)) {
			t.Fatal("A+B != B+A")
		}
	}
}

func TestPointsOverF5(t *testing.T) {
	c := NewFp(5, 0, 0, 0, 1, 1)
	pts, err := c.Points()
	if err != nil {
		t.Fatal(err)
	}
	if len(pts) != 9 {
		t.Fatalf("%d points", len(pts))
	}
	P := c.PointInt(0, 1)
	ms, _ := c.Multiples(P, 9)
	want := [][2]int64{{0, 1}, {4, 2}, {2, 1}, {3, 4}, {3, 1}, {2, 4}, {4, 3}, {0, 4}}
	for i, w := range want {
		if !c.Equal(ms[i], c.PointInt(w[0], w[1])) {
			t.Errorf("%dP = %s", i+1, c.FormatPoint(ms[i]))
		}
	}
	if !ms[8].Inf {
		t.Error("9P = O")
	}
	for _, Q := range pts {
		for _, R := range pts {
			if !c.OnCurve(mustAdd(t, c, Q, R)) {
				t.Fatal("not closed")
			}
		}
	}
}

func TestJZeroOverF7(t *testing.T) {
	want := []int{12, 9, 13, 3, 7, 4}
	for b := int64(1); b <= 6; b++ {
		c := NewFp(7, 0, 0, 0, 0, b)
		pts, _ := c.Points()
		if len(pts) != want[b-1] {
			t.Errorf("y^2 = x^3 + %d: %d points", b, len(pts))
		}
		if j, _ := c.J(); j.Sign() != 0 {
			t.Errorf("j = %v", j)
		}
	}
}

func TestChangeAndShortForm(t *testing.T) {
	c := NewQ(1, 0, 0, 0, -1)
	s, _, err := c.ShortForm()
	if err != nil {
		t.Fatal(err)
	}
	if !Q.Equal(s.A1, Q.Zero()) || !Q.Equal(s.A2, Q.Zero()) || !Q.Equal(s.A3, Q.Zero()) {
		t.Fatalf("not short: %s", s)
	}
	iv, ivs := c.Invariants(), s.Invariants()
	if !Q.Equal(iv.Delta, ivs.Delta) || !Q.Equal(iv.C4, ivs.C4) {
		t.Error("u = 1 keeps Delta and c4")
	}
	// y^2 = x^3 - 27 c4 x - 54 c6 after u = 1/6
	big6, _ := s.Apply(Change[*big.Rat]{U: Rat(1, 6), R: Q.Zero(), S: Q.Zero(), T: Q.Zero()})
	if big6.String() != "[0, 0, 0, -27, -46602]" {
		t.Errorf("got %s", big6)
	}
	// a general change scales Delta by u^-12 and moves points to points
	ch2 := Change[*big.Rat]{U: Rat(2, 3), R: Rat(1, 2), S: Rat(-1, 1), T: Rat(5, 7)}
	d, _ := c.Apply(ch2)
	u12 := Q.One()
	for range 12 {
		u12 = Q.Mul(u12, ch2.U)
	}
	if !Q.Equal(Q.Mul(u12, d.Discriminant()), iv.Delta) {
		t.Error("u^12 Delta' != Delta")
	}
	j1, _ := c.J()
	j2, _ := d.J()
	if !Q.Equal(j1, j2) {
		t.Error("j changed")
	}
	e := NewQ(0, 0, 1, -1, 0)
	f, _ := e.Apply(ch2)
	for k := int64(1); k <= 5; k++ {
		P, _ := e.Mul(k, e.PointInt(0, 0))
		P1, _ := e.MapPoint(ch2, P)
		if !f.OnCurve(P1) {
			t.Fatalf("image of %dP not on the new curve", k)
		}
		Q2, _ := e.Mul(2, P)
		Q2m, _ := e.MapPoint(ch2, Q2)
		D, _ := f.Double(P1)
		if !f.Equal(D, Q2m) {
			t.Fatal("the change is not a homomorphism")
		}
	}
	if _, _, err := NewFp(3, 0, 0, 0, 1, 1).ShortForm(); !errors.Is(err, ErrCharacteristic) {
		t.Error("F_3 has no short form step")
	}
}

func TestCompositeModulus(t *testing.T) {
	// over Z/35Z a denominator 7 has no inverse, and gcd 7 splits 35
	m := Fp(35)
	c := Short[*big.Int](m, m.Int(1), m.Int(1))
	P, Q2 := c.PointInt(0, 1), c.PointInt(7, 1)
	_, err := c.Add(P, Q2)
	var ne *NotInvertibleError
	if !errors.As(err, &ne) || ne.Factor.Int64() != 7 {
		t.Fatalf("got %v", err)
	}
	if !errors.Is(err, ErrNotInvertible) {
		t.Fatal("wraps ErrNotInvertible")
	}
}

// The computation of the compute exercise of T4, Chapter 2: associativity on
// y^2 = x^3 - 2 for 1000 random triples of multiples of (3, 5).
func TestAssociativityThousand(t *testing.T) {
	// region assoc
	E := NewQ(0, 0, 0, 0, -2)
	P := E.PointInt(3, 5)
	rng := rand.New(rand.NewPCG(2026, 2))
	random := func() Point[*big.Rat] {
		k := rng.Int64N(21) - 10 // a multiple kP with -10 <= k <= 10
		R, _ := E.Mul(k, P)
		return R
	}
	for range 1000 {
		A, B, C := random(), random(), random()
		AB, _ := E.Add(A, B)
		BC, _ := E.Add(B, C)
		left, _ := E.Add(AB, C)
		right, _ := E.Add(A, BC)
		if !E.Equal(left, right) {
			t.Fatalf("(A + B) + C != A + (B + C) for %s, %s, %s",
				E.FormatPoint(A), E.FormatPoint(B), E.FormatPoint(C))
		}
	}
	// endregion
}
