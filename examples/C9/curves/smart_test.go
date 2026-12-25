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
