package curves

import (
	"math/rand"
	"testing"
)

var (
	super2 = Over2(SuperCurve)
	pairP  = Lift(PairingBase)
	pairT  = Point2{X: F2{A: 1019 - 568}, Y: F2{B: 136}} // (-568, 136i)
)

func TestField2(t *testing.T) {
	F, rng := Field2{1019}, rand.New(rand.NewSource(1))
	for j := 0; j < 1000; j++ {
		u := F2{rng.Int63n(1019), rng.Int63n(1019)}
		if u != (F2{}) && F.Mul(u, F.Inv(u)) != One {
			t.Fatalf("inverse of %v", u)
		}
		r, ok := F.Sqrt(u)
		if ok != (F.Pow(u, (1019*1019-1)/2) == One || u == F2{}) {
			t.Fatalf("square test for %v", u)
		}
		if ok && F.Mul(r, r) != u {
			t.Fatalf("square root of %v", u)
		}
	}
}

// The curve y^2 = x^3 + x has 1020 points over F_1019 and 1020^2 points
// over F_{1019^2}.
func TestCountOverF2(t *testing.T) {
	F, n := super2.F, int64(1)
	for a := int64(0); a < 1019; a++ {
		for b := int64(0); b < 1019; b++ {
			z := super2.rhs(F2{a, b})
			switch {
			case z == F2{}:
				n++
			case F.Pow(z, (1019*1019-1)/2) == One:
				n += 2
			}
		}
	}
	if n != 1020*1020 {
		t.Fatalf("count %d", n)
	}
}

// millerLinear is f_{n,P}(Q) by the n - 1 steps of the definition.
func millerLinear(E Curve2, n int64, P, Q Point2) F2 {
	h, R := One, P
	for i := int64(1); i < n; i++ {
		S := E.Add(R, P)
		h = E.F.Mul(h, E.F.Mul(E.line(R, P, Q), E.F.Inv(E.vert(S, Q))))
		R = S
	}
	return h
}

func TestMillerAgrees(t *testing.T) {
	if !super2.On(pairT) || !super2.Mul(17, pairT).Inf || !super2.Mul(17, pairP).Inf {
		t.Fatal("points")
	}
	for a := int64(1); a < 17; a++ {
		for b := int64(1); b < 17; b++ {
			P, Q := super2.Mul(a, pairP), super2.Mul(b, pairT)
			f, ok := super2.Miller(17, P, Q)
			if !ok || f != millerLinear(super2, 17, P, Q) {
				t.Fatalf("a = %d, b = %d", a, b)
			}
		}
	}
}

func TestWeilExample(t *testing.T) {
	zeta, ok := super2.Weil(17, pairP, pairT)
	if !ok || zeta != (F2{498, 885}) || super2.F.Pow(zeta, 17) != One {
		t.Fatalf("zeta = %v", zeta)
	}
	Q, _ := SuperCurve.Mul(11, PairingBase)
	if Q != (Point{X: 824, Y: 157}) {
		t.Fatalf("11P = %v", Q)
	}
	eta, _ := super2.Weil(17, Lift(Q), pairT)
	if eta != (F2{297, 266}) || eta != super2.F.Pow(zeta, 11) {
		t.Fatalf("eta = %v", eta)
	}
}

// e(aP, bT) = e(P, T)^{ab} for all a and b modulo 17, and e(T, P) is the
// inverse of e(P, T).
func TestBilinear(t *testing.T) {
	F := super2.F
	zeta, _ := super2.Weil(17, pairP, pairT)
	for a := int64(1); a < 17; a++ {
		for b := int64(1); b < 17; b++ {
			e, ok := super2.Weil(17, super2.Mul(a, pairP), super2.Mul(b, pairT))
			if !ok || e != F.Pow(zeta, a*b%17) {
				t.Fatalf("a = %d, b = %d", a, b)
			}
		}
	}
	if e, _ := super2.Weil(17, pairT, pairP); F.Mul(e, zeta) != One {
		t.Fatal("e(T, P) e(P, T) != 1")
	}
}

func TestMOV(t *testing.T) {
	rng, tries := rand.New(rand.NewSource(7)), 0
	for m := int64(0); m < 17; m++ {
		Q, _ := SuperCurve.Mul(m, PairingBase)
		got, n := MOV(SuperCurve, PairingBase, Q, 17, rng)
		if got != m {
			t.Fatalf("m = %d, got %d", m, got)
		}
		tries += n
	}
	t.Logf("17 logarithms, %d random points", tries)
}

// The embedding degrees of the primes n != 1019 with |n - 1020| <= 2 sqrt(1019).
func TestEmbeddingDegrees(t *testing.T) {
	want := map[int64]int64{967: 138, 971: 485, 977: 976, 983: 491, 991: 990, 997: 498,
		1009: 252, 1013: 253, 1021: 340, 1031: 1030, 1033: 12, 1039: 1038, 1049: 1048,
		1051: 35, 1061: 530, 1063: 354, 1069: 1068}
	count := 0
	for n := int64(957); n <= 1083; n++ {
		if !IsPrime(n) || n == 1019 {
			continue
		}
		count++
		if OrderMod(1019, n) != want[n] {
			t.Fatalf("n = %d: %d", n, OrderMod(1019, n))
		}
	}
	if count != len(want) {
		t.Fatalf("%d primes", count)
	}
	if (Curve{1, 20, 1019}).Count() != 1033 || OrderMod(1019, 17) != 2 {
		t.Fatal("y^2 = x^3 + x + 20")
	}
}
