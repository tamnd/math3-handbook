package signatures

import (
	"bytes"
	"crypto/ed25519"
	"crypto/sha256"
	"encoding/hex"
	"fmt"
	"math"
	"math/big"
	"math/rand/v2"
	"testing"
)

// seeded returns a source of reproducible bytes for the tests.
func seeded(n uint64) *rand.ChaCha8 {
	var seed [32]byte
	seed[0] = byte(n)
	seed[1] = byte(n >> 8)
	return rand.NewChaCha8(seed)
}

func TestWotsSizes(t *testing.T) {
	len1 := int(math.Ceil(8 * WotsN / math.Log2(WotsW)))
	len2 := int(math.Floor(math.Log2(float64(len1*(WotsW-1)))/math.Log2(WotsW))) + 1
	if len1 != WotsLen1 || len2 != WotsLen2 || WotsLen != 67 {
		t.Fatalf("len1 = %d, len2 = %d, len = %d; want 64, 3, 67", len1, len2, WotsLen)
	}
	if got := len(WotsDigits(sha256.Sum256([]byte("abc")))); got != 67 {
		t.Fatalf("a signature has %d chains, want 67", got)
	}
	if size := WotsLen * WotsN; size != 2144 {
		t.Fatalf("signature size %d, want 2144", size)
	}
}

func TestWotsSignVerify(t *testing.T) {
	r := seeded(1)
	for i := 0; i < 20; i++ {
		k, err := WotsKeyGen(r)
		if err != nil {
			t.Fatal(err)
		}
		msg := make([]byte, 40)
		r.Read(msg)
		sig := k.Sign(msg)
		if !WotsVerify(&k.Public, msg, &sig) {
			t.Fatalf("message %d: valid signature rejected", i)
		}
		other := bytes.Clone(msg)
		other[0] ^= 1
		if WotsVerify(&k.Public, other, &sig) {
			t.Fatalf("message %d: signature accepted for another message", i)
		}
	}
}

// No message dominates another: for two different hashes, some digit of the
// second, checksum included, is smaller than the same digit of the first.
func TestWotsNoDomination(t *testing.T) {
	r := seeded(2)
	var h [WotsN]byte
	for i := 0; i < 10000; i++ {
		r.Read(h[:])
		a := WotsDigits(h)
		h2 := h
		// Raise some digits of the hash only, never lower one.
		for j := 0; j < 1+i%5; j++ {
			p := int(r.Uint64() % WotsN)
			if h2[p]&15 < 15 {
				h2[p]++
			}
		}
		if h2 == h {
			continue
		}
		b := WotsDigits(h2)
		smaller := false
		for j := range a {
			if b[j] < a[j] {
				smaller = true
			}
		}
		if !smaller {
			t.Fatalf("hash %x dominates %x", h2, h)
		}
	}
}

func TestSchnorrRuns(t *testing.T) {
	gr := Running
	x, k := big.NewInt(123), big.NewInt(77)
	y := gr.Exp(gr.G, x)
	R := gr.Commit(k)
	if y.Int64() != 572 || R.Int64() != 360 {
		t.Fatalf("y = %v, R = %v; want 572, 360", y, R)
	}
	e1, e2 := big.NewInt(5), big.NewInt(9)
	s1, s2 := gr.Answer(x, k, e1), gr.Answer(x, k, e2)
	if s1.Int64() != 692 || s2.Int64() != 165 {
		t.Fatalf("answers %v, %v; want 692, 165", s1, s2)
	}
	if !gr.Check(y, R, e1, s1) || !gr.Check(y, R, e2, s2) {
		t.Fatal("an honest answer fails the check")
	}
	if got := gr.Extract(e1, s1, e2, s2); got.Int64() != 123 {
		t.Fatalf("extracted %v, want 123", got)
	}
}

func TestSchnorrSign(t *testing.T) {
	gr := Running
	r := seeded(3)
	for i := 0; i < 200; i++ {
		x, _ := Uniform(r, gr.Q)
		y := gr.Exp(gr.G, x)
		msg := []byte(fmt.Sprintf("message %d", i))
		R, s, err := gr.Sign(x, msg, r)
		if err != nil {
			t.Fatal(err)
		}
		if !gr.Verify(y, msg, R, s) {
			t.Fatalf("message %d: valid signature rejected", i)
		}
		// With Q = 1019 a changed message keeps its challenge with
		// probability about 1/1019, so test the change only when it moves.
		other := append(msg, '!')
		if gr.Challenge(R, other).Cmp(gr.Challenge(R, msg)) != 0 && gr.Verify(y, other, R, s) {
			t.Fatalf("message %d: signature accepted for another message", i)
		}
	}
}

