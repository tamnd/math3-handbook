package curves

import "testing"

func TestDistort(t *testing.T) {
	for a := int64(1); a < 17; a++ {
		R := super2.Mul(a, pairP)
		D := super2.Distort(R)
		if !super2.On(D) || D.Y.A != 0 || super2.Distort(D) != super2.Mul(16, R) {
			t.Fatalf("a = %d", a) // phi(R) has y in iF_p, and phi(phi(R)) = -R
		}
		for b := int64(1); b < 17; b++ {
			S := super2.Mul(b, pairP)
			if super2.Distort(super2.Add(R, S)) != super2.Add(D, super2.Distort(S)) {
				t.Fatalf("phi is not additive at a = %d, b = %d", a, b)
			}
		}
	}
	if super2.Distort(pairP) != pairT {
		t.Fatal("phi(P)")
	}
	// The Frobenius map conj(x), conj(y) sends aP + b phi(P) to aP - b phi(P).
	conj := func(u F2) F2 { return F2{u.A, Mod(-u.B, 1019)} }
	for a := int64(0); a < 17; a++ {
		for b := int64(0); b < 17; b++ {
			R := super2.Add(super2.Mul(a, pairP), super2.Mul(b, pairT))
			S := super2.Add(super2.Mul(a, pairP), super2.Mul(17-b, pairT))
			if !R.Inf && (Point2{X: conj(R.X), Y: conj(R.Y)}) != S {
				t.Fatalf("Frobenius at a = %d, b = %d", a, b)
			}
		}
	}
}

func TestModifiedPairing(t *testing.T) {
	F := super2.F
	zeta := super2.Pairing(17, pairP, pairP)
	if zeta != (F2{498, 885}) {
		t.Fatalf("e(P, P) = %v", zeta)
	}
	for a := int64(0); a < 17; a++ {
		for b := int64(0); b < 17; b++ {
			Q, R := super2.Mul(a, pairP), super2.Mul(b, pairP)
			e := super2.Pairing(17, Q, R)
			if e != F.Pow(zeta, a*b) || e != super2.Pairing(17, R, Q) {
				t.Fatalf("a = %d, b = %d", a, b)
			}
		}
	}
}

// The test e(X, Y) = e(P, Z) accepts all 17^2 Diffie-Hellman triples and
// exactly 17^2 of the 17^3 triples (aP, bP, cP).
func TestDDH(t *testing.T) {
	acc := 0
	for a := int64(0); a < 17; a++ {
		for b := int64(0); b < 17; b++ {
			for c := int64(0); c < 17; c++ {
				X, Y, Z := super2.Mul(a, pairP), super2.Mul(b, pairP), super2.Mul(c, pairP)
				ok := super2.IsDH(17, pairP, X, Y, Z)
				if ok != (c == a*b%17) {
					t.Fatalf("a, b, c = %d, %d, %d", a, b, c)
				}
				if ok {
					acc++
				}
			}
		}
	}
	if acc != 289 {
		t.Fatalf("%d accepted", acc)
	}
}

func TestJoux(t *testing.T) {
	A, B, C := super2.Mul(3, pairP), super2.Mul(5, pairP), super2.Mul(11, pairP)
	want := []Point2{Lift(Point{X: 672, Y: 683}), Lift(Point{X: 969, Y: 555}), Lift(Point{X: 824, Y: 157})}
	if A != want[0] || B != want[1] || C != want[2] {
		t.Fatalf("public points %v %v %v", A, B, C)
	}
	kA := super2.JouxKey(17, 3, B, C)
	kB := super2.JouxKey(17, 5, A, C)
	kC := super2.JouxKey(17, 11, A, B)
	if kA != (F2{130, 960}) || kB != kA || kC != kA {
		t.Fatalf("keys %v %v %v", kA, kB, kC)
	}
	if kA != super2.F.Pow(super2.Pairing(17, pairP, pairP), 12) {
		t.Fatal("K != e(P, P)^12")
	}
}
