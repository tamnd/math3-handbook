package symmetric

import (
	"bytes"
	"testing"
)

// TestTwoTexts makes the ciphertexts of the exercise on two texts.
func TestTwoTexts(t *testing.T) {
	var key [32]byte
	key[0] = 7
	var nonce [12]byte
	m1, m2 := []byte("SEND THE MAP"), []byte("WAIT FOR TOM")
	c1, c2 := ChaCha20(key, 0, nonce, m1), ChaCha20(key, 0, nonce, m2)
	t.Logf("c  = % x", c1)
	t.Logf("c' = % x", c2)
	if string(Xor(Xor(c1, c2)[5:], []byte("THE"))) != "FOR" {
		t.Fatal("the known word does not give FOR")
	}
}

// TestRepeatedNonce makes the ciphertexts of the exercise on counter mode.
func TestRepeatedNonce(t *testing.T) {
	var key [16]byte
	for i := range key {
		key[i] = byte(i)
	}
	nonce := [12]byte{11: 5}
	m1, m2 := []byte("MEET AT PIER 9"), []byte("MOVE TO PIER 4")
	c1, c2 := CTR(key, nonce, m1), CTR(key, nonce, m2)
	t.Logf("c  = % x", c1)
	t.Logf("c' = % x", c2)
	t.Logf("sum = % x", Xor(c1, c2))
	if !bytes.Equal(Xor(Xor(c1, c2), m1), m2) {
		t.Fatal("the pad does not drop out")
	}
}

// TestExerciseMeet is the exercise on the double toy cipher.
func TestExerciseMeet(t *testing.T) {
	double := func(k KeyPair, m uint32) uint32 { return Toy(k.K2, Toy(k.K1, m)) }
	secret := KeyPair{0x7a31, 0xc4e8}
	c1, c2 := double(secret, 2), double(secret, 3)
	t.Logf("c1 = %08x, c2 = %08x", c1, c2)
	for _, k := range MeetMiddle(2, c1) {
		t.Logf("candidate %04x %04x: %v", k.K1, k.K2, double(k, 3) == c2)
	}
}
