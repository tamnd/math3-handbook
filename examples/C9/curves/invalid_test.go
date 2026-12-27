package curves

import "testing"

var (
	runG = Point{X: 2, Y: 166}
	runK = Point{X: 678, Y: 407}
)

func TestPublicKey(t *testing.T) {
	if K, _ := PrimeCurve.Mul(437, runG); K != runK {
		t.Errorf("437G = %v", K)
	}
}

func TestSmallPoints(t *testing.T) {
	want := []struct {
		l, b int64
		Q, R Point
	}{
		{2, 0, Point{X: 0, Y: 0}, Point{X: 0, Y: 0}},
		{3, 0, Point{X: 581, Y: 315}, Point{X: 581, Y: 704}},
		{5, 0, Point{X: 612, Y: 34}, Point{X: 869, Y: 846}},
		{7, 11, Point{X: 78, Y: 268}, Point{X: 800, Y: 737}},
		{11, 11, Point{X: 83, Y: 396}, Point{X: 475, Y: 862}},
	}
	r := Receiver{E: PrimeCurve, k: 437}
	for _, w := range want {
		b, Q := PrimeCurve.SmallPoint(w.l)
		if b != w.b || Q != w.Q {
			t.Errorf("l = %d: b' = %d, Q = %v", w.l, b, Q)
		}
		if R, _ := r.Answer(Q); R != w.R {
			t.Errorf("l = %d: kQ = %v", w.l, R)
		}
	}
	if n := (Curve{-3, 0, 1019}).Count(); n != 1020 {
		t.Errorf("count for b' = 0 is %d", n)
	}
	if n := (Curve{-3, 11, 1019}).Count(); n != 1001 {
		t.Errorf("count for b' = 11 is %d", n)
	}
}

func TestInvalidCurveAttack(t *testing.T) {
	ls := []int64{2, 3, 5, 7, 11}
	k, q, ok := InvalidCurveAttack(Receiver{E: PrimeCurve, k: 437}, PrimeOrder, runG, runK, ls)
	if !ok || k != 437 || q != 5 {
		t.Errorf("attack gave k = %d after %d points, ok = %v", k, q, ok)
	}
	_, q, ok = InvalidCurveAttack(Receiver{E: PrimeCurve, k: 437, Check: true}, PrimeOrder, runG, runK, ls)
	if ok || q != 1 {
		t.Errorf("the check let the attack through: %d points, ok = %v", q, ok)
	}
	// Every key from 1 to 1020 is found.
	for key := int64(1); key < PrimeOrder; key++ {
		K, _ := PrimeCurve.Mul(key, runG)
		if k, _, ok := InvalidCurveAttack(Receiver{E: PrimeCurve, k: key}, PrimeOrder, runG, K, ls); !ok || k != key {
			t.Fatalf("key %d: found %d", key, k)
		}
	}
}

func TestOneBigPoint(t *testing.T) {
	F := Curve{-3, 11, 1019}
	Q := Point{X: 0, Y: 101}
	if !F.On(Q) || F.Order(Q) != 1001 {
		t.Fatalf("(0,101) has order %d", F.Order(Q))
	}
	if R, _ := (Receiver{E: PrimeCurve, k: 437}).Answer(Q); R != (Point{X: 61, Y: 893}) {
		t.Errorf("437Q = %v", R)
	}
}

func TestSmallFactorsCommon(t *testing.T) {
	good, all := 0, 0
	for b := int64(0); b < 1019; b++ {
		if Mod(4*-27+27*b*b, 1019) == 0 {
			continue
		}
		all++
		n := (Curve{-3, b, 1019}).Count()
		for _, l := range []int64{2, 3, 5, 7, 11} {
			if n%l == 0 {
				good++
				break
			}
		}
	}
	if good != 917 || all != 1017 {
		t.Errorf("%d of %d curves have a factor at most 11", good, all)
	}
}
