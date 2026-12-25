package signatures

import (
	"bytes"
	"crypto/sha256"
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
