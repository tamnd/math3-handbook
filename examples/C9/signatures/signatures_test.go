package signatures

import (
	"bytes"
	"crypto/sha256"
	"math"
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