// Two signatures with one nonce on two messages give the key.
func TestSchnorrRepeatedNonce(t *testing.T) {
	gr := Running
	x, k := big.NewInt(123), big.NewInt(77)
	R := gr.Commit(k)
	m1, m2 := []byte("buy"), []byte("sell")
	e1, e2 := gr.Challenge(R, m1), gr.Challenge(R, m2)
	if e1.Cmp(e2) == 0 {
		t.Skip("equal challenges")
	}
	s1, s2 := gr.Answer(x, k, e1), gr.Answer(x, k, e2)
	if got := gr.Extract(e1, s1, e2, s2); got.Cmp(x) != 0 {
		t.Fatalf("extracted %v, want 123", got)
	}
}

func TestEdCurve(t *testing.T) {
	// d = -121665/121666 and d is not a square modulo p.
	d := new(big.Int).ModInverse(big.NewInt(121666), edP)
	d.Mul(d, big.NewInt(-121665)).Mod(d, edP)
	if d.Cmp(edD) != 0 {
		t.Fatal("d is not -121665/121666")
	}
	e := new(big.Int).Rsh(new(big.Int).Sub(edP, big.NewInt(1)), 1)
	if new(big.Int).Exp(edD, e, edP).Cmp(new(big.Int).Sub(edP, big.NewInt(1))) != 0 {
		t.Fatal("d is a square")
	}
	if o := EdMul(edL, edB); o.X.Sign() != 0 || o.Y.Cmp(big.NewInt(1)) != 0 {
		t.Fatal("[L]B is not the neutral element")
	}
}

func TestEdRFC8032(t *testing.T) {
	priv := mustHex(t, "9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60")
	pub := mustHex(t, "d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a")
	want := mustHex(t, "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e065224901555fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b")
	if got := EdPublic(priv); !bytes.Equal(got, pub) {
		t.Fatalf("public key %x", got)
	}
	sig := EdSign(priv, nil)
	if !bytes.Equal(sig, want) {
		t.Fatalf("signature %x", sig)
	}
	if !EdVerify(pub, nil, sig) {
		t.Fatal("test vector rejected")
	}
}

// The scheme agrees with crypto/ed25519 on 100 random keys and messages.
func TestEdAgainstLibrary(t *testing.T) {
	r := seeded(4)
	for i := 0; i < 100; i++ {
		seed := make([]byte, ed25519.SeedSize)
		msg := make([]byte, 1+int(r.Uint64()%200))
		r.Read(seed)
		r.Read(msg)
		key := ed25519.NewKeyFromSeed(seed)
		pub := key.Public().(ed25519.PublicKey)
		if got := EdPublic(seed); !bytes.Equal(got, pub) {
			t.Fatalf("key %d: public keys differ", i)
		}
		sig := EdSign(seed, msg)
		if !bytes.Equal(sig, ed25519.Sign(key, msg)) {
			t.Fatalf("message %d: signatures differ", i)
		}
		if !EdVerify(pub, msg, sig) || !ed25519.Verify(pub, msg, sig) {
			t.Fatalf("message %d: valid signature rejected", i)
		}
		msg[0] ^= 1
		if EdVerify(pub, msg, sig) {
			t.Fatalf("message %d: changed message accepted", i)
		}
	}
}

func mustHex(t *testing.T, s string) []byte {
	t.Helper()
	b, err := hex.DecodeString(s)
	if err != nil {
		t.Fatal(err)
	}
	return b
}

func pt(x, y int64) BPoint { return BPoint{X: Fp2{x, 0}, Y: Fp2{y, 0}} }

func samePoint(P, Q BPoint) bool {
	return P.Inf == Q.Inf && (P.Inf || (P.X.equal(Q.X) && P.Y.equal(Q.Y)))
}

func TestBlsPairing(t *testing.T) {
	if !BMul(blsN, P0).Inf || BMul(1, P0).Inf {
		t.Fatal("P0 does not have order 17")
	}
	z := Pair(P0, P0)
	if !z.equal(Fp2{498, 885}) || !z.Pow(blsN).equal(Fp2{1, 0}) {
		t.Fatalf("e(P0, P0) = %v", z)
	}
	for a := 0; a < blsN; a++ {
		for b := 0; b < blsN; b++ {
			if !Pair(BMul(a, P0), BMul(b, P0)).equal(z.Pow(a * b % blsN)) {
				t.Fatalf("e(%dP0, %dP0) is not z^%d", a, b, a*b)
			}
		}
	}
}

