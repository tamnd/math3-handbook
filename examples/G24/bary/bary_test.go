package bary

import (
	"math/big"
	"testing"
)

func n(k int64) *big.Rat { return R(k, 1) }

// tri is the triangle with a = 14, b = 15, c = 13.
var tri = Triangle{n(196), n(225), n(169)}

var (
	vA = T(n(1), n(0), n(0))
	vB = T(n(0), n(1), n(0))
	vC = T(n(0), n(0), n(1))
)

func check(t *testing.T, name string, got, want *big.Rat) {
	t.Helper()
	if got.Cmp(want) != 0 {
		t.Errorf("%s = %v, want %v", name, got.RatString(), want.RatString())
	}
}

func TestDet(t *testing.T) {
	// The midpoints of AB and AC and the midpoint of the median from A
	// are collinear: they lie on the midline.
	mAB := T(n(1), n(1), n(0))
	mAC := T(n(1), n(0), n(1))
	mid := T(n(2), n(1), n(1))
	if !Collinear(mAB, mAC, mid) {
		t.Error("the midpoint of the midline is not on it")
	}
	check(t, "Det(A, B, C)", Det(vA, vB, vC), n(1))
	check(t, "Det(B, A, C)", Det(vB, vA, vC), n(-1))
	// Menelaus with d = 2, e = 3, f = -1/6: product -1, collinear.
	d, e, f := n(2), n(3), R(-1, 6)
	D, E, F := T(n(0), n(1), d), T(e, n(0), n(1)), T(n(1), f, n(0))
	if !Collinear(D, E, F) {
		t.Error("Menelaus: product -1 but not collinear")
	}
	// Ceva with d = 2, e = 3, f = 1/6: the three lines meet.
	f = R(1, 6)
	F = T(n(1), f, n(0))
	lAD, lBE, lCF := Cross(vA, D), Cross(vB, E), Cross(vC, F)
	if Det(lAD, lBE, lCF).Sign() != 0 {
		t.Error("Ceva: product 1 but the lines do not meet")
	}
	if !Equal(Cross(lAD, lBE), T(n(6), n(1), n(2))) {
		t.Error("Ceva: wrong common point")
	}
}

func TestCentres(t *testing.T) {
	H, err := Normalize(tri.Orthocentre())
	if err != nil {
		t.Fatal(err)
	}
	O, err := Normalize(tri.Circumcentre())
	if err != nil {
		t.Fatal(err)
	}
	for i, w := range []*big.Rat{R(5, 16), R(99, 224), R(55, 224)} {
		check(t, "H", H[i], w)
	}
	for i, w := range []*big.Rat{R(11, 32), R(125, 448), R(169, 448)} {
		check(t, "O", O[i], w)
	}
	// The circumradius is abc/(4K) = 65/8.
	for _, V := range []Triple{vA, vB, vC} {
		d2, err := tri.Dist2(O, V)
		if err != nil {
			t.Fatal(err)
		}
		check(t, "|OV|²", d2, R(4225, 64))
	}
	// G, H, O lie on the Euler line.
	if !Collinear(T(n(1), n(1), n(1)), H, O) {
		t.Error("G, H, O are not collinear")
	}
	// The incentre (14 : 15 : 13) has the distance r = 4 from BC:
	// its distance to the touch point D = (0 : s - c : s - b) = (0 : 8 : 6).
	d2, err := tri.Dist2(T(n(14), n(15), n(13)), T(n(0), n(8), n(6)))
	if err != nil {
		t.Fatal(err)
	}
	check(t, "|ID|²", d2, n(16))
}

func TestCircles(t *testing.T) {
	sa, sb, sc := tri.Conway()
	check(t, "S_A", sa, n(99))
	check(t, "S_B", sb, n(70))
	check(t, "S_C", sc, n(126))
	// The circle through A, B, C is the circumcircle: 0, 0, 0.
	u, v, w, err := tri.Circle(vA, vB, vC)
	if err != nil {
		t.Fatal(err)
	}
	for _, x := range []*big.Rat{u, v, w} {
		check(t, "circumcircle", x, n(0))
	}
	// The circle through the midpoints is the nine-point circle.
	u, v, w, err = tri.Circle(T(n(0), n(1), n(1)), T(n(1), n(0), n(1)), T(n(1), n(1), n(0)))
	if err != nil {
		t.Fatal(err)
	}
	check(t, "nine-point u", u, R(99, 2))
	check(t, "nine-point v", v, n(35))
	check(t, "nine-point w", w, n(63))
	// The foot of the altitude from A is on it.
	p, err := tri.Power(u, v, w, T(n(0), sc, sb))
	if err != nil {
		t.Fatal(err)
	}
	check(t, "power of the foot", p, n(0))
	// The circle through the touch points is the incircle: (s - a)², ...
	u, v, w, err = tri.Circle(T(n(0), n(8), n(6)), T(n(8), n(0), n(7)), T(n(6), n(7), n(0)))
	if err != nil {
		t.Fatal(err)
	}
	check(t, "incircle u", u, n(49))
	check(t, "incircle v", v, n(36))
	check(t, "incircle w", w, n(64))
	if _, _, _, err := tri.Circle(vA, vB, T(n(1), n(1), n(0))); err != ErrSingular {
		t.Error("three collinear points gave a circle")
	}
}

