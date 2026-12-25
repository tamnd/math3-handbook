package zkproofs

import "math/rand/v2"

// SchnorrAnswer returns the answer z = k + e x modulo Q of Schnorr's
// protocol for the key y = G^x, the first message a = G^k and the
// challenge e.
func SchnorrAnswer(x, k, e int64) int64 {
	return Mod(k+e*x, Q)
}

// SchnorrCheck says whether G^z = a y^e.
func SchnorrCheck(y, a, e, z int64) bool {
	return Exp(G, z) == Mul(a, Exp(y, e))
}

// Extract returns x = (z1 - z2)/(e1 - e2) modulo Q from two accepted
// conversations (a, e1, z1) and (a, e2, z2) with the same first message.
func Extract(e1, z1, e2, z2 int64) int64 {
	return Mod((z1-z2)*Inv(Mod(e1-e2, Q), Q), Q)
}

// EqCheck checks a conversation of the proof that log_g A = log_h B: the
// first message is (a1, a2), the challenge e and the answer z, and the
// verifier checks g^z = a1 A^e and h^z = a2 B^e.
func EqCheck(g, h, A, B, a1, a2, e, z int64) bool {
	return Exp(g, z) == Mul(a1, Exp(A, e)) && Exp(h, z) == Mul(a2, Exp(B, e))
}

// Vote is an encrypted vote (C1, C2) = (G^r, G^v H^r) for v in {0, 1}, with
// the public key H of the election, and a proof that v is 0 or 1. The
// proof is an "or" of two proofs of equal logarithms: side 0 says
// log_G C1 = log_H C2, side 1 says log_G C1 = log_H (C2/G).
type Vote struct {
	C1, C2         int64
	A1, A2, B1, B2 int64 // first messages of side 0 and side 1
	E0, E1, Z0, Z1 int64 // challenges and answers of the two sides
}

// side returns the B of the statement log_G C1 = log_H B on side s.
func side(c2 int64, s int) int64 {
	return Mul(c2, Inv(Exp(G, int64(s)), P))
}

// region or
// CastVote encrypts v with the key h and proves that v is 0 or 1. The true
// side v runs the proof of equal logarithms with a fresh k. The other side
// is simulated: its challenge and answer are drawn first, and its first
// message is computed from them. The challenge of the true side is what
// is left of the hashed challenge e, so that E0 + E1 = e modulo Q.
func CastVote(h, v, r int64, rnd *rand.Rand) Vote {
	t := Vote{C1: Exp(G, r), C2: Mul(Exp(G, v), Exp(h, r))}
	o := 1 - int(v)
	k := rnd.Int64N(Q)
	eo, zo := rnd.Int64N(Q), rnd.Int64N(Q)
	bo := side(t.C2, o)
	fake1 := Mul(Exp(G, zo), Inv(Exp(t.C1, eo), P))
	fake2 := Mul(Exp(h, zo), Inv(Exp(bo, eo), P))
	if v == 0 {
		t.A1, t.A2, t.B1, t.B2 = Exp(G, k), Exp(h, k), fake1, fake2
	} else {
		t.A1, t.A2, t.B1, t.B2 = fake1, fake2, Exp(G, k), Exp(h, k)
	}
	e := Hash(h, t.C1, t.C2, t.A1, t.A2, t.B1, t.B2)
	ev := Mod(e-eo, Q)
	zv := Mod(k+ev*r, Q)
	if v == 0 {
		t.E0, t.Z0, t.E1, t.Z1 = ev, zv, eo, zo
	} else {
		t.E0, t.Z0, t.E1, t.Z1 = eo, zo, ev, zv
	}
	return t
}

// CheckVote checks that the two challenges add up to the hashed challenge
// and that both sides are accepted conversations.
func CheckVote(h int64, t Vote) bool {
	e := Hash(h, t.C1, t.C2, t.A1, t.A2, t.B1, t.B2)
	return Mod(t.E0+t.E1, Q) == e &&
		EqCheck(G, h, t.C1, side(t.C2, 0), t.A1, t.A2, t.E0, t.Z0) &&
		EqCheck(G, h, t.C1, side(t.C2, 1), t.B1, t.B2, t.E1, t.Z1)
}

// endregion