func TestBlsExample(t *testing.T) {
	pk1, pk2 := BlsPublic(3), BlsPublic(10)
	h1, h2 := BlsHash([]byte("buy")), BlsHash([]byte("sell"))
	s1, s2 := BlsSign(3, []byte("buy")), BlsSign(10, []byte("sell"))
	agg := BlsAggregate([]BPoint{s1, s2})
	for _, c := range []struct{ got, want BPoint }{
		{pk1, pt(672, 683)}, {pk2, pt(115, 547)}, {h1, BMul(7, P0)}, {h1, pt(115, 472)},
		{h2, BMul(11, P0)}, {h2, pt(824, 157)}, {s1, pt(493, 621)}, {s1, BMul(4, P0)},
		{s2, pt(406, 115)}, {s2, BMul(8, P0)}, {agg, pt(969, 464)}, {agg, BMul(12, P0)},
	} {
		if !samePoint(c.got, c.want) {
			t.Fatalf("got %v, want %v", c.got, c.want)
		}
	}
	if !BlsVerify(pk1, []byte("buy"), s1) || !BlsVerify(pk2, []byte("sell"), s2) {
		t.Fatal("valid signature rejected")
	}
	if BlsVerify(pk1, []byte("sell"), s1) {
		t.Fatal("signature accepted on another message")
	}
	if !Pair(h1, pk1).equal(Fp2{789, 947}) || !Pair(h2, pk2).equal(Fp2{842, 512}) ||
		!Pair(agg, P0).equal(Fp2{130, 960}) {
		t.Fatal("pairing values differ from the text")
	}
	if !BlsAggregateVerify([]BPoint{pk1, pk2}, [][]byte{[]byte("buy"), []byte("sell")}, agg) {
		t.Fatal("aggregate rejected")
	}
}

func TestBlsAggregateEight(t *testing.T) {
	var pks, sigs []BPoint
	var msgs [][]byte
	for i := 0; i < 8; i++ {
		x := 1 + i*2 // secret keys 1, 3, ..., 15
		m := []byte(fmt.Sprintf("message %d", i))
		pks, msgs = append(pks, BlsPublic(x)), append(msgs, m)
		sigs = append(sigs, BlsSign(x, m))
	}
	agg := BlsAggregate(sigs)
	if !BlsAggregateVerify(pks, msgs, agg) {
		t.Fatal("the sum of eight signatures fails the check")
	}
	bad := BAdd(agg, P0)
	if BlsAggregateVerify(pks, msgs, bad) {
		t.Fatal("a changed aggregate passes the check")
	}
}

func TestBlsRogueKey(t *testing.T) {
	// E picks pk_E = t P0 - pk_A and forges a signature of both on one message.
	pkA, tt := BlsPublic(5), 9
	pkE := BAdd(BMul(tt, P0), BMul(blsN-1, pkA))
	m := []byte("pay E")
	forged := BMul(tt, BlsHash(m))
	if !BlsAggregateVerify([]BPoint{pkA, pkE}, [][]byte{m, m}, forged) {
		t.Fatal("the rogue key does not pass")
	}
}

// The numbers of the exercises of the chapter.
func TestExerciseNumbers(t *testing.T) {
	gr := Running
	// Two runs with one commitment give x = 123.
	if got := gr.Extract(big.NewInt(5), big.NewInt(692), big.NewInt(9), big.NewInt(165)); got.Int64() != 123 {
		t.Fatalf("extracted %v, want 123", got)
	}
	// The nonces k1 = 77 and k2 = 2 k1 + 1 = 155 with the challenges 5 and 9.
	x := big.NewInt(123)
	s1 := gr.Answer(x, big.NewInt(77), big.NewInt(5))
	s2 := gr.Answer(x, big.NewInt(155), big.NewInt(9))
	if s1.Int64() != 692 || s2.Int64() != 243 || gr.Commit(big.NewInt(155)).Int64() != 494 {
		t.Fatalf("linear nonces: s1 = %v, s2 = %v", s1, s2)
	}
	// The repeated ECDSA nonce: (h1 - h2)/(s1 - s2) mod 1021 is Extract with
	// the roles of the hashes and the answers exchanged.
	n := big.NewInt(1021)
	mod := Group{P: n, Q: n, G: big.NewInt(1)}
	k := mod.Extract(big.NewInt(32), big.NewInt(100), big.NewInt(505), big.NewInt(200))
	d := new(big.Int).Mul(big.NewInt(32), k)
	d.Sub(d, big.NewInt(100))
	d.Mul(d, new(big.Int).ModInverse(big.NewInt(252), n))
	d.Mod(d, n)
	if k.Int64() != 678 || d.Int64() != 345 {
		t.Fatalf("ECDSA: k = %v, d = %v; want 678, 345", k, d)
	}
	// The rogue key of the exercise: pk_A = 3 P0, t = 5, pk_E = 2 P0, and the
	// forged aggregate on "buy" is 5 H(buy) = 35 P0 = P0.
	pkA := BlsPublic(3)
	pkE := BAdd(BMul(5, P0), BMul(blsN-1, pkA))
	m := []byte("buy")
	forged := BMul(5, BlsHash(m))
	if !samePoint(pkE, pt(48, 155)) || !samePoint(forged, P0) {
		t.Fatal("rogue key numbers")
	}
	if !BlsAggregateVerify([]BPoint{pkA, pkE}, [][]byte{m, m}, forged) {
		t.Fatal("the rogue key does not pass")
	}
}
