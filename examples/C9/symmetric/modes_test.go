package symmetric

import (
	"bytes"
	"crypto/aes"
	"crypto/cipher"
	"math/rand"
	"testing"
)

// TestModes compares the two modes with the Go library.
func TestModes(t *testing.T) {
	rng := rand.New(rand.NewSource(4))
	for n := 0; n <= 200; n++ {
		var key, iv [16]byte
		var nonce [12]byte
		msg := make([]byte, n)
		rng.Read(key[:])
		rng.Read(iv[:])
		rng.Read(nonce[:])
		rng.Read(msg)
		lib, err := aes.NewCipher(key[:])
		if err != nil {
			t.Fatal(err)
		}
		want := make([]byte, n)
		cipher.NewCTR(lib, append(nonce[:], 0, 0, 0, 0)).XORKeyStream(want, msg)
		c := CTR(key, nonce, msg)
		if !bytes.Equal(c, want) || !bytes.Equal(CTR(key, nonce, c), msg) {
			t.Fatalf("counter mode is wrong for %d bytes", n)
		}
		msg = msg[:n-n%16]
		want = make([]byte, len(msg))
		cipher.NewCBCEncrypter(lib, iv[:]).CryptBlocks(want, msg)
		c = CBC(key, iv, msg)
		if !bytes.Equal(c, append(iv[:], want...)) || !bytes.Equal(CBCDecrypt(key, c), msg) {
			t.Fatalf("chaining is wrong for %d bytes", len(msg))
		}
	}
}

// TestECB shows that equal blocks stay equal.
func TestECB(t *testing.T) {
	c := ECB([16]byte{1}, bytes.Repeat([]byte("sixteen letters."), 3))
	if !bytes.Equal(c[:16], c[16:32]) || !bytes.Equal(c[:16], c[32:]) {
		t.Fatal("equal blocks differ")
	}
}
