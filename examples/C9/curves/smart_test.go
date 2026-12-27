package curves

import (
	"math/rand"
	"testing"
)

func TestSmartExample(t *testing.T) {
	E, p := AnomCurve, AnomCurve.M
	P := Point{X: 2, Y: 207}
	Q, _ := E.Mul(700, P)
	if !E.On(P) || Q != (Point{X: 505, Y: 839}) {
		t.Fatalf("P or Q: %v", Q)
	}
	// The lift with coordinates in [0, p): the curve modulo p^2.
	m := p * p
	A := Mod((207*207-8)-(839*839-505*505%m*505), m) * Inv(2-505, m) % m
	L := Curve{A: A, B: Mod(207*207-8-2*A, m), M: m}
	if L.A != 63183 || L.B != 954836 {
		t.Fatalf("A, B = %d, %d", L.A, L.B)
	}
	S, _ := L.Mul(p-1, Point{X: 2, Y: 207})
	T, _ := L.Mul(p-1, Point{X: 505, Y: 839})
	if S != (Point{X: 920159, Y: 962748}) || T != (Point{X: 349003, Y: 283462}) {
		t.Fatalf("S, T = %v, %v", S, T)
	}
	a, _ := psi(L, Point{X: 2, Y: 207}, p)
	b, _ := psi(L, Point{X: 505, Y: 839}, p)
	if a != 364 || b != 50 || b*Inv(a, p)%p != 700 {
		t.Fatalf("psi = %d, %d", a, b)
	}
}

func TestSmartRandom(t *testing.T) {
	E, p := AnomCurve, AnomCurve.M
	P := Point{X: 2, Y: 207}
	rng := rand.New(rand.NewSource(5))
	extra := 0
	for i := 0; i < 100; i++ {
		k := rng.Int63n(p)
		Q, _ := E.Mul(k, P)
		got, tries := Smart(E, P, Q, rng)
		if got != k {
			t.Fatalf("k = %d, found %d", k, got)
		}
		if tries > 1 {
			extra++
		}
	}
	t.Logf("100 logarithms, %d needed a second lift", extra)
}

// How many random lifts fail: about one in p.
func TestSmartLifts(t *testing.T) {
	E, p := AnomCurve, AnomCurve.M
	P := Point{X: 2, Y: 207}
	Q, _ := E.Mul(700, P)
	rng := rand.New(rand.NewSource(7))
	lifts, runs := 0, 0
	for lifts < 1000000 {
		k, tries := Smart(E, P, Q, rng)
		if k != 700 {
			t.Fatalf("k = %d", k)
		}
		lifts += tries
		runs++
	}
	t.Logf("%d lifts, %d failed, p = %d", lifts, lifts-runs, p)
}

// The numbers of the exercise exr:eccp-anomalous-compute.
func TestSmartExercise(t *testing.T) {
	E, p := AnomCurve, AnomCurve.M
	P, Q := Point{X: 2, Y: 207}, Point{X: 529, Y: 515}
	if !E.On(Q) || E.Count() != p {
		t.Fatal("Q is not on the curve, or the count is wrong")
	}
	m := p * p
	A := Mod((207*207-8)-(515*515-529*529%m*529), m) * Inv(2-529, m) % m
	L := Curve{A: A, B: Mod(207*207-8-2*A, m), M: m}
	if L.A != 156931 || L.B != 767340 {
		t.Fatalf("A, B = %d, %d", L.A, L.B)
	}
	S, _ := L.Mul(p-1, P)
	T, _ := L.Mul(p-1, Q)
	if S != (Point{X: 358690, Y: 85389}) || T != (Point{X: 606834, Y: 730108}) {
		t.Fatalf("S, T = %v, %v", S, T)
	}
	a, _ := psi(L, P, p)
	b, _ := psi(L, Q, p)
	k := b * Inv(a, p) % p
	R, _ := E.Mul(k, P)
	if a != 55 || b != 332 || k != 321 || R != Q {
		t.Fatalf("psi = %d, %d, k = %d", a, b, k)
	}
}
