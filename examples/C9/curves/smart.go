package curves

import "math/rand"

// region smart

// Smart finds k with Q = kP on a curve E over F_p with exactly p points,
// for P != O. It lifts P and Q to a curve modulo p^2 through both lifts,
// multiplies them by p - 1 there, and reads t(pP)/p and t(pQ)/p modulo p.
// It returns the number of lifts that it tried, since a lift fails when
// t(pP) is divisible by p^2.
func Smart(E Curve, P, Q Point, rng *rand.Rand) (k int64, tries int) {
	p := E.M
	switch {
	case Q.Inf:
		return 0, 0
	case Q == P:
		return 1, 0
	case Q == E.Neg(P):
		return p - 1, 0
	}
	m := p * p
	for {
		tries++
		x1, y1 := P.X+p*rng.Int63n(p), P.Y+p*rng.Int63n(p)
		x2, y2 := Q.X+p*rng.Int63n(p), Q.Y+p*rng.Int63n(p)
		// The curve y^2 = x^3 + Ax + B modulo p^2 through both lifts.
		c1 := Mod(y1*y1-x1*x1%m*x1, m)
		c2 := Mod(y2*y2-x2*x2%m*x2, m)
		A := Mod(c1-c2, m) * Inv(x1-x2, m) % m
		L := Curve{A: A, B: Mod(c1-A*x1, m), M: m}
		psiP, ok1 := psi(L, Point{X: x1, Y: y1}, p)
		psiQ, ok2 := psi(L, Point{X: x2, Y: y2}, p)
		if !ok1 || !ok2 || psiP == 0 {
			continue // this lift fails: take another one
		}
		return psiQ * Inv(psiP, p) % p, tries
	}
}

// psi is t(pR)/p modulo p for a lift R, where pR = (p-1)R + R and
// t(pR) = (x(S) - x(R)) / (y(R) - y(S)) modulo p^2 with S = (p-1)R.
func psi(L Curve, R Point, p int64) (int64, bool) {
	S, ok := L.Mul(p-1, R)
	if !ok || S.Inf {
		return 0, false
	}
	num := Mod(S.X-R.X, L.M) // divisible by p
	return (num / p) * Inv(R.Y-S.Y, p) % p, true
}

// endregion smart
