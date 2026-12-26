package hashing

import (
	"bytes"
	"crypto/aes"
	"crypto/cipher"
	"encoding/hex"
	"math/rand"
	"testing"
)

// The example of Section 4.8: key and nonce zero, without a header.
func TestGCMZero(t *testing.T) {
	key, nonce := make([]byte, 16), make([]byte, 12)
	block, _ := aes.NewCipher(key)
	var h, j0 [16]byte
	block.Encrypt(h[:], h[:])
	same(t, "H", hex.EncodeToString(h[:]), "66e94bd4ef8a2c3b884cfa59ca342b2e")
	j0[15] = 1
	block.Encrypt(j0[:], j0[:])
	_, tag := GCMSeal(key, nonce, nil, nil)
	same(t, "empty tag", hex.EncodeToString(tag[:]), hex.EncodeToString(j0[:]))
	same(t, "empty tag", hex.EncodeToString(tag[:]), "58e2fccefa7e3061367f1d57a4e7455a")
	c, tag := GCMSeal(key, nonce, nil, make([]byte, 16))
	same(t, "c", hex.EncodeToString(c), "0388dace60b6a392f328c2b971b2fe78")
	same(t, "tag", hex.EncodeToString(tag[:]), "ab6e47d42cec13bdf53a67b21257bddf")
	s := ghash(h, gcmInput(nil, c))
	same(t, "S", hex.EncodeToString(s[:]), "f38cbb1ad69223dcc3457ae5b6b0f885")
}

// GCMSeal equals the GCM of the Go library on 1000 random inputs.
func TestGCMLibrary(t *testing.T) {
	rng := rand.New(rand.NewSource(4))
	for n := 0; n < 1000; n++ {
		key := make([]byte, []int{16, 24, 32}[n%3])
		nonce := make([]byte, 12)
		header := make([]byte, rng.Intn(40))
		m := make([]byte, rng.Intn(100))
		for _, b := range [][]byte{key, nonce, header, m} {
			rng.Read(b)
		}
		block, _ := aes.NewCipher(key)
		aead, _ := cipher.NewGCM(block)
		want := aead.Seal(nil, nonce, m, header)
		c, tag := GCMSeal(key, nonce, header, m)
		if !bytes.Equal(append(c, tag[:]...), want) {
			t.Fatalf("case %d differs from crypto/cipher", n)
		}
		got, ok := GCMOpen(key, nonce, header, c, tag)
		if !ok || !bytes.Equal(got, m) {
			t.Fatalf("case %d: GCMOpen fails on a correct input", n)
		}
		// One changed bit in the header, the ciphertext or the tag is rejected.
		if len(header) > 0 {
			h2 := append([]byte{}, header...)
			h2[rng.Intn(len(h2))] ^= 1 << uint(rng.Intn(8))
			if _, ok := GCMOpen(key, nonce, h2, c, tag); ok {
				t.Fatalf("case %d: changed header accepted", n)
			}
		}
		if len(c) > 0 {
			c2 := append([]byte{}, c...)
			c2[rng.Intn(len(c2))] ^= 1 << uint(rng.Intn(8))
			if _, ok := GCMOpen(key, nonce, header, c2, tag); ok {
				t.Fatalf("case %d: changed ciphertext accepted", n)
			}
		}
		tag2 := tag
		tag2[rng.Intn(16)] ^= 1 << uint(rng.Intn(8))
		if _, ok := GCMOpen(key, nonce, header, c, tag2); ok {
			t.Fatalf("case %d: changed tag accepted", n)
		}
	}
}