// norm returns the normalized triple of p and stops the test if its sum is 0.
func norm(t *testing.T, p Triple) Triple {
	t.Helper()
	q, err := Normalize(p)
	if err != nil {
		t.Fatal(err)
	}
	return q
}

// diff returns the displacement q - p of two normalized triples.
func diff(p, q Triple) Triple { return T(sub(q[0], p[0]), sub(q[1], p[1]), sub(q[2], p[2])) }

// along returns the normalized point p + k d.
func along(p Triple, k *big.Rat, d Triple) Triple {
	return T(add(p[0], mul(k, d[0])), add(p[1], mul(k, d[1])), add(p[2], mul(k, d[2])))
}

// dot returns the dot product of two displacements (Right angles).
func (tr Triangle) dot(d, e Triple) *big.Rat { return new(big.Rat).Neg(tr.form(d, e)) }

// proj returns k with X - P = k (Q - P) + a vector perpendicular to PQ.
func (tr Triangle) proj(t *testing.T, X, P, Q Triple) (k *big.Rat, x, p, d Triple) {
	t.Helper()
	x, p = norm(t, X), norm(t, P)
	d = diff(p, norm(t, Q))
	k = new(big.Rat).Quo(tr.dot(diff(p, x), d), tr.dot(d, d))
	return k, x, p, d
}

// foot returns the foot of the perpendicular from X to the line PQ.
func (tr Triangle) foot(t *testing.T, X, P, Q Triple) Triple {
	k, _, p, d := tr.proj(t, X, P, Q)
	return along(p, k, d)
}

// reflect returns the reflection of X in the line PQ.
func (tr Triangle) reflect(t *testing.T, X, P, Q Triple) Triple {
	k, x, p, d := tr.proj(t, X, P, Q)
	f := along(p, k, d)
	return along(f, n(-1), diff(f, x))
}

// TestTableRows checks the other rows of the table of centres on the
// triangle 14, 15, 13, each from the definition of its point.
func TestTableRows(t *testing.T) {
	sides := [3][2]Triple{{vB, vC}, {vC, vA}, {vA, vB}}
	mA, mB := T(n(0), n(1), n(1)), T(n(1), n(0), n(1))
	// The centroid is the common point of the medians AM_a and BM_b.
	if !Equal(Cross(Cross(vA, mA), Cross(vB, mB)), T(n(1), n(1), n(1))) {
		t.Error("the medians do not meet at (1 : 1 : 1)")
	}
	// The incentre and the excentres have equal distances r, r_a, r_b, r_c
	// from the three side lines, and the signs of the table.
	I := T(n(14), n(15), n(13))
	Ia, Ib, Ic := T(n(-14), n(15), n(13)), T(n(14), n(-15), n(13)), T(n(14), n(15), n(-13))
	centres := []struct {
		name  string
		P     Triple
		r2    *big.Rat
		signs [3]int
	}{
		{"I", I, n(16), [3]int{1, 1, 1}},
		{"I_a", Ia, n(144), [3]int{-1, 1, 1}},
		{"I_b", Ib, n(196), [3]int{1, -1, 1}},
		{"I_c", Ic, R(441, 4), [3]int{1, 1, -1}},
	}
	for _, c := range centres {
		p := norm(t, c.P)
		for i := range p {
			if p[i].Sign() != c.signs[i] {
				t.Errorf("%s: the sign of coordinate %d is wrong", c.name, i)
			}
		}
		for _, s := range sides {
			d2, err := tri.Dist2(c.P, tri.foot(t, c.P, s[0], s[1]))
			if err != nil {
				t.Fatal(err)
			}
			check(t, c.name+": squared distance to a side line", d2, c.r2)
		}
	}
	// The Gergonne point: AD, BE, CF for the touch points of the incircle.
	D, E, F := tri.foot(t, I, vB, vC), tri.foot(t, I, vC, vA), tri.foot(t, I, vA, vB)
	g := Cross(Cross(vA, D), Cross(vB, E))
	if !Equal(g, T(R(1, 7), R(1, 6), R(1, 8))) || !Collinear(vC, F, g) {
		t.Error("the Gergonne point is not (1/(s-a) : 1/(s-b) : 1/(s-c))")
	}
	// The Nagel point: AD', BE', CF' for the touch points of the excircles.
	D, E, F = tri.foot(t, Ia, vB, vC), tri.foot(t, Ib, vC, vA), tri.foot(t, Ic, vA, vB)
	na := Cross(Cross(vA, D), Cross(vB, E))
	if !Equal(na, T(n(7), n(6), n(8))) || !Collinear(vC, F, na) {
		t.Error("the Nagel point is not (s-a : s-b : s-c)")
	}
	// The symmedian point: the reflection of each median in the bisector
	// through the same vertex passes through (a² : b² : c²).
	K := tri.Symmedian()
	mids := []Triple{mA, mB, T(n(1), n(1), n(0))}
	for i, V := range []Triple{vA, vB, vC} {
		if !Collinear(V, tri.reflect(t, mids[i], V, I), K) {
			t.Errorf("the symmedian from vertex %d misses (a² : b² : c²)", i)
		}
	}
}
